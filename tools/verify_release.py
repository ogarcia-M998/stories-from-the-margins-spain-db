#!/usr/bin/env python3
"""python3 tools/verify_release.py            checks that this copy is whole and agrees with itself
python3 tools/verify_release.py --full     also makes the SQLite file and the dictionary again from tables/, with the program of pipeline/, and compares
Needs only Python 3.9 or later. It writes nothing in the repository and uses no network. What it cannot check is whether a reading of a document is right: for that see docs/PROVENANCE.md."""
import sys,os,re,json,hashlib,sqlite3,tempfile,shutil,csv
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import packed
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(p):
    with open(R+p,'rb') as f: return f.read()
bad=[]
def say(name,wrong,done): print(('FAILS ' if wrong else 'ok    ')+name+': '+(str(wrong)[:400] if wrong else done)); bad.extend([name] if wrong else [])
def main(full):
    m=json.loads(read('data/manifest.json')); V=m['release']; print('release',V,'| schema',m['schema'])
    say('every file is the one of the manifest',[p for p,x in m['files'].items() if not os.path.exists(R+p) or sha(read(p))!=x['sha256']],f'{len(m["files"])} files')
    extra=sorted(os.path.relpath(os.path.join(d,f),R) for d,_,F in os.walk(R+'data') for f in F); say('nothing in data/ is left out of the manifest',[p for p in extra if p not in m['files'] and p!='data/manifest.json' and not p.endswith('.sqlite') and '.cache' not in p],'none')
    N=packed.where(R); N and say('the checksum of data/SHA256SUMS',[] if read('data/SHA256SUMS').decode().split()[0]==m['files'][N]['sha256'] else 'it is not that of the manifest','the same')
    tmp=tempfile.mkdtemp(prefix='verify-')
    try:
        raw=packed.content(R); say('the SQLite file inside '+N if N else 'the SQLite file made from data/tables/',[] if sha(raw)==m['sqlite_sha256'] else 'another checksum','as in the manifest')
        with open(tmp+'/a.sqlite','wb') as f: f.write(raw)
        c=sqlite3.connect(tmp+'/a.sqlite'); say('SQLite finds the file whole',[r[0] for r in c.execute('PRAGMA integrity_check') if r[0]!='ok'],'ok')
        n={t:c.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t, in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
        say('rows of each table',{t:(n.get(t),x) for t,x in m['rows'].items() if n.get(t)!=x},f'{len(n)} tables, {sum(n.values()):,} rows')
        wrong=[]; F={}
        for t in n:
            p=f'data/tables/{t}.jsonl'
            if not os.path.exists(R+p):
                if t!='entities': wrong.append(t+' has no file')
                continue
            F[f'tables/{t}.jsonl']=text=read(p).decode(); col=[r[1] for r in c.execute(f'PRAGMA table_info("{t}")')]; f=lambda v:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v
            A=sorted(repr([f(x.get(k)) for k in col]) for x in map(json.loads,text.splitlines())); B=sorted(repr(list(r)) for r in c.execute(f'SELECT * FROM "{t}"'))
            if {k for x in map(json.loads,text.splitlines()) for k in x}-set(col): wrong.append(f'{t}: the file has fields that the SQLite file does not')
            if A!=B: wrong.append(f'{t}: {len(set(A)^set(B))} rows differ')
        say('tables/*.jsonl say the same as the SQLite file',wrong,f'{len(F)} tables')
        lost={k:x for k,s in dict(claims_without_source="SELECT COUNT(*) FROM claims WHERE source_id IS NOT NULL AND source_id NOT IN (SELECT id FROM sources)",claims_about_nobody="SELECT COUNT(*) FROM claims WHERE subject NOT IN (SELECT id FROM entities)",objects_that_do_not_exist="SELECT COUNT(*) FROM claims WHERE object IS NOT NULL AND object NOT IN (SELECT id FROM entities)",passages_without_source="SELECT COUNT(*) FROM passages WHERE source_id NOT IN (SELECT id FROM sources)",links_without_passage="SELECT COUNT(*) FROM passage_links WHERE passage_id NOT IN (SELECT id FROM passages)",places_that_do_not_exist="SELECT COUNT(*) FROM claims WHERE place_id IS NOT NULL AND place_id NOT IN (SELECT id FROM places)",identifiers_twice="SELECT COUNT(*) FROM (SELECT id FROM claims GROUP BY id HAVING COUNT(*)>1)").items() for x in c.execute(s).fetchone() if x}
        say('every reference leads somewhere',lost,'claims, passages, places')
        ends=[(t,a,b) for t in n for k in[{r[1] for r in c.execute(f'PRAGMA table_info("{t}")')}] for a,b in(('date_from','date_to'),('birth_from','birth_to'),('death_from','death_to'),('active_from','active_to'),('birth_from','death_to'),('quantity_min','quantity_max'),('out_of_min','out_of_max'),('lowest','highest')) if {a,b}<=k]
        # two rows of 6.0.60 and 6.0.61 mix the date of a claim ("before 30 November 1516") with that of its event; the view v_stops no longer does
        say('no range ends before it begins',{f'{t}.{a}':x for t,a,b in ends for x in c.execute(f'SELECT COUNT(*) FROM "{t}" WHERE "{a}">"{b}"').fetchone() if x and not(V in('6.0.60','6.0.61') and t=='stops' and x==2)},f'{len(ends)} pairs of fields')
        e=list(csv.DictReader(read('data/graph/edges.csv').decode().splitlines())); say('the graph has one edge for each claim with an object',[] if len(e)==c.execute('SELECT COUNT(*) FROM claims WHERE object IS NOT NULL').fetchone()[0] else len(e),f'{len(e):,} edges')
        say('README, data/README and the database name one release',[p for p in('README.md','data/README.md') if f'release {V}' not in read(p).decode()]+([] if c.execute("SELECT value FROM meta WHERE key='release'").fetchone()[0]==V else ['meta']),V)
        if full:
            sys.path.insert(0,R+'pipeline/tools'); sys.dont_write_bytecode=True; import export_public
            later=[]   # columns that the program already has and this release does not: they are new, and come with the next one
            for t in n:
                if t not in export_public.PUBLIC: continue
                have={r[1] for r in c.execute(f'PRAGMA table_info("{t}")')}; later+=[f'{t}.{k}' for k in export_public.PUBLIC[t].split() if k not in have]; export_public.PUBLIC[t]=' '.join(k for k in export_public.PUBLIC[t].split() if k in have)
            D_=export_public.D_; new={t for t in export_public.PUBLIC if t not in n}   # a view that is new, or that reads a table or a column of the next release, waits for it
            cols=[x.split('.') for x in later]; had={r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='view'")}; named=read('data/DICTIONARY.md').decode()+'\n'   # the views left out of the public copy are named there too
            for W in(D_.VIEWS,D_.PUBLIC_VIEWS):
                for v in [v for v,(_,q) in W.items() if v not in had and f'- {v}\n' not in named or any(re.search(rf'\b(?:FROM|JOIN)\s+{t}\b',q) for t in new) or any(re.search(rf'\b(?:FROM|JOIN)\s+{t}\b',q) and re.search(rf'\b{k}\b',q) for t,k in cols)]:
                    later.append(v)
                    if v in had:   # it was here before and has learned to read what is new: this release is compared with what it said then
                        said=re.search(rf'^- `{v}`: (.*)$',read('data/DICTIONARY.md').decode(),re.M); was=c.execute("SELECT sql FROM sqlite_master WHERE type='view' AND name=?",(v,)).fetchone()[0]
                        W[v]=(said.group(1) if said else W[v][0],re.sub(rf'^CREATE VIEW "?{v}"? AS ','',was))
                    else: del W[v]
            if later: print('note  columns and views for the next release, not in this one: '+', '.join(later))
            text,*_=export_public.database(tmp+'/b.sqlite',F); say('the dictionary, made again',[] if text.encode()==read('data/DICTIONARY.md') else 'it differs','the same, byte for byte')
            def bare(l):   # a release made before a key or a join was declared holds the same rows: the keys are left out of the comparison, and the index that a key replaces
                return '' if re.fullmatch(r'CREATE INDEX "(\w+)_id" ON "\1"\("id"\);',l) else re.sub(r',(PRIMARY KEY \([^)]*\)|FOREIGN KEY \([^)]*\) REFERENCES "\w+"\("\w+"\))','',l).replace('CREATE TABLE entities ("id" TEXT,"kind" TEXT,"label" TEXT)','CREATE TABLE entities(id TEXT,kind,label TEXT)') if l.startswith('CREATE ') else l
            same=sha(open(tmp+'/b.sqlite','rb').read())==m['sqlite_sha256']; a,b=[[y for y in map(bare,(l for l in sqlite3.connect(tmp+x).iterdump() if 'sqlite_stat' not in l)) if y] for x in('/a.sqlite','/b.sqlite')]   # sqlite_stat1 holds the notes of SQLite on its own indexes, and each version writes others
            say('the SQLite file, made again from tables/',[] if a==b else 'the content differs, for example: '+' <> '.join(next((x[:150],y[:150]) for x,y in zip(a+[''],b+['']) if x!=y)),'the same, byte for byte' if same else f'the same content, with other bytes (this SQLite is {sqlite3.sqlite_version} and the release used {m["made_with"]["sqlite"]}; or the program declares keys and joins that this release does not have yet)')
        c.close()
    finally: shutil.rmtree(tmp,ignore_errors=True)
    print('FAILS: '+', '.join(bad) if bad else 'all pass'); return bool(bad)
if __name__=='__main__':
    if set(sys.argv[1:])-{'--full'}: sys.exit(__doc__)
    sys.exit(main('--full' in sys.argv))
