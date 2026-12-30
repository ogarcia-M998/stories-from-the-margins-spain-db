#!/usr/bin/env python3
"""Checks a record of literary and other cultural works.   python3 tools/check_works.py contributions/<folder> [another folder…]
It reads <folder>/works.json. docs/WORKS.md explains every field. It says whether the file is well formed, whether every quotation stands letter
by letter in a passage, and whether every passage stands in the report. It cannot say whether a summary or a reading of a scene is right.
rows(file) returns the rows of the six tables, with stable identifiers, for the program that builds the database. No row is a person, an event,
a claim or a source of the database: whatever counts those never meets anything invented."""
import sys,os,json,re
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
from lib import hid,parse_date
import find,vocabulary as V_
CODES={
 'discourse':tuple(V_.VOCAB['discourse']),
 'truth':('fiction','presented_as_true','mixed'),
 'form':('novel','short_novel','tale','play','poem','song','sketch','essay','other'),
 'read':('whole','part','not_opened'),
 'edition_kind':('first','later','collected','facsimile','modern','unknown'),
 'read_from':('image','ocr'),
 'source_role':tuple(V_.VOCAB['source_role']),
 'character.kind':('fictional','real_person_in_fiction','presented_as_real','unclear'),
 'sex':('male','female','unknown','group'),
 'place_kind':('real','invented','not_located'),
 'place_role':('set_there','told_of'),
 'voice_in_work':('author','narrator','character','stage_direction','lyric','quoted_text'),
 'name_use':tuple(V_.VOCAB['name_use'])}
# (required, optional)
FIELDS={
 'works':(('key','title','author','form','language','truth','discourse','read','read_note_es','groups','summary_es','summary_en'),('part_of','written','first_printed','dates_note_es','refers_to')),
 'editions':(('key','work','title','place','printer','year','edition_kind','url','page_images_es','opened_on','read_from','reuse'),('holder','role','note_es')),
 'passages':(('key','edition','page','image','text','read_from'),()),
 'characters':(('key','work','name','kind','sex','summary_es','summary_en','pages'),('other_names','age','groups','turns_out_es','turns_out_en','real_person','real_person_basis_es')),
 'episodes':(('key','work','order','title_es','title_en','what_es','what_en','place','place_kind','place_role','pages'),('by','to','acts','place_id','story_time','passages')),
 'portrayals':(('key','work','passage','words','voice_in_work','about','name_use','gist_es','gist_en','sure','found_by'),('speaker','speaker_es','groups','group_named','race_word','attributes','bases','note_es')),
 'leads':(('what','why_es','seen_in'),('note_es',))}
ATTRIBUTE=('what_es','what_en','words','stance','of_whom','note_es')
BASIS=('basis','words','told','use','sure','note_es')
TOP={'schema','batch','created_by','created_on','model','reports','notes','corrections'}|set(FIELDS)
CODE_OF={('works','discourse'):'discourse',('works','truth'):'truth',('works','form'):'form',('works','read'):'read',('editions','edition_kind'):'edition_kind',('editions','read_from'):'read_from',('editions','role'):'source_role',('passages','read_from'):'read_from',
 ('characters','kind'):'character.kind',('characters','sex'):'sex',('episodes','place_kind'):'place_kind',('episodes','place_role'):'place_role',('portrayals','voice_in_work'):'voice_in_work',('portrayals','name_use'):'name_use'}
# what the words must say for "blood" and "race", in the languages of the works: Spanish, French, Catalan, Portuguese, Italian, English and German
_B=r'sangre|\b(?:sangs?|sangues?|blood|blut)\b'
SAYS=dict(blood=re.compile(_B,re.I),race=re.compile(r'raza|casta|semita|\b(?:races?|ra[çc]as?|razz[ae]|rassen?|castes?|s[eé]mites?)\b|'+_B,re.I))
TABLES={'works':('works','WK'),'editions':('work_editions','WE'),'passages':('work_passages','WP'),'characters':('characters','CH'),'episodes':('episodes','EP'),'portrayals':('portrayals','PO')}
flat=lambda s: re.sub(r'\s+',' ',re.sub(r'(?m)^>\s?','',s)).strip()

def check(folder):
    """-> (errors, notes, the file)"""
    p=folder if folder.endswith('.json') else os.path.join(folder,'works.json'); E=[]; A=[]
    try: j=json.load(open(p,encoding='utf-8'))
    except (OSError,ValueError) as x: return [f'{p}: {x}'],[],None
    E+=[f'unknown key "{k}"' for k in j if k not in TOP]+[f'missing "{k}"' for k in('batch','created_by','created_on','reports','works') if not j.get(k)]
    for z,(must,may) in FIELDS.items():
        for n,x in enumerate(j.get(z) or []):
            w=f'{z}.{x.get("key",n)}'
            E+=[f'{w}: missing "{k}"' for k in must if x.get(k) in(None,'') or x.get(k)==[] and k not in('about','groups')]
            E+=[f'{w}: unknown field "{k}"' for k in x if k not in must+may]
            for k,v in x.items():
                c=CODE_OF.get((z,k))
                if c and v not in CODES[c]: E.append(f'{w}: {k} "{v}" is not one of {", ".join(CODES[c])}')
            for k in('written','first_printed','year'):
                if x.get(k):
                    try: parse_date(x[k])
                    except ValueError as e: E.append(f'{w}: {e}')
        K=[x.get('key') for x in j.get(z) or [] if 'key' in x]; E+=[f'{z}: "{k}" is used twice' for k in sorted({k for k in K if K.count(k)>1})]
    if E: return E,A,j
    I={z:{x['key']:x for x in j.get(z) or []} for z in TABLES}; W,D,P,C=I['works'],I['editions'],I['passages'],I['characters']
    q=lambda s: {r[0] for r in find.db().execute(s)}
    known={t:q(f'SELECT id FROM {t}') for t in('persons','places','events','sources','collectives')}; ever=set().union(*known.values())
    groups,acts=set(V_.GROUPS),set(V_.VOCAB['mechanism'])
    said=''
    for r in j['reports']:
        try: said+=open(os.path.join(BASE,'contributions',r),encoding='utf-8').read()+'\n'
        except OSError: E.append(f'the report {r} is not there')
    said=flat(said)
    group=lambda w,L: E.extend(f'{w}: the group "{g}" is not in the list' for g in L if g not in groups)
    for z in('editions','characters','episodes','portrayals'): E+=[f'{z}.{k}: the work "{x["work"]}" is not here' for k,x in I[z].items() if x['work'] not in W]
    E+=[f'passages.{k}: the edition "{x["edition"]}" is not here' for k,x in P.items() if x['edition'] not in D]
    if E: return E,A,j
    work_of=lambda k: D[P[k]['edition']]['work']
    for k,x in W.items():
        group(f'works.{k}',x['groups'])
        if not any(d['work']==k for d in D.values()): E.append(f'works.{k}: no edition')
        E+=[f'works.{k}: {r.get("id")} is not in the database' for r in x.get('refers_to',[]) if r.get('id') not in ever]
        E+=[f'works.{k}: say why it refers to {r.get("id")}' for r in x.get('refers_to',[]) if not r.get('why_es')]
    E+=[f'editions.{k}: the link does not open a page' for k,x in D.items() if not re.match(r'https?://[^/]+/.+',x['url'])]
    E+=[f'passages.{k}: this text is not in the report' for k,x in P.items() if flat(x['text']) not in said]
    for k,x in C.items():
        w=f'characters.{k}'; group(w,[g.get('code') for g in x.get('groups',[])])
        for g in x.get('groups',[]):
            if not g.get('word') or g.get('passage') not in P: E.append(f'{w}: a group needs its "word" and the "passage" that says it'); continue
            if g['word'] not in P[g['passage']]['text']: E.append(f'{w}: the word "{g["word"]}" is not in {g["passage"]}')
        if x.get('real_person') and x['real_person'] not in known['persons']|known['collectives']: E.append(f'{w}: {x["real_person"]} is no person or collective of the database')
        if x.get('real_person') and not(x['kind'] in('real_person_in_fiction','presented_as_real') and x.get('real_person_basis_es')): E.append(f'{w}: "real_person" needs kind real_person_in_fiction or presented_as_real, and real_person_basis_es')
    orders=set()
    for k,x in I['episodes'].items():
        w=f'episodes.{k}'
        for c in x.get('by',[])+x.get('to',[]):
            if c not in C or C[c]['work']!=x['work']: E.append(f'{w}: the character "{c}" is not in that work')
        E+=[f'{w}: the act "{a}" is not a mechanism' for a in x.get('acts',[]) if a not in acts]
        if x.get('place_id') and x['place_id'] not in known['places']: E.append(f'{w}: {x["place_id"]} is not in the database')
        if x.get('place_id') and x['place_kind']!='real': E.append(f'{w}: only a real place has "place_id"')
        E+=[f'{w}: the passage "{a}" is not of that work' for a in x.get('passages',[]) if a not in P or work_of(a)!=x['work']]
        if (x['work'],x['order']) in orders: E.append(f'{w}: order {x["order"]} is used twice in the work')
        orders.add((x['work'],x['order']))
    seen=set()
    for k,x in I['portrayals'].items():
        w=f'portrayals.{k}'; group(w,x.get('groups',[])); t=P.get(x['passage'])
        if not t or work_of(x['passage'])!=x['work']: E.append(f'{w}: the passage "{x["passage"]}" is not of that work'); continue
        E+=[f'{w}: {f} «{x[f]}» is not in the passage' for f in('words',) if x[f] not in t['text']]
        E+=[f'{w}: {f} "{x[f]}" is not in its words' for f in('group_named','race_word') if x.get(f) and x[f] not in x['words']]
        if x['voice_in_work']=='character' and not(x.get('speaker') or x.get('speaker_es')): E.append(f'{w}: a character speaks. Say which: "speaker" or "speaker_es"')
        E+=[f'{w}: the character "{c}" is not in that work' for c in x['about']+([x['speaker']] if x.get('speaker') else []) if c not in C or C[c]['work']!=x['work']]
        if not x['about'] and not x.get('groups'): E.append(f'{w}: about nobody. Fill "about" or "groups"')
        for n,a in enumerate(x.get('attributes') or []):
            v=f'{w}.attributes[{n}]'
            E+=[f'{v}: missing "{f}"' for f in('what_es','what_en','words','stance') if not a.get(f)]+[f'{v}: unknown field "{f}"' for f in a if f not in ATTRIBUTE]
            if a.get('words') and a['words'] not in x['words']: E.append(f'{v}: «{a["words"]}» is not in the words of the portrayal')
            for f,l in(('stance','attribute_stance'),('of_whom','attribute_of')):
                if a.get(f) and a[f] not in V_.VOCAB[l]: E.append(f'{v}: {f} "{a[f]}" is not one of {", ".join(V_.VOCAB[l])}')
            if a.get('stance')=='denied' and not a.get('of_whom'): E.append(f'{v}: something is denied. Say of whom: "of_whom"')
        for n,a in enumerate(x.get('bases') or []):
            v=f'{w}.bases[{n}]'
            E+=[f'{v}: missing "{f}"' for f in BASIS[:5] if not a.get(f)]+[f'{v}: unknown field "{f}"' for f in a if f not in BASIS]
            if a.get('words') and a['words'] not in x['words']: E.append(f'{v}: «{a["words"]}» is not in the words of the portrayal')
            for f,l in(('basis','grounds'),('told','basis_told'),('use','basis_use')):
                if a.get(f) and a[f] not in V_.VOCAB[l]: E.append(f'{v}: {f} "{a[f]}" is not one of {", ".join(V_.VOCAB[l])}')
            if a.get('sure') not in(1,2,3): E.append(f'{v}: "sure" is 1 to 3')
            if (a.get('told')=='inferred' or a.get('basis')=='other') and not a.get('note_es'): E.append(f'{v}: inferred or other: "note_es" says what leads to it')
            if a.get('told')=='in_the_name' and not x.get('group_named'): E.append(f'{v}: in_the_name: which name? "group_named"')
            if a.get('basis') in('blood','race') and not SAYS[a['basis']].search(a.get('words','')): E.append(f'{v}: {a["basis"]} only when the words say it. If not, "descent"')
        if x['sure'] not in(1,2,3) or x['found_by'] not in(1,2): E.append(f'{w}: "sure" is 1 to 3 and "found_by" is 1 or 2')
        if (x['passage'],x['words']) in seen: E.append(f'{w}: the same words are here twice')
        seen.add((x['passage'],x['words']))
    for n,c in enumerate(j.get('corrections') or []):
        w=f'corrections[{n}]'; x=I.get(c.get('table'),{}).get(c.get('record'))
        if not x: E.append(f'{w}: {c.get("table")}.{c.get("record")} is not here'); continue
        if not c.get('field') or not c.get('reason_es') or not c.get('on') or 'before' not in c: E.append(f'{w}: it needs "field", "before", "after", "reason_es" and "on"')
        last=[d for d in j['corrections'] if all(d.get(f)==c.get(f) for f in('table','record','field'))][-1]
        if last is c and c.get('after')!=x.get(c.get('field')): E.append(f'{w}: "after" is not what the record says now')
        if c.get('before')==c.get('after'): E.append(f'{w}: nothing changes')
    used={x['passage'] for x in I['portrayals'].values()}|{a for x in I['episodes'].values() for a in x.get('passages',[])}|{g['passage'] for x in C.values() for g in x.get('groups',[]) if 'passage' in g}
    A+=[f'passages.{k}: nothing rests on it' for k in P if k not in used]+[f'passages.{k}: read from the machine text and not from the image' for k,x in P.items() if x['read_from']=='ocr']
    return E,A,j

def rows(p):
    """{table: [rows]}. The identifiers depend on the batch and the key, so a key is never used again for something else"""
    j=json.load(open(p,encoding='utf-8')); b=j['batch']; at=lambda z,k: k and hid(TABLES[z][1],b,z,k)
    R={}
    for z,(t,_) in TABLES.items():
        R[t]=[]
        for x in j.get(z) or []:
            r={'id':at(z,x['key']),'batch':b,**{k:x.get(k) for k in FIELDS[z][0]+FIELDS[z][1] if k!='key'}}
            for f,o in(('work','works'),('edition','editions'),('passage','passages'),('speaker','characters')):
                if f in r: r[f]=at(o,r[f])
            for f,o in(('by','characters'),('to','characters'),('about','characters'),('passages','passages')):
                if f in r: r[f]=[at(o,k) for k in r[f] or []]
            if z=='characters': r['groups']=[{**g,'passage':at('passages',g['passage'])} for g in r['groups'] or []]
            R[t].append(r)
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
