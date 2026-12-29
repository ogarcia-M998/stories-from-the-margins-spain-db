#!/usr/bin/env python3
"""python3 tools/places.py pending <name>   writes places-work/pending-<name>.json: wordings with no place yet
python3 tools/places.py merge            joins places-work/places-*.json into data/places.json
python3 tools/places.py merge --allow-fewer "<reason>"   the only way to write fewer places or wordings than before
Coordinates of this project come from the model's knowledge until checked = 1: compare them with a gazetteer before drawing a map."""
import sys,os,glob,sqlite3,collections,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
T=BASE+'places-work/'; F=BASE+'data/places.json'
SAME=JOINED_PLACES
km=lambda a,b:math.hypot((a['lat']-b['lat'])*111,(a['lon']-b['lon'])*85)
def pending(name):
    done={r['wording'] for p in glob.glob(T+'pending-*.json') for r in read_json(p)}; old=read_json(F); known={norm(k) for k in list(old['wordings'])+list(old.get('not_located') or {})}
    c=sqlite3.connect('file:'+BASE+'generated/marginalia.sqlite?mode=ro',uri=True); ctx=collections.defaultdict(list)
    for w,q,t in c.execute("SELECT place_text,predicate,COALESCE(date_text,'')||' '||batch FROM claims WHERE place_text IS NOT NULL UNION ALL SELECT r.place_text,c.predicate,COALESCE(c.date_text,'')||' '||c.batch FROM place_readings r JOIN claims c ON c.id=r.claim_id"):
        if len(ctx[w])<3: ctx[w].append(q+' '+t)
    R=[dict(wording=w,uses=len(x),context=x) for w,x in sorted(ctx.items()) if w not in done and norm(w) not in known]
    write_json(T+f'pending-{name}.json',R); print(len(R),'wordings without a place')
def merge(why):
    L={}; W={}; N={}; bad=[]
    for p in sorted(glob.glob(T+'places-*.json')):
        d=read_json(p)
        for x in d['places']:
            y=L.get(x['id'])
            if y and km(x,y)>max(5,x['radius_km'],y['radius_km']): bad.append(f'{x["id"]}: {round(km(x,y))} km apart in two files')
            L.setdefault(x['id'],x)
        for k,v in d['wordings'].items():   # one wording, one place: the same name may be two places far apart, and the newest must not take the records of the other
            a,b=[z['id'] if isinstance(z,dict) else z for z in(W.get(k,v),v)]
            if SAME.get(a,a)!=SAME.get(b,b) and k not in(d.get('moved') or {}): bad.append(f'"{k}" already goes to {a}, and {os.path.basename(p)} sends it to {b}. Write the new one with its province or country, or give the reason in "moved"')
        W.update(d['wordings']); N.update(d.get('not_located') or {})
    fixed=read_json(T+'corrections.json') if os.path.exists(T+'corrections.json') else {}
    if fixed:
        for i,x in fixed.items():
            if i not in L: bad.append(f'corrections.json: {i} does not exist'); continue
            L[i].update({k:x[k] for k in('lat','lon','radius_km','checked','region','province','country') if x.get(k) is not None}); L[i]['note']=((L[i].get('note') or '')+' '+x.get('reason','')).strip()
    for a,b in SAME.items():
        if a in L and b in L: L.pop(a); W={k:({**v,'id':b} if isinstance(v,dict) and v['id']==a else b if v==a else v) for k,v in W.items()}
    idof=lambda v:v['id'] if isinstance(v,dict) else v
    bad+=[f'"{k}" goes to {idof(v)}, which does not exist' for k,v in W.items() if idof(v) not in L]
    N={k:v for k,v in N.items() if k not in W}
    old=read_json(F) if os.path.exists(F) else {'places':[],'wordings':{}}
    for x in old['places']:   # the regions were put in order in places.json itself: a working file does not undo that. To change one, use corrections.json
        if x.get('region') and x['id'] in L and 'region' not in fixed.get(x['id'],{}): L[x['id']]['region']=x['region']
    lp=sorted({x['id'] for x in old['places']}-set(L)); lw=sorted(set(old['wordings'])-set(W))
    if (lp or lw) and not why: bad.append(f'this would lose {len(lp)} places and {len(lw)} wordings ({", ".join((lp+lw)[:5])}…). A file is missing from places-work/? If it is meant: --allow-fewer "<reason>"')
    if bad: print('NOTHING WAS CHANGED\n'+'\n'.join(bad)); return 1
    write_json(F,{'places':sorted(L.values(),key=lambda x:x['id']),'wordings':dict(sorted(W.items())),'not_located':N}); print(len(L),'places,',len(W),'wordings,',len(N),'not located'+(f'. Lost on purpose: {why}' if lp or lw else ''))
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['pending'] and len(a)==2: pending(a[1])
    elif a[:1]==['merge'] and (len(a)==1 or len(a)==3 and a[1]=='--allow-fewer' and a[2].strip()): sys.exit(merge(a[2] if len(a)==3 else None))
    else: sys.exit(__doc__)
