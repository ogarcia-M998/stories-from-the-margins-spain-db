#!/usr/bin/env python3
"""Checks that a text was read in one pass: that every question was considered, and that its words were taken apart into who says what.
  python3 tools/check_pass.py contributions/<folder> [another folder…]
  python3 tools/check_pass.py --start contributions/<folder>   prints a pass.json to finish: "filled" where something was entered, "?" where you have to look
  python3 tools/check_pass.py --ids contributions/<folder>     the identifiers that documents, passages, works and characters of the folder will be given
  python3 tools/check_pass.py --page                           writes the questions into docs/READING_PASS.md and docs/READING_PASS.es.md
It reads <folder>/pass.json beside the other files. docs/READING_PASS.md explains it. For documents and works that are new, what is missing is an error;
for those that are already in the database it is a note, because they were read before the rule. It cannot say whether "nothing" is true."""
import sys,os,json,glob,datetime,collections,functools
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
import find,passages as PS,reading_pass as RP
from lib import hid
FROM='2026-12-29'   # folders made from this day on have to bring the whole pass
READ=('image','blind_rereading','htr','ocr'); NOT_THE_TEXT=('archive_staff','scholar')
def load(folder):
    """-> {'batch':[…], 'arguments', 'sayings', 'works', 'pass'}: the files of a folder"""
    o=dict(batch=[],arguments=None,sayings=None,works=None)
    for p in sorted(glob.glob(os.path.join(folder,'*.json'))):
        n=os.path.basename(p)[:-5]; d=json.load(open(p,encoding='utf-8'))
        if n in('arguments','sayings','works','pass'): o[n]=d
        elif isinstance(d,dict) and 'schema' in d and 'batch' in d: o['batch'].append(d)
    return o
@functools.lru_cache(None)
def published():
    """What the database has: (identifiers of documents and works, home of each passage, work of each edition, document or work of each record, passages taken apart, passages left out)"""
    known={r[0] for r in find.q('SELECT id FROM sources')}|{r[0] for r in find.q('SELECT id FROM works')}
    home={r[0]:r[1] for r in find.q('SELECT id,source_id FROM passages')}; of_edition={r[0]:r[1] for r in find.q('SELECT id,work_id FROM work_editions')}; home.update({r[0]:of_edition.get(r[1]) for r in find.q('SELECT id,edition_id FROM work_passages')})
    rec={r[0]:r[1] for r in find.q('SELECT id,source_id FROM claims')}; rec.update({r[0]:r[1] for r in find.q('SELECT a.id,t.source_id FROM arguments a JOIN argument_texts t ON t.id=a.text_id')}); rec.update({r[0]:r[1] for r in find.q('SELECT id,work_id FROM portrayals')}); rec.update({r[0]:r[1] for r in find.q('SELECT id,work_id FROM characters')})
    rec.update({r[0]:r[1] for r in find.q('SELECT a.id,COALESCE(e.work_id,t.source_id) FROM stances a JOIN saying_texts t ON t.id=a.text_id LEFT JOIN work_editions e ON e.id=t.edition_id')})
    apart=set()
    for r in find.q('SELECT passage_ids,work_passage_ids FROM saying_texts'): apart|={i for c in r if c for i in json.loads(c)}
    out={r[0] for r in find.q('SELECT passage_id FROM passages_left_out')} if find.q("SELECT 1 FROM sqlite_master WHERE name='passages_left_out'") else set()
    return known,home,of_edition,rec,apart,out
def look(o):
    """-> (sections with something in them, names of what is new, home of each passage, {passage: (home, words)} of this folder, documents that were read, works, what is known)"""
    known,home,of_edition,rec,_,_=published(); home,rec=(collections.ChainMap({},x) for x in(home,rec)); H={k:set() for k in RP.BY}; name={}; here={}; read=set(); note=None
    for d in o['batch'] or [None]:
        h,_,note,F=RP.homes_in(d,o['arguments'],None,o['works'] if d is (o['batch'] or [None])[0] else None,of_edition,rec)
        for k,v in h.items(): H[k]|=v
        for k,s in ((d or {}).get('sources') or {}).items():
            name[F[k]]=s.get('shelfmark') or s.get('title') or k
            if s.get('method') in READ: read.add(F[k])
        for x in (d or {}).get('passages') or []:
            s=F.get(x.get('source'),x.get('source'))
            if s and x.get('text'):
                t=PS.clean(x['text']); i=hid('T',s,t); home[i]=s
                if x.get('words_by') not in NOT_THE_TEXT: here[i]=(s,t); read.add(s)
    W=set()
    if o['works']:
        b=o['works']['batch']; ed={x['key']:hid('WK',b,'works',x['work']) for x in o['works'].get('editions') or []}
        for x in o['works'].get('works') or []: i=hid('WK',b,'works',x['key']); W.add(i); name[i]=x['title']
        for x in o['works'].get('passages') or []: i=hid('WP',b,'passages',x['key']); home[i]=ed.get(x['edition']); here[i]=(home[i],x['text'])
        for x in o['works'].get('characters') or []: rec[hid('CH',b,'characters',x['key'])]=hid('WK',b,'works',x['work'])
        for x in o['works'].get('portrayals') or []: rec[hid('PO',b,'portrayals',x['key'])]=hid('WK',b,'works',x['work'])
    if o['sayings']:
        for t in o['sayings'].get('texts') or []:
            h=next((home[i] for i in (t.get('passages') or t.get('work_passages') or []) if i in home),None)
            for c in t.get('stances') or []: rec[hid('SC',o['sayings']['batch'],t.get('key'),c.get('key'))]=h
        got={k:set() for k in RP.BY}
        def seen(k,h):
            for x in RP.SECTIONS:
                if h and k in x['seen'].split(): got[x['code']].add(h)
        RP.sayings_in(o['sayings'],seen,home,rec); [H[k].update(v) for k,v in got.items()]
    return H,name,home,here,read,W,known
def bound(o):
    """Is it a folder of after the rule, or does it bring its pass all the same?"""
    return 'pass' in o or max(str((d or {}).get('created_on') or '') for d in o['batch']+[o['works'],o['sayings']])>=FROM
def check(folder):
    """-> (errors, notes), or None if the folder brings no text"""
    o=load(folder); E=[]; A=[]
    H,name,home,here,read,W,known=look(o); texts=(read|W|{h for h,_ in here.values()})-{None}
    if not texts and 'pass' not in o: return None
    strict=bound(o)
    T=dict(reading_pass=[],passages_left_out=[])
    if 'pass' in o:
        T,e=RP.rows_of(o['pass'],home,os.path.basename(os.path.abspath(folder))); E+=e
        if o['pass'].get('batch')!=os.path.basename(os.path.abspath(folder)): E.append('"batch" is the name of the folder')
        for r in o['pass'].get('reports') or []:
            if not os.path.isfile(os.path.join(BASE,'contributions',str(r))): E.append(f'the report {r} is not there')
    answer={(r['source_id'] or r['work_id'],r['section']):r for r in T['reading_pass']}; told={h for h,_ in answer}; say=lambda h:f'{h} ({find.cut(name[h],60)})' if h in name else h
    E+=[f'{say(h)}: it is neither in this folder nor in the database' for h in sorted(told-known-texts-set(name))]
    for h in sorted(texts):
        new=h not in known; put=E if strict and new else A
        if h not in told: put.append(f'{say(h)}: the pass is missing. Nobody says which questions were considered. Start it with --start'); continue
    for (h,k),r in sorted(answer.items()):
        there=h in H[k]; new=h not in known
        if r['answer']=='nothing' and there: E.append(f'{say(h)}: {k} is "nothing", and this folder enters something there')
        if r['answer']=='filled' and not there and k!='no_field': (E if new else A).append(f'{say(h)}: {k} is "filled", and nothing of this folder is there')
        if r['answer']=='not_done': (E if new and not RP.BY[k]['second'] else A).append(f'{say(h)}: {k} is still to do: {r["why_en"]}'+('. A new text is read whole: do it now, or leave the text for later' if new and not RP.BY[k]['second'] else ''))
    apart={i for t in (o['sayings'] or {}).get('texts') or [] for i in (t.get('passages') or t.get('work_passages') or [])}
    apart|=published()[4]; out={r['passage_id'] for r in T['passages_left_out']}|published()[5]
    E+=[f'{r["passage_id"]}: it is taken apart, and also left out' for r in T['passages_left_out'] if r['passage_id'] in apart]+[f'{r["passage_id"]}: it is like {r["like_id"]}, and that passage was not taken apart' for r in T['passages_left_out'] if r['like_id'] and r['like_id'] not in apart]
    for i,(h,t) in sorted(here.items()):
        if i not in apart and i not in out: (E if strict and h not in known else A).append(f'{say(h)}: {i} was not taken apart into who says what, nor left out: «{find.cut(t,70)}»')
    bare=sorted(h for h in read if h not in known and not any(x==h for x,_ in here.values()))
    for h in bare: (E if strict else A).append(f'{say(h)}: it was read and none of its words are in "passages", so nobody can take them apart')
    import check_together; e,n=check_together.of(folder); E+=[m for m in e if m.startswith('the passage')]; A+=[m for m in n if m.startswith('the passage')]   # what check_sayings.py does not say
    return E,A
def start(folder):
    """A pass.json to finish"""
    o=load(folder); H,name,home,here,read,W,known=look(o); b=os.path.basename(os.path.abspath(folder)); d=(o['batch'] or [o['works'] or o['sayings'] or {}])[0]; day=datetime.date.today().isoformat()
    texts=sorted((read|W|{h for h,_ in here.values()})-{None})
    return dict(schema=1,batch=b,created_by=d.get('created_by') or '?',created_on=day,reports=d.get('reports') or [b+'/report.md'],texts=[dict(**{'works' if h[:3]=='WK-' else 'sources':[h]},note_en=name.get(h,''),read_on=day,answers={k:'filled' if h in H[k] else '?' for k in RP.asked('work' if h[:3]=='WK-' else 'document')}) for h in texts])
def identifiers(folder):
    o=load(folder); _,name,_,here,_,_,_=look(o)
    for i,n in sorted(name.items()): yield i,n
    for i,(h,t) in here.items(): yield i,f'{h}  «{find.cut(t,80)}»'
    w=o['works'] or {}
    for z,p in(('editions','WE'),('characters','CH'),('portrayals','PO')):
        for x in w.get(z) or []: yield hid(p,w['batch'],z,x['key']),f'{z}.{x["key"]}'
def page(write=True):
    """The questions, in both pages of the documentation. -> the pages that differ"""
    bad=[]
    for lang,f in(('en','READING_PASS.md'),('es','READING_PASS.es.md')):
        p=os.path.join(BASE,'docs',f); t=open(p,encoding='utf-8').read(); a,b='<!-- questions -->','<!-- end -->'; n=t[:t.index(a)+len(a)]+'\n\n'+RP.table(lang)+'\n\n'+t[t.index(b):]
        if n!=t:
            bad.append(f)
            if write: open(p,'w',encoding='utf-8').write(n)
    return bad
def main(a):
    if a==['--page']: print('written: '+(', '.join(page()) or 'nothing to change')); return 0
    if a[:1]==['--start'] and len(a)==2: print(json.dumps(start(a[1]),ensure_ascii=False,indent=1)); return 0
    if a[:1]==['--ids'] and len(a)==2:
        for i,n in identifiers(a[1]): print(i,n,sep='  ')
        return 0
    if not a or a[0][:2]=='--': print(__doc__); return 2
    wrong=0; many=len(a)>1; n_=0
    for f in a:
        if not os.path.isdir(f): f=os.path.dirname(f)
        if many and not bound(load(f)): continue
        r=check(f)
        if r is None: continue
        E,A=r; wrong+=bool(E); n_+=1
        if many and not E: continue
        print(f'{f}: {len(E)} errors, {len(A)} notes')
        for n,L in(('ERROR',E),('note ',A)):
            for x in L[:40]: print('  '+n,x)
            if len(L)>40: print(f'  … and {len(L)-40} more')
    if many: print(f'{n_} folders of after the rule, {wrong} with errors. {len(a)-n_} were made before it, or bring no text')
    return int(bool(wrong))
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
