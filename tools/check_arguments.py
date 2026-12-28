#!/usr/bin/env python3
"""Checks a record of arguments.   python3 tools/check_arguments.py contributions/<folder> [another folder…]
It reads <folder>/arguments.json. docs/ARGUMENTS.md explains every field. It says whether the file is well formed and whether every quotation
stands letter by letter in a passage of its document. It cannot say whether a paraphrase or a reading is right.
rows(file) returns the rows of the four tables, with stable identifiers, for the program that builds the database.
A file can name a text or an argument of another file as <batch>/<key>."""
import sys,os,glob,json,re,copy
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
from lib import hid,parse_date,source_key
import find,vocabulary as V_,stamp as ST
CODES={
 'discourse':tuple(V_.VOCAB['discourse']),   # the list that literary works use too
 'text.kind':('petition','claim','answer','reply','appeal','ruling','order','letter','report','statement','deed','testament','power_of_attorney'),
 'composed_by':('party','lawyer','authority','not_stated'), 'reaches_us':('copied','retold','not_stated'),
 'reasons':('given','none_given','left_out_by_edition'),
 'argument.kind':('origin','character','offence','comparison','harm','status','right','worth','measure','motive'),
 'side':('for','against','neither','unclear'), 'act':('states','doubts','asks','orders'),
 'link.kind':('answers','decides_on','takes_up'), 'basis':('stated','inferred'),
 'level':('document_tells','words_show','cannot_tell'), 'state':('proposal','accepted','rejected')}
# (required, optional)
FIELDS={
 'texts':(('key','source','images','speaker','composed_by','reaches_us','kind'),('speaker_persons','for_whom','to_whom','date','place','answers','reasons','discourse','discourse_sure','discourse_why_es','discourse_why_en','asks_es','asks_en','note_es','note_en')),
 'arguments':(('key','text','source','image','words','gist_es','kind','side','act','even_if','sure','found_by'),('gist_en','group_named','differences','note_es')),
 'links':(('from','to','kind','basis','found_by'),('note_es',)),
 'misreadings':(('source','image','before','after','reason'),()),
 'readings':(('key','on','level','does_es','against_es','would_disprove_es','reader','date','state'),('does_en','against_en','would_disprove_en','checked_by','checked_on'))}
TOP={'schema','batch','created_by','created_on','model','reports','notes','texts','arguments','links','readings','misreadings'}

def passages():
    """(source, image) -> texts, from the batches; and source -> texts, from the database"""
    P={}; D={}
    for p in glob.glob(os.path.join(BASE,'contributions','*','*.json')):
        if os.path.basename(p) in('places.json','lives.json','arguments.json','works.json','sayings.json','pass.json'): continue
        try: j=json.load(open(p,encoding='utf-8'))
        except ValueError: continue
        S=j.get('sources') if isinstance(j,dict) else None
        if not isinstance(S,dict): continue
        for x in j.get('passages') or []:
            o=S.get(x.get('source')) or {}; s=o.get('id') or (o and hid('F',source_key(o))); a=x.get('image_from'); b=x.get('image_to') or a
            if s and a is not None:
                for i in range(a,b+1): P.setdefault((s,i),[]).append(x.get('text') or '')
    for l in open(os.path.join(BASE,'data','tables','passages.jsonl'),encoding='utf-8'):
        r=json.loads(l); D.setdefault(r.get('source_id'),[]).append(r.get('text') or '')
    return P,D

def fresh(folder):
    """The documents and the people that wait in the same folder. They have no identifier yet: these are the ones that they will be given. -> (documents, people)"""
    S=set(); H=set()
    for p in glob.glob(os.path.join(folder,'*.json')):
        try: d=json.load(open(p,encoding='utf-8'))
        except ValueError: continue
        if not isinstance(d,dict) or not isinstance(d.get('persons'),dict): continue
        d=copy.deepcopy(d); ST.stamp(d,set(),{},{}); S|={x['id'] for x in (d.get('sources') or {}).values()}; H|={x['id'] for x in d['persons'].values()}
    return S,H

def others(j):
    """The texts and arguments of other files that this one names as <batch>/<key>"""
    names={r for x in j.get('texts') or [] for r in x.get('answers',[])}|{x.get('text') for x in j.get('arguments') or []}|{x.get(k) for x in j.get('links') or [] for k in('from','to')}|{r for x in j.get('readings') or [] for r in x.get('on',[])}
    T={}; G={}
    for b in sorted({n.split('/')[0] for n in names if n and '/' in n}):
        p=os.path.join(BASE,'contributions',b,'arguments.json')
        if not os.path.exists(p): continue
        o=json.load(open(p,encoding='utf-8'))
        T.update({f'{b}/{x["key"]}':x for x in o['texts']}); G.update({f'{b}/{x["key"]}':{**x,'text':f'{b}/{x["text"]}'} for x in o['arguments']})
    return T,G

def check(folder):
    """-> (errors, notes, the file)"""
    p=folder if folder.endswith('.json') else os.path.join(folder,'arguments.json'); E=[]; A=[]
    try: j=json.load(open(p,encoding='utf-8'))
    except (OSError,ValueError) as x: return [f'{p}: {x}'],[],None
    E+=[f'unknown key "{k}"' for k in j if k not in TOP]
    for z,(must,may) in FIELDS.items():
        for n,x in enumerate(j.get(z) or []):
            w=f'{z}.{x.get("key",n)}'
            E+=[f'{w}: missing "{k}"' for k in must if x.get(k) in(None,'',[])]
            E+=[f'{w}: unknown field "{k}"' for k in x if k not in must+may]
            for k,c in(('kind',{'texts':'text.kind','arguments':'argument.kind','links':'link.kind'}.get(z)),('composed_by',)*2,('reaches_us',)*2,('side',)*2,('act',)*2,('basis',)*2,('level',)*2,('state',)*2,('reasons',)*2,('discourse',)*2):
                if c and k in x and x[k] not in CODES[c]: E.append(f'{w}: {k} "{x[k]}" is not one of {", ".join(CODES[c])}')
            if x.get('date'):
                try: parse_date(x['date'])
                except ValueError as e: E.append(f'{w}: {e}')
    keys=[x.get('key') for z in('texts','arguments','readings') for x in j.get(z) or []]
    E+=[f'"{k}" is used twice' for k in sorted({k for k in keys if keys.count(k)>1},key=str)]
    if E: return E,A,j
    T={x['key']:x for x in j['texts']}; G={x['key']:x for x in j['arguments']}; own=dict(G); P,D=passages()
    T2,G2=others(j); mine=set(T); T={**T2,**T}; G={**G2,**G}
    for n,x in enumerate(j.get('misreadings') or []):   # a passage that was badly copied: the quotations follow the new reading
        k=(x['source'],x['image']); new=[p.replace(x['before'],x['after']) for p in P.get(k,[])]
        if not any(x['before'] in p or x['after'] in p for p in P.get(k,[])): E.append(f'misreadings.{n}: neither reading is in a passage of that image')
        P[k]=new
    whole={s:list(v) for s,v in D.items()}
    for (s,_),v in P.items(): whole.setdefault(s,[]).extend(v)
    src={r[0] for r in find.db().execute('SELECT id FROM sources')}; per={r[0] for r in find.db().execute('SELECT id FROM persons')}; said=set(); S_,H_=fresh(os.path.dirname(p)); src|=S_; per|=H_
    for k,x in T.items():
        if k not in mine: continue
        if x.get('discourse') and not(x.get('discourse_sure') in(1,2,3) and x.get('discourse_why_es')): E.append(f'texts.{k}: "discourse" needs discourse_sure, 1 to 3, and discourse_why_es')
        if not x.get('discourse') and (x.get('discourse_sure') or x.get('discourse_why_es')): E.append(f'texts.{k}: discourse_sure and discourse_why_es go with "discourse"')
        if x['source'] not in src: E.append(f'texts.{k}: {x["source"]} is not in the database')
        E+=[f'texts.{k}: the person {i} is not in the database' for i in x.get('speaker_persons',[]) if i not in per]
        E+=[f'texts.{k}: answers "{t}", which is not here' for t in x.get('answers',[]) if t not in T or t==k]
        if not any(a['text']==k for a in G.values()): A.append(f'texts.{k}: no argument')
    for k,x in own.items():
        w=f'arguments.{k}'; t=T.get(x['text'])
        if not t: E.append(f'{w}: the text "{x["text"]}" is not here'); continue
        if x['source']!=t['source'] or x['image'] not in t['images']: E.append(f'{w}: image {x["image"]} is not one of the images of its text')
        here=P.get((x['source'],x['image']))
        if here is not None: ok=any(x['words'] in p for p in here)
        else: ok=any(x['words'] in p for p in D.get(x['source'],[]))
        if not ok: E.append(f'{w}: these words are in no passage of image {x["image"]}: «{x["words"]}»')
        if x['sure'] not in(1,2,3): E.append(f'{w}: "sure" is 1, 2 or 3')
        if x['found_by'] not in(1,2): E.append(f'{w}: "found_by" is 1 or 2')
        if not isinstance(x['even_if'],bool): E.append(f'{w}: "even_if" is true or false')
        q=(x['text'],x['image'],x['words'])
        if q in said: E.append(f'{w}: the same words of the same text are here twice')
        said.add(q)
        g=x.get('group_named')
        if g and not any(g in p for p in whole.get(x['source'],[])): A.append(f'{w}: the name "{g}" is not in that document. Copy the name as the text writes it')
    seen=set()
    for n,x in enumerate(j.get('links') or []):
        a,b=G.get(x['from']),G.get(x['to'])
        if not a or not b: E.append(f'links.{n}: {x["from"]} -> {x["to"]}: one of them is not here'); continue
        if a['text']==b['text']: E.append(f'links.{n}: {x["from"]} and {x["to"]} are in the same text')
        if a['text'] in T and b['text'] in T:
            da,db=parse_date(T[a['text']].get('date'))[1],parse_date(T[b['text']].get('date'))[0]
            if da and db and da<db: E.append(f'links.{n}: {x["from"]} cannot answer {x["to"]}, which was said later')
        if (x['from'],x['to']) in seen: E.append(f'links.{n}: {x["from"]} -> {x["to"]} is here twice')
        seen.add((x['from'],x['to']))
    for x in j.get('readings') or []:
        E+=[f'readings.{x["key"]}: "{a}" is not here' for a in x['on'] if a not in G]
        if x['state']!='proposal' and not(x.get('checked_by') and x.get('checked_on')): E.append(f'readings.{x["key"]}: only a person can accept or reject a reading. Say who and when')
    return E,A,j

def rows(p):
    """{table: [rows]}. The identifiers depend on the batch and the key, so a key is never used again for something else"""
    j=json.load(open(p,encoding='utf-8')); b=j['batch']; I={}
    for z,q in(('texts','AT'),('arguments','AG'),('readings','AR')):
        for x in j.get(z) or []: I[x['key']]=hid(q,b,x['key'])
    at=lambda k: I[k] if '/' not in k else hid('AT' if k in T2 else 'AG',*k.split('/',1))   # <batch>/<key> gives the identifier that the other file has
    T2,_=others(j)
    pick=lambda x,z,but=(): {k:x.get(k) for k in FIELDS[z][0]+FIELDS[z][1] if k not in but and k!='key'}
    R={'argument_texts':[],'arguments':[],'argument_links':[],'argument_readings':[]}
    for x in j['texts']:
        R['argument_texts'].append({'id':I[x['key']],'batch':b,**pick(x,'texts'),'answers':[at(k) for k in x.get('answers',[])]})
    for x in j['arguments']: R['arguments'].append({'id':I[x['key']],'batch':b,**pick(x,'arguments'),'text':at(x['text'])})
    for x in j.get('links') or []: R['argument_links'].append({'id':hid('AL',b,x['from'],x['to']),'batch':b,**pick(x,'links'),'from':at(x['from']),'to':at(x['to'])})
    for x in j.get('readings') or []: R['argument_readings'].append({'id':I[x['key']],'batch':b,**pick(x,'readings'),'on':[at(k) for k in x['on']]})
    return R

if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    bad=0
    for f in sys.argv[1:]:
        E,A,j=check(f); bad+=len(E); print(f)
        for e in E: print('  ERROR ',e)
        for a in A: print('  note  ',a)
        if j and not E: print('  '+', '.join(f'{len(j.get(z) or [])} {z}' for z in FIELDS))
        print(f'  {len(E)} errors, {len(A)} notes')
    sys.exit(1 if bad else 0)
