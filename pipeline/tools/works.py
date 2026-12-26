"""Literary works and the like: what was written about a group, with its characters and its scenes. Reads data/works/*.json, the files that
contributions bring and tools/check_works.py of the public repository checks. docs/WORKS.md explains every field.
Nobody here is a person of the database, no scene is an event, and no edition is a source: these six tables are never read by what counts those.
Identifiers depend on the batch and the key, as in check_works.rows: a key is never used again for something else."""
import glob,os,json
from lib import hid
KIND={'works':('works','WK'),'editions':('work_editions','WE'),'passages':('work_passages','WP'),'characters':('characters','CH'),'episodes':('episodes','EP'),'portrayals':('portrayals','PO')}
# field of the file -> (column, table of the file where its key is looked for)
ONE={'work':('work_id','works'),'edition':('edition_id','editions'),'passage':('passage_id','passages'),'speaker':('speaker_id','characters')}
MANY={'by':('by_ids','characters'),'to':('to_ids','characters'),'about':('about_ids','characters'),'passages':('passage_ids','passages')}
def corrections(base):
    """What a file says that it changed, for the table of corrections: about = the identifier of the record"""
    L=[]; t=lambda v:v if v is None or isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    for p in sorted(glob.glob(os.path.join(base,'works','*.json'))):
        j=json.load(open(p,encoding='utf-8'))
        L+=[dict(about=hid(KIND[c['table']][1],j['batch'],c['table'],c['record']),what=c['field'],before=t(c.get('before')),after=t(c.get('after')),cause=c.get('cause') or 'misreading',reason=c['reason_es'],corrected_on=c['on'],batch=j['batch']) for c in j.get('corrections') or []]
    return L
def rows(base,today):
    """-> (the six tables, errors). today turns the identifier of a person, an event, a source, a collective or a place into the one of today, or None"""
    T={t:[] for t,_ in KIND.values()}; E=[]
    for p in sorted(glob.glob(os.path.join(base,'works','*.json'))):
        j=json.load(open(p,encoding='utf-8')); b=j['batch']; keys={z:{x['key'] for x in j.get(z) or []} for z in KIND}
        for z,(t,letter) in KIND.items():
            for n,x in enumerate(j.get(z) or [],1):
                w=f'works, {b}, {z}.{x["key"]}'; r=dict(id=hid(letter,b,z,x['key']),batch=b,position=n)
                def at(o,k):
                    if k not in keys[o]: E.append(f'{w}: "{k}" is not in {o}')
                    return hid(KIND[o][1],b,o,k)
                def real(i):
                    y=today(i)
                    if not y: E.append(f'{w}: {i} does not exist')
                    return y
                for f,v in x.items():
                    if f=='key' or v in(None,'',[]): continue
                    if f in ONE: r[ONE[f][0]]=at(ONE[f][1],v)
                    elif f in MANY: r[MANY[f][0]]=[at(MANY[f][1],k) for k in v]
                    elif f=='order': r['story_order']=v
                    elif f=='real_person': r['real_person_id']=real(v)
                    elif f=='place_id': r[f]=real(v)
                    elif f=='refers_to': r[f]=[dict(y,id=real(y['id'])) for y in v]
                    elif z=='characters' and f=='groups': r[f]=[dict({k:q for k,q in g.items() if k!='passage'},passage_id=at('passages',g['passage'])) for g in v]
                    else: r[f]=v
                T[t].append(r)
    return T,E
