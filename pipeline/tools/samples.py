#!/usr/bin/env python3
"""Documents drawn by lot from a list, so that shares of the whole can be given. Reads data/samples/*.json, the file sample.json of a contribution.
  python3 pipeline/tools/samples.py contributions/*/sample.json     checks them
A sample is loaded once and whole, with the places that nobody can read too. The program ties each place to our document, by the number that the archive gives it."""
import json,os,glob,re,sys,collections
from lib import hid
import vocabulary as V
MUST='key name_en name_es unit_en population size list_en list_url list_taken_on rule_en rule_es seed drawn_on limits_en limits_es places'.split(); MAY='left_out_en'.split()
PLACE='position how classes drawn_ref drawn_shelfmark drawn_title drawn_dates'.split(); PMAY='read_ref read_shelfmark read_title read_dates why_empty_en'.split()
DAY=re.compile(r'\d{4}-\d\d-\d\d'); NONE=(None,'',[],{})
def rows_of(j,by_ref,name='sample'):
    """One file -> ({table: rows}, errors). by_ref: {number that the archive gives to a document: the documents that have it}"""
    E=[]; S=[]; L=[]; b=j.get('batch') or name
    E+=[f'{b}: unknown field "{k}"' for k in j if k not in('schema','batch','created_by','created_on','model','reports','notes','samples')]+[f'{b}: missing "{k}"' for k in('batch','created_by','created_on','samples') if j.get(k) in NONE]
    for x in j.get('samples') or []:
        w=f'{b}, {x.get("key")}'; n=len(E); E+=[f'{w}: missing "{k}"' for k in MUST if x.get(k) in NONE]+[f'{w}: unknown field "{k}"' for k in x if k not in MUST+MAY]
        E+=[f'{w}: {k} is a day, such as 2026-12-30' for k in('list_taken_on','drawn_on') if x.get(k) and not DAY.fullmatch(str(x[k]))]
        if n!=len(E): continue
        i=hid('SA',b,x['key']); P=x['places']; S.append(dict({k:x.get(k) for k in MUST+MAY if k not in('key','places')},id=i,batch=b))
        if [p.get('position') for p in P]!=list(range(1,x['size']+1)): E.append(f'{w}: the places go from 1 to {x["size"]}, in the order of the draw, with none left out: an empty one is written too')
        if x['size']>x['population']: E.append(f'{w}: more places than files to draw from')
        for k in('drawn_ref','read_ref'): E+=[f'{w}: {k} {r} stands in two places' for r,c in collections.Counter(p[k] for p in P if p.get(k)).items() if c>1]
        kinds={tuple(sorted(p.get('classes') or {})) for p in P}
        if len(kinds)>1: E.append(f'{w}: every place has the same classes: {sorted(kinds)}')
        for p in P:
            v=f'{w}, place {p.get("position")}'; must=[k for k in PLACE if k not in('drawn_title','drawn_dates','drawn_shelfmark')]
            E+=[f'{v}: missing "{k}"' for k in must if p.get(k) in NONE]+[f'{v}: unknown field "{k}"' for k in p if k not in PLACE+PMAY]
            h=p.get('how'); r=p.get('read_ref')
            if h not in V.VOCAB['sample_how']: E.append(f'{v}: how is one of {", ".join(V.VOCAB["sample_how"])}'); continue
            if (h=='empty')==bool(r): E.append(f'{v}: a place is empty, or it has "read_ref"')
            if h=='empty' and not p.get('why_empty_en'): E.append(f'{v}: say in "why_empty_en" why it is empty')
            if h=='drawn' and r!=p.get('drawn_ref') or h not in('drawn','empty') and r==p.get('drawn_ref'): E.append(f'{v}: "drawn" means that the file read is the one that the lot took')
            D=by_ref.get(str(r),()) if r else ()
            if len(D)>1: E.append(f'{v}: {r} is several documents: {", ".join(sorted(D))}. Join them')
            L.append(dict({k:p.get(k) or None for k in PLACE+PMAY},id=hid('SP',b,x['key'],p['position']),sample_id=i,source_id=min(D,default=None),batch=b))
    return dict(samples=S,sample_places=L),E
def rows(base,sources):
    """data/samples/*.json -> (the two tables, errors). sources: {identifier: document}"""
    by=collections.defaultdict(set); [by[str(q['pares_id'])].add(i) for i,q in sources.items() if q.get('pares_id')]
    T=dict(samples=[],sample_places=[]); E=[]
    for p in sorted(glob.glob(os.path.join(base,'samples','*.json'))):
        t,e=rows_of(json.load(open(p,encoding='utf-8')),by,os.path.basename(p)[:-5]); E+=['samples, '+m for m in e]
        for k in T: T[k]+=t[k]
    return T,E
if __name__=='__main__':
    bad=0
    for f in sys.argv[1:]:
        t,e=rows_of(json.load(open(f,encoding='utf-8')),{}); bad+=len(e); [print('  ERROR',m) for m in e]; print(f'{f}: {len(t["samples"])} samples, {len(t["sample_places"])} places, {len(e)} errors')
    sys.exit(bool(bad))
