"""Gives an identifier to everything new in a batch, once. A batch in data/batches/ always carries its identifiers; nothing computes them again."""
from lib import *
QUOTE=('quote','quote_en','quote_language')
def content(h,ref,src):
    """What a claim says, without its identifier or its quotations: two claims with the same content are the same claim."""
    o={k:v for k,v in h.items() if k not in QUOTE+('id','key') and v not in(None,'',[],{})}
    o['source']=src(h['source']); o['page']=h.get('page') or src(h['source'],'page'); o['method']=h.get('method') or src(h['source'],'method')
    for k in('subject','object','speaker_id','on_behalf_of','heard_from','said_in','decided_by'):
        if o.get(k): o[k]=ref(o[k]) or o[k]
    for m in o.get('money') or []:
        pass
    o['money']=[{k:(ref(v) or v) if k in('counterpart','collected_by') else v for k,v in m.items()} for m in o.get('money') or []]
    o['measures']=[{k:(ref(v) or v) if k=='out_of_id' else v for k,v in m.items()} for m in o.get('measures') or []]
    for k in('superseded_by','rests_on','rival_of','same_statement','answers','answered_by'): o.pop(k,None)
    return {k:v for k,v in o.items() if v not in(None,'',[],{})}
def refs(d):
    T={k:o.get('id') for z in IDS.values() for k,o in (d.get(z) or {}).items()}
    return lambda k:k if k and ID.fullmatch(str(k)) else T.get(k)
def sources(d): return lambda k,f='id':d['sources'][k].get(f) if k in (d.get('sources') or {}) else k if f=='id' and re.fullmatch(r'F-[0-9a-f]{12}',str(k)) else None
def stamp(d,taken,by_shelf,by_content):
    """taken: set of every identifier ever given; by_shelf: source key -> id; by_content: hash of content -> claim id. Changes d. -> number of new identifiers"""
    n=0
    for k,o in (d.get('sources') or {}).items():
        if not o.get('id'):
            q=source_key(o); o['id']=by_shelf.get(q) or new_id('F',taken,q); n+=o['id'] not in taken; taken.add(o['id']); by_shelf[q]=o['id']
    for p,z in IDS.items():
        for k,o in (d.get(z) or {}).items():
            if not o.get('id'): o['id']=new_id(p,taken,d['batch'],k); taken.add(o['id']); n+=1
    r,s=refs(d),sources(d)
    for h in d.get('claims') or []:
        c=sha(content(h,r,s))
        if not h.get('id'): h['id']=by_content.get(c) or new_id('H',taken,c); n+=h['id'] not in taken; taken.add(h['id'])
        by_content.setdefault(c,h['id'])
    return n
