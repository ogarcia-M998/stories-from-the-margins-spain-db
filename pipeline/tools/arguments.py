"""The reasons that documents give, and who answers whom. Reads data/arguments/*.json, the files that contributions bring and tools/check_arguments.py checks.
Identifiers depend on the batch and the key, as in check_arguments.rows: a key is never used again for something else. docs/ARGUMENTS.md explains every field."""
import glob,os,json
from lib import hid,parse_date
def names(L):
    """{(batch,key): identifier} of every text and argument of every file"""
    return {(j['batch'],x['key']):hid(q,j['batch'],x['key']) for j in L for z,q in(('texts','AT'),('arguments','AG'),('readings','AR')) for x in j.get(z) or []}
def rows(base,person,source,place,texts):
    """-> (the four tables, corrections, errors). person, source and place turn what the file says into the identifier of today; texts: {source: [passages]}"""
    L=[json.load(open(p,encoding='utf-8')) for p in sorted(glob.glob(os.path.join(base,'arguments','*.json')))]; I=names(L); E=[]; T,G,K,R,C=[],[],[],[],[]
    for j in L:
        b=j['batch']
        def at(k):
            i=I.get(tuple(k.split('/',1)) if '/' in k else (b,k))
            if not i: E.append(f'arguments, {b}: "{k}" does not exist')
            return i
        for n,x in enumerate(j.get('texts') or [],1):
            i=I[b,x['key']]; a,z=parse_date(x.get('date'))[:2]; s=source(x['source'])
            if not s: E.append(f'{i} ({b}, {x["key"]}): the source {x["source"]} does not exist')
            P=[person(p) for p in x.get('speaker_persons',[])]; E+=[f'{i} ({b}, {x["key"]}): the person {p} does not exist' for p,q in zip(x.get('speaker_persons',[]),P) if not q]
            T.append(dict({k:x.get(k) for k in('images','composed_by','reaches_us','kind','for_whom','to_whom','reasons','discourse','discourse_sure','discourse_why_es','discourse_why_en','asks_es','asks_en','note_es','note_en','place')},id=i,batch=b,position=n,source_id=s,speaker_label=x['speaker'],speaker_persons=P,date_text=x.get('date'),date_from=a,date_to=z,place_id=place(x.get('place')),answers=[at(k) for k in x.get('answers',[])]))
        for n,x in enumerate(j.get('arguments') or [],1):
            i=I[b,x['key']]; s=source(x['source'])
            if not any(x['words'] in t for t in texts.get(s,())): E.append(f'{i} ({b}, {x["key"]}): these words are in no passage of {s}: «{x["words"]}»')
            G.append(dict({k:x.get(k) for k in('image','words','gist_es','gist_en','group_named','kind','side','act','sure','found_by','differences','note_es')},id=i,batch=b,position=n,text_id=at(x['text']),source_id=s,even_if=int(x['even_if'])))
        for x in j.get('links') or []: K.append(dict(id=hid('AL',b,x['from'],x['to']),batch=b,from_id=at(x['from']),to_id=at(x['to']),kind=x['kind'],basis=x['basis'],found_by=x['found_by'],note_es=x.get('note_es')))
        for x in j.get('readings') or []:
            if x['state']!='proposal' and not(x.get('checked_by') and x.get('checked_on')): E.append(f'arguments, {b}, {x["key"]}: only a person can accept or reject a reading. Say who and when')
            R.append(dict({k:x.get(k) for k in('level','does_es','does_en','against_es','against_en','would_disprove_es','would_disprove_en','reader','state','checked_by','checked_on')},id=I[b,x['key']],batch=b,argument_ids=[at(k) for k in x['on']],read_on=x['date']))
        C+=[dict(c,about=at(c['about']),batch=b) for c in j.get('corrections') or []]
    said={g['id']:g['text_id'] for g in G}; seen=set()
    for k in K:
        if said.get(k['from_id'])==said.get(k['to_id']): E.append(f'{k["id"]}: both arguments are in the same text')
        if (k['from_id'],k['to_id']) in seen: E.append(f'{k["id"]}: the link is there twice')
        seen.add((k['from_id'],k['to_id']))
    return dict(argument_texts=T,arguments=G,argument_links=K,argument_readings=R),C,E
