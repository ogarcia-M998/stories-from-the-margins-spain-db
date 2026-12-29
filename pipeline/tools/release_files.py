#!/usr/bin/env python3
"""python3 tools/release_files.py <clone of the public repository> manifest [built-twice=yes|no]
python3 tools/release_files.py <clone of the public repository> tests <folder with the outputs of the checks>
Writes what a release says of itself: releases/<release>/manifest.json, provenance.json and tests.json, data/manifest.json, releases/releases.json, docs/PROVENANCE.md and the generated part of docs/SCHEMA_HISTORY.md.
It reads only the clone, so the same command gives the same files, but for the date."""
import sys,os,json,re,subprocess,hashlib,sqlite3,tempfile,glob,platform,datetime,shutil,collections
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
def dump(p,x): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
def read(p): return json.load(open(p,encoding='utf-8'))
def shape(c):
    """every table with its columns, every view and every code"""
    T={t:[r[1] for r in c.execute(f'PRAGMA table_info("{t}")')] for t, in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY 1").fetchall()}
    return dict(tables=T,views=[v for v, in c.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY 1")],codes=[f'{a}:{b}' for a,b in c.execute('SELECT vocabulary,code FROM vocabulary ORDER BY 1,2')] if 'vocabulary' in T else [])
def differ(a,b):
    """what the shape b has and a had not, and the other way round"""
    X=lambda s:{f'{t}.{k}' for t,L in s['tables'].items() for k in L}
    d=dict(new_tables=sorted(set(b['tables'])-set(a['tables'])),gone_tables=sorted(set(a['tables'])-set(b['tables'])),new_views=sorted(set(b['views'])-set(a['views'])),gone_views=sorted(set(a['views'])-set(b['views'])),new_codes=sorted(set(b['codes'])-set(a['codes'])),gone_codes=sorted(set(a['codes'])-set(b['codes'])))
    d['new_columns']=sorted(x for x in X(b)-X(a) if x.split('.')[0] in a['tables']); d['gone_columns']=sorted(x for x in X(a)-X(b) if x.split('.')[0] in b['tables']); return {k:v for k,v in d.items() if v}
def tool(R):
    sys.dont_write_bytecode=True; sys.path.insert(0,R+'tools'); import packed; return packed
def opened(R):
    t=tempfile.NamedTemporaryFile(suffix='.sqlite',delete=False); t.write(tool(R).content(R)); t.close(); return t.name
def rows(c): return {t:c.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t, in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY 1").fetchall()}
def history(R,L):
    p=R+'docs/SCHEMA_HISTORY.md'; t=open(p,encoding='utf-8').read(); a,b='<!-- made by tools/release_files.py -->\n','<!-- end -->'; o=['| Release | Date | Tables | Columns | What changed |','|---|---|---|---|---|']; name=dict(new_tables='new tables',gone_tables='tables taken out',new_columns='new columns',gone_columns='columns taken out',new_views='new views',gone_views='views taken out',new_codes='new codes',gone_codes='codes taken out')
    same=[]
    def quiet():
        if same: o.append(f'| {same[0]["release"]}'+(f' to {same[-1]["release"]}' if len(same)>1 else '')+f' | {same[0]["date"][:10]} | {same[-1]["tables"]} | {same[-1]["columns"]} | Nothing |'); same.clear()
    for n,x in enumerate(L):
        d=x.get('schema_changes') or {}
        if n and not d: same.append(x); continue
        quiet(); o.append(f'| {x["release"]} | {x["date"][:10]} | {x["tables"]} | {x["columns"]} | '+('First public release. The starting point' if not n else '; '.join(f'{name[k]}: '+', '.join(f'`{i}`' for i in v) for k,v in d.items()))+' |')
    quiet(); i,j=t.index(a)+len(a),t.index(b); open(p,'w',encoding='utf-8').write(t[:i]+'\n'.join(o)+'\n'+t[j:])
def manifest(R,twice):
    s=opened(R); c=sqlite3.connect(s); m=dict(c.execute('SELECT key,value FROM meta')); V=m['release']; F={}; now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'); L=read(R+'releases/releases.json') if os.path.exists(R+'releases/releases.json') else []; L=[x for x in L if x['release']!=V]
    for d,_,fs in sorted(os.walk(R+'data')):
        for f in sorted(fs):
            p=os.path.join(d,f); q=os.path.relpath(p,R)
            if q!='data/manifest.json' and not f.endswith('.sqlite'): F[q]=dict(sha256=sha(p),bytes=os.path.getsize(p))
    new=[dict(folder='contributions/'+a,holds=b) for a,v,b in re.findall(r'^\| \[([^\]]+)\]\([^)]*\) \| ([\d.]+) \| (.*?) \|$',open(R+'contributions/LOADED.md',encoding='utf-8').read(),re.M) if v==V]
    n=rows(c); sh=shape(c); old=R+'releases/schema.json'; ch=differ(read(old),sh) if L and os.path.exists(old) else {}; last=L[-1] if L else None
    if last and not last.get('commit'): last['commit']=subprocess.run(['git','-C',R,'log','-1','--format=%H','origin/main','--','data/SHA256SUMS'],capture_output=True,text=True).stdout.strip() or None   # a release cannot know its own commit: the next one writes it
    x=dict(manifest=1,release=V,schema=m['schema'],made_on=now,title=m['title'],licence=m['licence_data'],how_to_cite=m['how_to_cite'],written_by=m['written_by'],warnings=[v for k,v in sorted(m.items()) if k.startswith('warning_')],
      previous=last and dict(release=last['release'],commit=last['commit'],sha256=last['sha256']),commit='the one that adds this file: git log --format=%H -1 -- releases/'+V+'/manifest.json',made_with=dict(python=platform.python_version(),sqlite=sqlite3.sqlite_version,program='pipeline/tools/build.py and pipeline/tools/export_public.py, in this same commit'),
      build_fingerprint=m.get('fingerprint'),built_twice_with_the_same_bytes=twice,sqlite_sha256=sha(s),rows=n,rows_added={t:k-last['rows'].get(t,0) for t,k in n.items() if k!=last['rows'].get(t,0)} if last else None,schema_changes=ch,contributions_added=new,
      files=F,checks=f'releases/{V}/tests.json',provenance=f'releases/{V}/provenance.json',how_to_verify='python3 tools/verify_release.py --full')
    dump(f'{R}releases/{V}/manifest.json',x); shutil.copy(f'{R}releases/{V}/manifest.json',R+'data/manifest.json'); dump(old,sh)
    L.append(dict(release=V,date=now,commit=None,sha256=F[tool(R).where(R)]['sha256'],tables=len(sh['tables']),columns=sum(map(len,sh['tables'].values())),rows=n,schema_changes=ch,manifest=f'releases/{V}/manifest.json',tests=f'releases/{V}/tests.json'))
    dump(R+'releases/releases.json',L); history(R,L); c.close(); os.unlink(s)
    sys.dont_write_bytecode=True; sys.path.insert(0,R+'tools'); import provenance; provenance.R=R; D=provenance.load(); dump(f'{R}releases/{V}/provenance.json',D); open(R+'docs/PROVENANCE.md','w',encoding='utf-8').write(provenance.text(D)); open(R+'docs/PROVENANCE.es.md','w',encoding='utf-8').write(provenance.text_es(D)); print('manifest of',V,'|',len(F),'files |',len(new),'contributions | schema changes:',ch or 'none')
def tests(R,A):
    V=read(R+'data/manifest.json')['release']; G=lambda n:open(f'{A}/{n}',encoding='utf-8').read() if os.path.exists(f'{A}/{n}') else None; T=[l for p in sorted(glob.glob(A+'/t?.txt')) for l in open(p,encoding='utf-8').read().splitlines()]
    P=[l[6:].strip() for l in T if l.startswith('ok ')]; B=[l[6:] for l in T if l.startswith('FAILS')]; ver=(G('verify.txt') or '').splitlines(); con=(G('contributions.txt') or '').splitlines(); nw=(G('no_worse.txt') or '').strip().splitlines()
    x=dict(release=V,run_on=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),python=platform.python_version(),sqlite=sqlite3.sqlite_version,
      program=dict(command='python3 pipeline/tests/run.py',what='The program that builds the database, on a small database of invented people',passed=len(P),failed=len(B),names=sorted(P),failures=B),
      data=dict(command='python3 tools/verify_release.py --full',passed=sum(l.startswith('ok ') for l in ver),failed=sum(l.startswith('FAILS ') and not l.startswith('FAILS:') for l in ver),lines=[re.sub(r'\s+',' ',l) for l in ver if l[:5] in('ok   ','FAILS')]),
      contributions=dict(command='python3 tools/check_batch.py contributions/<folder>',checked=sum(l.startswith('ok ') for l in con),failed=[l[6:] for l in con if l.startswith('FAILS')]),
      no_worse=dict(command='python3 tools/no_worse.py',against=read(R+'data/manifest.json')['previous'],result=nw[-1] if nw else None))
    LO=json.loads(G('losses.json') or 'null'); no=None if LO is None else [y['loss'] for y in LO if not y.get('reason')]   # each value that became shorter or empty, with its reason; one without a reason fails the release
    if LO is not None: x['no_worse'].update(explained=len(LO)-len(no),failed=no,each=f'releases/{V}/losses.json'); dump(f'{R}releases/{V}/losses.json',LO)
    x['all_pass']=not(B or x['data']['failed'] or x['contributions']['failed'] or no or no is None) and bool(P and x['data']['passed']); dump(f'{R}releases/{V}/tests.json',x); print('tests of',V,'| program',len(P),'of',len(P)+len(B),'| data',x['data']['passed'],'|',x['contributions']['checked'],'contributions |','all pass' if x['all_pass'] else 'SOMETHING FAILS'); return not x['all_pass']
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2 or a[1] not in('manifest','tests'): sys.exit(__doc__)
    R=os.path.abspath(a[0])+'/'; sys.exit(manifest(R,'built-twice=yes' in a) if a[1]=='manifest' else tests(R,a[2]))
