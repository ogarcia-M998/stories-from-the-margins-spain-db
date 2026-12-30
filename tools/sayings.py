"""Texts broken down into who says what, and whether they say yes or no to it. Reads data/sayings/*.json, the files that contributions bring.
The public repository has the same file in tools/, where check_sayings.py uses it: change both. docs/SAYINGS.md explains every field.
Nothing here is a claim: these tables are another reading of passages that are already in the database, and nothing counts them with the claims.
Identifiers depend on the batch and the keys, except those of statements, which depend on what is said: equal parts give one statement."""
import collections,glob,json,os,re,functools
from lib import hid
import vocabulary as V
TABLES=('saying_texts','sayings','saying_roles','statements','stances','stance_records','stance_markers','idea_words','trait_ideas','interpretations','unknowns','question_replies','voices','voice_sides','voice_people','profiles','judgements','phrase_groups')
# (required, optional)
FIELDS={
 'file':(('schema','batch','created_by','created_on','reports'),('texts','trait_ideas','voices','sides','voice_people','profiles','judgements','placed','model','notes','corrections')),
 'text':(('key','readers','read_on','sayings'),('passages','work_passages','reader','note_en','statements','stances','markers','interpretations','unknowns','left_apart','replies')),
 'saying':(('key','inside','force','roles'),('words','obtained','voice','answers')),
 'role':(('role','who'),('id','group')),
 'statement':(('key','relation','kind','holds'),('subject','subject_ids','subject_group','subject_statement','object','object_ids','object_group','object_statement','norm','amount','pieces','ideas')),
 'link':(('key','kind','relation','from','to'),('from_denied','to_denied')),
 'idea':(('idea','word'),('against',)),
 'trait':(('record','words','idea'),('against','reader','read_on')),
 'voice':(('speaker','name_es','name_en','stands'),('source','work','year','through_es','through_en','why_en','reader','read_on')),
 'side':(('speaker','group','stands','why_en'),('source','work','reader','read_on')),
 'voice_person':(('speaker','id','how'),('source','work','why_en','reader','read_on')),
 'profile':(('rank','living'),('character','source','work','speaker','sex','end','words','why_en','reader','read_on')),
 'judgement':(('record','matter','reading_1'),('words','reading_2','settled','covers','why_en','reader','read_on')),
 'placed':(('record','words','group','about'),('why_en','reader','read_on')),
 'stance':(('key','saying','statement','stance','words'),('claim','same_as','tells')),
 'apart':(('id','why_en'),()),
 'marker':(('words','effect','reach'),()),
 'reach':(('stance','sure'),()),
 'interpretation':(('key','about','says_en','why_en','sure'),('rule_en','response','how','words','reader','read_on','state','checked_by','checked_on')),
 'reply':(('met','told_by'),('question','asked_en','asker','asked','asked_id','answer','words','reader','read_on','note_en')),
 'unknown':(('about','what_en','mark'),('note_en',))}
CODE={('saying','force'):'saying_force',('saying','obtained'):'obtained',('saying','voice'):'grammatical_voice',('role','role'):'saying_role',('role','group'):None,('statement','kind'):'statement_kind',('statement','holds'):'holds',('statement','norm'):'norm',
 ('link','relation'):'statement_link',('idea','idea'):'idea',('trait','idea'):'idea',('stance','stance'):'statement_stance',('marker','effect'):'marker_effect',('reach','sure'):'marker_reach',('interpretation','response'):'rule_response',('interpretation','state'):'reading_state',('unknown','mark'):'unknown_mark',('reply','met'):'question_met',('reply','told_by'):'met_told_by',('voice','stands'):'voice_stands',('side','stands'):'voice_stands',('voice_person','how'):'voice_person',('profile','rank'):'profile_rank',('profile','living'):'profile_living',('profile','sex'):'profile_sex',('judgement','matter'):'judgement_matter',('judgement','covers'):'judgement_covers',('placed','about'):'phrase_about'}
PARTS=('texts','trait_ideas','voices','sides','voice_people','profiles','judgements','placed')   # a file has one of them at least
AGAINST_FROM='2026-12-30'   # from this day a file says of each idea of a statement that somebody denies whether they deny the idea too, or say it by denying the statement
DAY=re.compile(r'\d{4}-\d\d-\d\d')
@functools.lru_cache(maxsize=None)   # the same words of the database are compared again for every file
def letters(t): return re.sub(r'[\W_]+','',str(t or '')).lower()   # two readers part words and write commas in their own way: "ning(un)o", "xitano, no por esso"
@functools.lru_cache(maxsize=None)
def in_passages(arguments,passages):
    """Which passages of one document hold the words of which arguments. Kept, because every file of a run asks it again of the whole database"""
    return [(i,x,w) for x,w in arguments if letters(w) for i,t in passages if letters(w) in t]
def kept(passages,work_passages,arguments,portrayals):
    """What the database already keeps of each passage in another table: {passage: [(identifier, words, [(words, stance) of each trait])]}"""
    K=collections.defaultdict(list); of=collections.defaultdict(list); ours={a['source_id'] for a in arguments}; [of[s].append((i,letters(t))) for i,(s,t) in passages.items() if t and s in ours]
    by=collections.defaultdict(list); [by[a['source_id']].append((a['id'],a['words'])) for a in arguments]
    for src,L in by.items(): [K[i].append((x,w,[])) for i,x,w in in_passages(tuple(L),tuple(of[src]))]
    for a in portrayals:
        L=a.get('attributes') or []; L=json.loads(L) if isinstance(L,str) else L
        K[a['passage_id']].append((a['id'],a['words'],[(x.get('words'),x.get('stance')) for x in L]))
    return K
def traits(attributes,portrayals):
    """Every trait said of a group that another table keeps, as (record, letters of its words). attributes: rows of group_attributes"""
    K={(i,letters(a['words'])) for a in attributes for i in(a['claim_id'],a['event_id'],a['argument_id']) if i}
    for a in portrayals:
        L=a.get('attributes') or []; K|={(a['id'],letters(x.get('words'))) for x in(json.loads(L) if isinstance(L,str) else L)}
    return K
def meet(a,b,texts):
    """Do two quotations share a stretch of the same passage?"""
    at=lambda w,t:[(m.start(),m.end()) for m in re.finditer(re.escape(letters(w)),t)] if letters(w) else []
    return any(x<v and u<y for t in map(letters,texts) for x,y in at(a,t) for u,v in at(b,t))
def lost_traits(j):
    """The corrections of ideas put on traits that do not fit the file. One names the record, its words, and the idea before and after (none, if the words carry no idea)"""
    E=[]; has={(x.get('record'),letters(x.get('words') or ''),x.get('idea')) for x in j.get('trait_ideas') or []}
    for c in j.get('corrections') or []:
        if c.get('table')!='trait': continue
        i,w=c.get('id'),c.get('words')
        if not i or not w or c.get('field')!='idea': E.append(f'a correction of a trait needs "id", "words" and "field": "idea" ({i})'); continue
        if c.get('after') and (i,letters(w),c['after']) not in has: E.append(f'a correction gives {i} «{w[:60]}» the idea {c["after"]}, and the file does not')
        if c.get('before') and (i,letters(w),c['before']) in has: E.append(f'a correction takes the idea {c["before"]} from {i} «{w[:60]}», and the file still has it')
    return E
def rows_of(j,entity,passages,work_passages,claim,kept={}):
    """One file -> ({table: rows}, errors, notes). entity, claim: turn an identifier into the one of today, or None. passages: {id: (source, text)}.
    work_passages: {id: (edition, text)}. The text is None if this copy does not have it: then its words cannot be compared, and a note says so"""
    T={t:[] for t in TABLES}; E=[]; A=[]; b=j.get('batch')
    def shape(z,x,w):
        if not isinstance(x,dict): E.append(f'{w}: {z} is written {{…}}'); return False
        must,may=FIELDS[z]; n=len(E)
        E.extend(f'{w}: missing "{k}"' for k in must if k not in x or x[k] in('',[]) or x[k] is None and k not in('inside','from','to'))
        E.extend(f'{w}: unknown field "{k}"' for k in x if k not in must+may)
        for k,v in x.items():
            c=CODE.get((z,k))
            if c and v not in V.VOCAB[c]: E.append(f'{w}: {k} "{v}" is not one of {", ".join(V.VOCAB[c])}')
            if k in('group','subject_group','object_group') and v not in V.GROUPS: E.append(f'{w}: the group "{v}" is not in the list')
            if k=='sure' and z=='interpretation' and v not in(1,2,3): E.append(f'{w}: "sure" is 1, 2 or 3')
            if k in('read_on','checked_on') and not DAY.fullmatch(str(v)): E.append(f'{w}: {k} is a day, such as 2026-12-27')
        return n==len(E)
    if not shape('file',j,'the file'): return T,E,A
    if not any(j.get(k) for k in PARTS): E.append('the file: none of '+', '.join(f'"{k}"' for k in PARTS))
    E+=[f'{b}: '+m for m in lost_traits(j)]
    seen=set(); known=kept.get('traits')   # the ideas of traits that other tables already keep: (record, letters of its words)
    for n,x in enumerate(j.get('trait_ideas') or [],1):
        w=f'{b}, trait idea {n}'
        if not shape('trait',x,w): continue
        if x.get('against') not in(None,True,False): E.append(f'{w}: "against" is true or false')
        if known is None: A.append(f'{w}: this copy was not asked for the traits, so {x["record"]} was not looked for')
        elif (x['record'],letters(x['words'])) not in known: E.append(f'{w}: {x["record"]} keeps no trait with the words «{x["words"][:80]}»')
        q=(x['record'],letters(x['words']),x['idea'])
        if q in seen: E.append(f'{w}: this idea is given twice to the same words')
        seen.add(q); T['trait_ideas'].append(dict(record_id=x['record'],words=x['words'],idea=x['idea'],against=int(bool(x.get('against'))),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('voices') or [],1):   # a voice: the name to show for a speaker, in one document or one work
        w=f'{b}, voice {n}'
        if not shape('voice',x,w): continue
        if bool(x.get('source'))==bool(x.get('work')): E.append(f'{w}: "source", a document, or "work", a literary work: one of the two'); continue
        if x.get('year') is not None and not(isinstance(x['year'],int) and 0<x['year']<2100): E.append(f'{w}: "year" is a year, such as 1583')
        if bool(x.get('through_es'))!=bool(x.get('through_en')): E.append(f'{w}: "through" goes in both languages')
        home=x.get('source') or x['work']; q=(home,x['speaker'])
        if q in seen: E.append(f'{w}: this speaker of {home} is here twice')
        seen.add(q); T['voices'].append(dict(id=hid('VO',home,x['speaker']),source_id=x.get('source'),work_id=x.get('work'),speaker=x['speaker'],name_es=x['name_es'],name_en=x['name_en'],stands=x['stands'],year=x.get('year'),through_es=x.get('through_es'),through_en=x.get('through_en'),why_en=x.get('why_en'),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('sides') or [],1):   # on which side a voice stands for one of the groups it speaks of. The voice may be in another file
        w=f'{b}, side {n}'
        if not shape('side',x,w): continue
        if bool(x.get('source'))==bool(x.get('work')): E.append(f'{w}: "source", a document, or "work", a literary work: one of the two'); continue
        v=hid('VO',x.get('source') or x['work'],x['speaker'])
        if (v,x['group']) in seen: E.append(f'{w}: the side of this voice for {x["group"]} is here twice')
        seen.add((v,x['group'])); T['voice_sides'].append(dict(voice_id=v,group_code=x['group'],stands=x['stands'],why_en=x['why_en'],reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('voice_people') or [],1):   # who a voice is, among the people or the characters that have a record. The voice may be in another file
        w=f'{b}, person {n} of a voice'
        if not shape('voice_person',x,w): continue
        if bool(x.get('source'))==bool(x.get('work')): E.append(f'{w}: "source", a document, or "work", a literary work: one of the two'); continue
        who=entity(x['id'])
        if not who or str(who)[:2] not in('P-','C-','CH'): E.append(f'{w}: {x["id"]} is no person, body or character of the database'); continue
        home=x.get('source') or x['work']; q=(home,x['speaker'],who)
        if q in seen: E.append(f'{w}: {who} is joined twice to this voice')
        seen.add(q); T['voice_people'].append(dict(voice_id=hid('VO',home,x['speaker']),who_id=who,how=x['how'],why_en=x.get('why_en'),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('profiles') or [],1):   # sex, rank and living of a character or of a voice, as the text gives them: one value each, or two if they change
        w=f'{b}, profile {n}'
        if not shape('profile',x,w): continue
        ch=x.get('character'); home=x.get('source') or x.get('work')
        if bool(ch)==bool(x.get('speaker')) or bool(x.get('source'))+bool(x.get('work'))!=(0 if ch else 1): E.append(f'{w}: "character", or else "speaker" with "source" or "work"'); continue
        if ch and entity(ch)!=ch: E.append(f'{w}: {ch} is no character of the database'); continue
        if ch and x.get('sex'): E.append(f'{w}: the sex of a character is on its record. Leave it out here'); continue
        who=ch or hid('VO',home,x['speaker']); end=x.get('end'); words=x.get('words') or {}; last=(end or {}).get('words') or {}
        if who in seen: E.append(f'{w}: {ch or x["speaker"]} is here twice')
        seen.add(who)
        if end is not None and (not isinstance(end,dict) or set(end)-{'rank','living','words'} or end.get('rank') not in V.VOCAB['profile_rank'] or end.get('living') not in V.VOCAB['profile_living']): E.append(f'{w}: "end" has "rank" and "living", and may have "words"'); continue
        if any(not isinstance(d,dict) or set(d)-{'sex','rank','living'} or any(not isinstance(s,str) or not s.strip() for s in d.values()) for d in(words,last)): E.append(f'{w}: "words" gives the exact words for "sex", "rank" or "living"'); continue
        if end and (end['rank'],end['living'])==(x['rank'],x['living']): E.append(f'{w}: "end" changes nothing. Leave it out')
        for o in(x,end or x):
            if (o['rank']=='no_rank')!=(o['living']=='no_living'): E.append(f'{w}: whoever is no person has "no_rank" and "no_living", both')
            if o['living']=='slave_work' and o['rank'] not in('enslaved','mixed'): E.append(f'{w}: "slave_work" is for whoever is "enslaved"')
        for a in('sex','rank','living'):
            if x.get(a) is None: continue
            two=bool(end) and a!='sex' and end[a]!=x[a]
            for phase,v,s in [('at_first',x[a],words.get(a)),('at_end',end[a],last.get(a))] if two else [('all_through',x[a],words.get(a))]:
                if s and v in('not_stated','no_'+a): E.append(f'{w}: {a} is "{v}", so no words show it')
                T['profiles'].append(dict(id=hid('PF',who,a,phase),about_id=who,aspect=a,phase=phase,value=v,words=s,why_en=x.get('why_en'),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('judgements') or [],1):   # what a reader judges of a phrase or of a character: one value each
        w=f'{b}, judgement {n}'
        if not shape('judgement',x,w): continue
        m,one,two,end=x['matter'],x['reading_1'],x.get('reading_2'),x.get('settled'); codes=V.VOCAB['judgement_'+m]; i=x['record']; bad=[c for c in(one,two,end) if c is not None and c not in codes]
        if bad: E.append(f'{w}: {", ".join(map(str,bad))} is no code of {m}: {", ".join(codes)}'); continue
        if (m=='treated')!=(i[:3]=='CH-'): E.append(f'{w}: "treated" is for a character, and "power" and "favour" for a phrase'); continue
        if (m=='treated')!=bool(x.get('covers')): E.append(f'{w}: "covers" goes with "treated", and only with it')
        if m!='power' and two is None: E.append(f'{w}: {m} needs two readings')
        if (two not in(None,one))!=(end is not None): E.append(f'{w}: "settled" is for two readings that differ, and only for them')
        if end is not None and not x.get('why_en'): E.append(f'{w}: the two readings differ, so say in "why_en" why it was settled so')
        if bool(x.get('words'))!=(i[:3] not in('SC-','PO-','CH-')): E.append(f'{w}: "words" is for a claim, an event or an argument, which may keep several phrases. A stance, a portrayal and a character have none here')
        q=(i,letters(x.get('words')),m)
        if q in seen: E.append(f'{w}: {m} is judged twice for {i}')
        seen.add(q); T['judgements'].append(dict(id=hid('JD',*q),record_id=i,words=x.get('words'),matter=m,value=end or one,reading_1=one,reading_2=two,covers=x.get('covers'),why_en=x.get('why_en'),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('placed') or [],1):   # a phrase of the network of words: under which group it is shown, and whether it speaks of the group or of a person
        w=f'{b}, phrase {n}'
        if not shape('placed',x,w): continue
        q=(x['record'],letters(x['words']),x['group'])
        if q in seen: E.append(f'{w}: this phrase is put twice under {x["group"]}')
        seen.add(q); T['phrase_groups'].append(dict(id=hid('PG',*q),record_id=x['record'],words=x['words'],group_code=x['group'],about=x['about'],why_en=x.get('why_en'),reader=x.get('reader') or j['created_by'],read_on=x.get('read_on') or j['created_on'],batch=b))
    seen=set()
    for n,x in enumerate(j.get('texts') or [],1):
        w=f'{b}, {x.get("key",n) if isinstance(x,dict) else n}'
        if not shape('text',x,w): continue
        if x['key'] in seen: E.append(f'{w}: this key is used twice')
        seen.add(x['key']); text(j,n,x,w,shape,T,E,A,entity,passages,work_passages,claim,kept)
    return T,E,A
def text(j,n,x,w,shape,T,E,A,entity,passages,work_passages,claim,kept):
    b=j['batch']; tid=hid('ST',b,x['key']); parts={}
    P=x.get('passages') or []; Q=x.get('work_passages') or []
    if bool(P)==bool(Q): E.append(f'{w}: "passages" of a document or "work_passages" of a literary work: one of the two'); return
    known=passages if P else work_passages; gone=[i for i in P or Q if i not in known]
    if gone: E.extend(f'{w}: the passage {i} does not exist' for i in gone); return
    home={known[i][0] for i in P or Q}
    if len(home)!=1: E.append(f'{w}: its passages are of several documents. One text, one document'); return
    home=home.pop(); given=[known[i][1] for i in P or Q]; blind=[i for i in P or Q if known[i][1] is None]
    if blind: A.append(f'{w}: the text of {", ".join(blind)} is not in this copy, so its words were not compared')
    def there(s,v):
        if s and not blind and not any(s in t for t in given): E.append(f'{v}: these words are in no passage of the text: «{s}»')
    for z,q in(('sayings','saying'),('statements','statement'),('stances','stance'),('interpretations','interpretation')):
        parts[z]={}
        for o in x.get(z) or []:
            v=f'{w}, {o.get("key") if isinstance(o,dict) else o}'
            if not shape('link' if z=='statements' and isinstance(o,dict) and o.get('kind')=='link' else q,o,v): continue
            if any(o['key'] in d for d in parts.values()): E.append(f'{v}: this key is used twice in the text'); continue
            parts[z][o['key']]=o
    Y,S,C,R=(parts[z] for z in('sayings','statements','stances','interpretations')); who_reads=x.get('reader') or j['created_by']
    if x['readers'] not in(1,2,3,4,5): E.append(f'{w}: "readers" is how many read it separately')
    T['saying_texts'].append(dict(id=tid,batch=b,position=n,source_id=home if P else None,edition_id=home if Q else None,passage_ids=P,work_passage_ids=Q,readers=x['readers'],reader=who_reads,read_on=x['read_on'],note_en=x.get('note_en')))
    def real(i,v):
        k=entity(i)
        if not k: E.append(f'{v}: {i} does not exist')
        if k and str(k)[:3]=='CH-' and P: E.append(f'{v}: {i} is a character of a work, and this is a document')
        return k
    # --- sayings
    outer=[k for k,o in Y.items() if not o['inside']]
    if len(outer)!=1: E.append(f'{w}: exactly one saying stands inside no other, the voice of the paper or of the narrator. Here: {", ".join(outer) or "none"}')
    for k,o in Y.items():
        v=f'{w}, {k}'; up=o['inside']; path={k}
        while up:
            if up not in Y: E.append(f'{v}: inside "{up}", which is not here'); break
            if up in path: E.append(f'{v}: it stands inside itself'); break
            path.add(up); up=Y[up]['inside']
        q=o.get('answers')
        if q is not None and (q not in Y or q==k or q==o['inside'] or list(Y).index(q)>list(Y).index(k)): E.append(f'{v}: it answers "{q}", which is no saying written before it')
        there(o.get('words'),v); yid=hid('SY',b,x['key'],k)
        if o['inside'] and not o.get('words'): E.append(f'{v}: only the outermost voice may have no words of its own')
        T['sayings'].append(dict(id=yid,text_id=tid,position=list(Y).index(k)+1,inside_id=hid('SY',b,x['key'],o['inside']) if o['inside'] else None,words=o.get('words'),force=o['force'],obtained=o.get('obtained'),grammatical_voice=o.get('voice'),answers_id=hid('SY',b,x['key'],q) if q in Y else None))
        m=collections.Counter()
        for r in o['roles']:
            if not shape('role',r,v): continue
            m[r['role']]+=1; T['saying_roles'].append(dict(saying_id=yid,role=r['role'],position=m[r['role']],who=r['who'],who_id=real(r['id'],v) if r.get('id') else None,who_group=r.get('group')))
        if not m['speaker'] and not m['writer'] and not m['composer']: E.append(f'{v}: nobody speaks. If the text does not say who, write "not named"')
    if sum(1 for o in Y.values() if o.get('voice'))>1 or any(o.get('voice') and o['inside'] and not(len(outer)==1 and not Y[outer[0]].get('voice')) for o in Y.values()): E.append(f'{w}: "voice" goes once, on the outermost saying, or on the one quoted if the outermost shows none')
    # --- statements. The identifier of one that speaks of another holds the identifier of that other
    made={}
    def make(k,path=()):
        if k in made: return made[k]
        v=f'{w}, {k}'
        if k not in S: E.append(f'{v}: this statement is not here'); return None
        if k in path: E.append(f'{v}: it speaks of itself'); return None
        o=S[k]; path=path+(k,)
        if o['kind']=='link':
            ends={}
            for e in('from','to'):
                ends[e]=None if o[e] in(None,'?') else make(o[e],path)
                if o.get(e+'_denied') not in(None,True,False): E.append(f'{v}: {e}_denied is true or false')
            if o['from']==o['to']: E.append(f'{v}: a link needs two ends')
            f=dict(relation=o['relation'],from_id=ends['from'] and ends['from']['id'],from_denied=int(bool(o.get('from_denied'))),to_id=ends['to'] and ends['to']['id'],to_denied=int(bool(o.get('to_denied'))),kind='link'); wide=all(y and not y['scope'] for y in ends.values())
        else:
            f=dict(relation=o['relation'],kind=o['kind'],holds=o['holds'],norm=o.get('norm') or 'none',amount=str(o.get('amount') or 'none'),pieces=o.get('pieces') or {}); wide=True
            if f['amount'] not in V.VOCAB['statement_amount'] and not re.fullmatch(r'\d+(\.\.\d+)?',f['amount']): E.append(f'{v}: amount "{f["amount"]}" is a number or one of {", ".join(V.VOCAB["statement_amount"])}')
            if not isinstance(f['pieces'],dict): E.append(f'{v}: "pieces" is written {{"when":"…"}}'); f['pieces']={}
            for e in('subject','object'):
                other=o.get(e+'_statement'); f[e]=o.get(e); f[e+'_group']=o.get(e+'_group'); f[e+'_ids']=sorted(filter(None,(real(i,v) for i in o.get(e+'_ids') or [])))
                if other:
                    if f[e] or f[e+'_ids'] or f[e+'_group']: E.append(f'{v}: the {e} is another statement or a thing, not both')
                    y=make(other,path); f[e+'_statement_id']=y and y['id']; wide=wide and bool(y) and not y['scope']
                elif not f[e] and e=='subject': E.append(f'{v}: of whom or what? "subject"')
            L=[i for i in o.get('ideas') or [] if shape('idea',i,v)]; f['ideas']=sorted({i['idea'] for i in L})
            for i in L:
                there(i['word'],v)
                if i.get('against') not in(None,True,False): E.append(f'{v}: "against" is true or false')
                elif 'against' not in i and any(c.get('statement')==k and c.get('stance')=='denies' for c in x.get('stances') or [] if isinstance(c,dict)): (E if j['created_on']>=AGAINST_FROM else A).append(f'{v}: somebody denies this statement. Do they deny the idea "{i["idea"]}" too ("against": false), or say it by denying ("against": true)?')
            # what may be shared by several documents: somebody identified, and something that can be compared
            wide=wide and bool(f['subject_ids'] or f['subject_group'] or f.get('subject_statement_id')) and not f['pieces'] and bool(f['ideas'] or f['object_ids'] or f['object_group'] or f.get('object_statement_id') or not f['object'])
        f['scope']=None if wide else home
        name=dict(f)
        for e in('subject','object'):   # a name is spelled in many ways: what counts is who it is. A group or an idea keeps its words: "gitanos" is not "the gitanos who went alone"
            if f.get(e+'_ids'): name.pop(e)
        f['id']=hid('SM',json.dumps({a:z for a,z in name.items() if z not in(None,'',[],{})},sort_keys=True,ensure_ascii=False)); made[k]=f; return f
    for k in S: make(k)
    same=collections.defaultdict(list)
    for k,f in made.items(): same[f['id']].append(k)
    E.extend(f'{w}: {" and ".join(L)} say the same. Keep one, with a stance for each voice' for L in same.values() if len(L)>1)
    T['statements'].extend(made.values())
    for k,o in S.items():
        for i in (o.get('ideas') or []) if k in made else []: T['idea_words'].append(dict(text_id=tid,statement_id=made[k]['id'],idea=i.get('idea'),word=i.get('word'),against=int(bool(i.get('against')))))
    # --- stances
    once=set(); old={r[0]:r for i in P or Q for r in kept.get(i,[])}; tied=collections.defaultdict(list); read=lambda a,b:bool(blind) or meet(a,b,given)
    for m,(k,o) in enumerate(C.items(),1):
        v=f'{w}, {k}'; there(o['words'],v)
        if o['saying'] not in Y: E.append(f'{v}: the saying "{o["saying"]}" is not here')
        if o['statement'] not in S: E.append(f'{v}: the statement "{o["statement"]}" is not here')
        q=(o['saying'],o['statement'],o['stance'],o['words'])
        if q in once: E.append(f'{v}: the same saying takes the same stance twice in the same words')
        once.add(q); h=o.get('claim')
        if h and not claim(h): E.append(f'{v}: the claim {h} does not exist')
        T['stances'].append(dict(id=hid('SC',b,x['key'],k),text_id=tid,position=m,saying_id=hid('SY',b,x['key'],o['saying']),statement_id=(made.get(o['statement']) or {}).get('id'),stance=o['stance'],words=o['words'],claim_id=claim(h) if h else None))
        for how,L in(('same',o.get('same_as') or []),('tells',o.get('tells') or [])):
            for i in L if isinstance(L,list) else [L]:
                if how=='tells':
                    r=entity(i) if str(i)[:2]=='E-' else None
                    if not r: E.append(f'{v}: "tells" names an event, and {i} is none'); continue
                else:
                    r=i
                    if i not in old: E.append(f'{v}: "same_as" names an argument (AG-…) or a portrayal (PO-…) with words in this passage, and {i} is none. A claim goes in "claim"'); continue
                    if not read(o['words'],old[i][1]): E.append(f'{v}: {i} rests on other words: «{old[i][1][:80]}»')
                    tied[i].append(o)
                T['stance_records'].append(dict(stance_id=hid('SC',b,x['key'],k),record_id=r,how=how,text_id=tid))
    # --- what the database already keeps of the same words: tied, or left apart with a reason. A note and never an error, because it may have come later
    apart={}
    for o in x.get('left_apart') or []:
        if not shape('apart',o,f'{w}, left_apart'): continue
        apart[o['id']]=o
        if o['id'] not in old: E.append(f'{w}: "left_apart" names {o["id"]}, which has no words in this passage')
        if o['id'] in tied: E.append(f'{w}: {o["id"]} is tied and left apart')
    for i,(_,q,traits) in old.items():
        if i in tied:
            for a,s in traits:
                L=[c for c in tied[i] if a and read(c['words'],a)]
                if a and not L: A.append(f'{w}: {i} also says «{a[:80]}», and no stance tied to it has those words')
                elif s=='denied' and L and not any(c['stance'] in('denies','forbids') for c in L): A.append(f'{w}: {i} has «{a[:80]}» as denied, and no stance tied to it denies')
        elif i not in apart: A.append(f'{w}: the database already keeps {i} from this passage, «{q[:80]}». Tie it with "same_as", or name it in "left_apart" with the reason')
    used={o['statement'] for o in C.values()}|{o.get(e) for o in S.values() for e in('from','to','subject_statement','object_statement')}
    E.extend(f'{w}, {k}: nobody takes a stance on this statement, and no other speaks of it' for k in S if k not in used)
    E.extend(f'{w}, {k}: nobody takes a stance on this link. A link that nobody says is an interpretation' for k,o in S.items() if o['kind']=='link' and k not in {c['statement'] for c in C.values()} and k not in used)
    for k,o in S.items():   # "if A, then B": whoever says it does not say that A is so
        for y in {c['saying'] for c in C.values() if c['statement']==k and c['stance']=='affirms'} if o['kind']=='link' and o['relation']=='condition_for' and o['from'] in S else ():
            if not any(c['statement']==o['from'] and c['saying']==y and c['stance']=='conditional' for c in C.values()): E.append(f'{w}, {k}: in "if A, then B", the stance of {y} on A ({o["from"]}) is "conditional"')
    # --- markers
    for m,o in enumerate(x.get('markers') or [],1):
        v=f'{w}, marker {m}'
        if not shape('marker',o,v): continue
        there(o['words'],v)
        for r in o['reach']:
            if not shape('reach',r,v): continue
            if r['stance'] not in C: E.append(f'{v}: the stance "{r["stance"]}" is not here'); continue
            T['stance_markers'].append(dict(id=hid('SK',b,x['key'],m),text_id=tid,words=o['words'],effect=o['effect'],stance_id=hid('SC',b,x['key'],r['stance']),reach=r['sure']))
    # --- interpretations and unknowns
    def about(k,v):
        if k=='text': return tid
        if k in Y: return hid('SY',b,x['key'],k)
        if k in C: return hid('SC',b,x['key'],k)
        if k in made: return made[k]['id']
        E.append(f'{v}: about "{k}", which is not here')
    for m,(k,o) in enumerate(R.items(),1):
        v=f'{w}, {k}'; there(o.get('words'),v); state=o.get('state') or 'proposal'
        if bool(o.get('response'))!=bool(o.get('rule_en')): E.append(f'{v}: an answer to a rule needs "response" and "rule_en", which says what rule')
        if o.get('response') and not o.get('words'): E.append(f'{v}: which words show the answer? "words"')
        how=o.get('how') or []
        if not isinstance(how,list) or len(set(how))!=len(how) or any(h not in V.VOCAB['rule_accepts'] for h in how): E.append(f'{v}: "how" is a list of {", ".join(V.VOCAB["rule_accepts"])}'); how=[]
        if how and o.get('response')!='accepts': E.append(f'{v}: "how" is only for "accepts"')
        if o.get('response')=='accepts' and not how: A.append(f'{v}: in what way do they accept the rule? "how": {", ".join(V.VOCAB["rule_accepts"])}')
        if state!='proposal' and not(o.get('checked_by') and o.get('checked_on')): E.append(f'{v}: only a person can accept or reject it. Say who and when')
        T['interpretations'].append(dict(id=hid('SI',b,x['key'],k),text_id=tid,position=m,about_id=about(o['about'],v),state=state,accepts_how=how or None,reader=o.get('reader') or who_reads,read_on=o.get('read_on') or x['read_on'],**{f:o.get(f) for f in('says_en','why_en','sure','rule_en','response','words','checked_by','checked_on')}))
    for m,o in enumerate(x.get('unknowns') or [],1):
        v=f'{w}, unknown {m}'
        if shape('unknown',o,v): T['unknowns'].append(dict(id=hid('SU',b,x['key'],o['about'],o['what_en']),text_id=tid,position=m,about_id=about(o['about'],v),**{f:o.get(f) for f in('what_en','mark','note_en')}))
    # --- how each question was met. One row for each question and each answer to it: a silence has a question and no answer
    once=set()
    for m,o in enumerate(x.get('replies') or [],1):
        v=f'{w}, reply {m}'
        if not shape('reply',o,v): continue
        there(o.get('words'),v); q,a=o.get('question'),o.get('answer')
        if q:
            if q not in Y or not Y[q]['inside']: E.append(f'{v}: the question "{q}" is no saying of this text'); continue
            if o.get('asker') or o.get('asked') or o.get('asked_id'): E.append(f'{v}: who asks whom is already in the roles of the question "{q}"')
        else:   # the paper tells how it was met and never writes the question
            if not o.get('asked_en') or not o.get('asked'): E.append(f'{v}: the text does not write the question. Then say what was asked, as far as the words show ("asked_en"), and of whom ("asked")'); continue
            if o['told_by']!='text': E.append(f'{v}: if the question is not written, only the text can say how it was met')
        if a and (a not in Y or Y[a].get('answers')!=q): E.append(f'{v}: "{a}" does not say that it answers "{q}"' if q else f'{v}: "{a}" already says what it answers'); continue
        if not a and o['met']=='answered': E.append(f'{v}: which saying answers it? "answer"')
        if a and o['met'] in('silent','not_told'): E.append(f'{v}: "{o["met"]}" has no answer, and here is "{a}"')
        if o['told_by']=='text' and not o.get('words'): E.append(f'{v}: which words of the text say how it was met? "words"')
        if o['told_by']=='text' and o['met']=='not_told': E.append(f'{v}: "not_told" is always seen by the reader')
        k=q or (o['asked_en'],o['asked'])
        if (k,a) in once: E.append(f'{v}: this question and this answer are here twice')
        once.add((k,a)); T['question_replies'].append(dict(id=hid('SQ',b,x['key'],*([q] if q else k),a or ''),text_id=tid,position=m,question_id=hid('SY',b,x['key'],q) if q else None,asked_en=o.get('asked_en'),asker=o.get('asker'),asked=o.get('asked'),asked_who_id=real(o['asked_id'],v) if o.get('asked_id') else None,answer_id=hid('SY',b,x['key'],a) if a else None,met=o['met'],told_by=o['told_by'],words=o.get('words'),reader=o.get('reader') or who_reads,read_on=o.get('read_on') or x['read_on'],note_en=o.get('note_en')))
    for q in {q for q,_ in once}:
        if (q,None) in once and len([1 for y,_ in once if y==q])>1: E.append(f'{w}: "{q}" has an answer and has none')
def told(T,work_of):
    """Who speaks in each saying of the texts broken down, as v_stances names them: {saying: (document or work, name)}. work_of: {edition: work}. The work goes first: the book that carries it is a document too"""
    home={t['id']:work_of.get(t['edition_id']) or t['source_id'] for t in T['saying_texts']}; of={y['id']:home.get(y['text_id']) for y in T['sayings']}; who=collections.defaultdict(list)
    for r in sorted(T['saying_roles'],key=lambda r:r['position']): who[r['saying_id'],r['role']].append(r['who'])
    return {y:(of[y],'; '.join(who.get((y,'speaker')) or who.get((y,'writer')) or [])) for y in of}
def speakers(T,work_of): return set(told(T,work_of).values())
def tellers(attributes,portrayals):
    """The same for the traits that other tables keep, as v_group_attributes names them. portrayals: with "name", that of the character"""
    return {(a['source_id'],a['speaker_name'] or a['speaker']) for a in attributes}|{(a['work_id'],a.get('name') or a.get('speaker_es') or a['voice_in_work']) for a in portrayals}
def misplaced(T,stances,traits):
    """Phrases put under a group that no table keeps with those words. stances: {(identifier, words)}, traits: what traits() gives"""
    return [f'phrase of {r["record_id"]}: it keeps none with exactly the words «{r["words"][:80]}»' for r in T['phrase_groups'] if (r['record_id'],r['words']) not in stances and (r['record_id'],letters(r['words'])) not in traits]
def nobody(L,voices,work_of_character):
    """What is wrong between the voices and who they are. L: rows of voice_people. voices: {identifier: its work, or None for a document}. work_of_character: {CH-…: work}"""
    E=[]; seen=set(); how=collections.defaultdict(list)
    for r in L:
        v,w=r['voice_id'],r['who_id']; at=f'{r["batch"]}, {w}'
        if v not in voices: E.append(f'{at}: this voice is not in "voices" with exactly that name'); continue
        if (v,w) in seen: E.append(f'{at}: it is joined to the same voice in two files')
        seen.add((v,w)); how[v].append(r['how'])
        if w[:2]=='CH' and work_of_character.get(w)!=voices[v]: E.append(f'{at}: this character is not of the work where the voice speaks')
    return E+[f'the voice {v} is one person ("is"), or several ("one_of"): not both, and "is" only once' for v,h in how.items() if h.count('is')>1 or ('is' in h and 'one_of' in h)]
def lost_sides(L,voices):
    """What is wrong between the sides and the voices. L: rows of voice_sides. voices: their identifiers"""
    E=[]; once=set()
    for r in L:
        q=(r['voice_id'],r['group_code']); at=f'{r["batch"]}, the side of {q[0]} for {q[1]}'
        if q[0] not in voices: E.append(f'{at}: this voice is not in "voices" with exactly that name')
        if q in once: E.append(f'{at}: it is in two files')
        once.add(q)
    return E
def many_sided(T,work_of,judged=()):
    """Voices of these texts that speak of more than one group, with nobody saying where they stand for each: [(document or work, speaker, groups)]. judged: {(voice, group)} that the database keeps"""
    S={s['id']:s.get('subject_group') for s in T['statements']}; idea={i['statement_id'] for i in T['idea_words']}; said=told(T,work_of); G=collections.defaultdict(set)
    for c in T['stances']:
        g=S.get(c['statement_id'])
        if g and c['statement_id'] in idea and c['saying_id'] in said: G[said[c['saying_id']]].add(g)
    done={(r['voice_id'],r['group_code']) for r in T['voice_sides']}|set(judged)
    return [(h,s,sorted(L)) for (h,s),L in sorted(G.items(),key=str) if h and s and len(L)>1 and any((hid('VO',h,s),g) not in done for g in L)]
def passages_of(passages,work_passages,work_of):
    """{document or work: the text of each of its passages}. passages, work_passages: {id: (document or edition, text)}"""
    L=collections.defaultdict(list)
    for s,t in passages.values(): L[s].append(t)
    for e,t in work_passages.values(): L[work_of.get(e)].append(t)
    return L
def unfounded(profiles,judgements,know):
    """What is wrong between these rows and the rest of the database. know: voices {VO-…: (document or work, its name)}, joined {VO-…: who it is}, characters {CH-…: work},
    read {work: how much of it was read}, sexes {P-…: sex}, said {document or work: its passages; None for one that this copy does not have}, stances, portrayals: identifiers, traits: what traits() gives"""
    E=[]; once=set()
    for r in profiles:
        i=r['about_id']; at=f'{r["batch"]}, {i}'
        if r['id'] in once: E.append(f'{at}: its {r["aspect"]} is in two files')
        once.add(r['id'])
        if i[:3]=='VO-' and i not in know['voices']: E.append(f'{at}: this voice is not in "voices" with exactly that name'); continue
        who=know['joined'].get(i) or ''
        if who[:3]=='CH-': E.append(f'{at}: this voice is the character {who}. Give the profile to the character, and all its voices share it'); continue
        if r['aspect']=='sex' and {r['value'],know['sexes'].get(who)}=={'male','female'}: E.append(f'{at}: the sex is "{r["value"]}", and that of {who} is "{know["sexes"][who]}"')
        home=know['characters'].get(i) or know['voices'].get(i); L=know['said'].get(home) or []
        if r['words'] and None not in L and not any(r['words'] in t for t in L): E.append(f'{at}: these words are in no passage of {home}: «{r["words"][:80]}»')
    for r in judgements:
        i=r['record_id']; at=f'{r["batch"]}, {r["matter"]} of {i}'
        if r['id'] in once: E.append(f'{at}: it is in two files')
        once.add(r['id'])
        if i not in know[{'SC-':'stances','PO-':'portrayals','CH-':'characters'}[i[:3]]] if not r['words'] else (i,letters(r['words'])) not in know['traits']: E.append(f'{at}: the database keeps no such phrase or character')
        elif r['covers']=='whole' and know['read'].get(know['characters'][i])!='whole': E.append(f'{at}: this work was not read whole, so "covers" is "part"')
    return E
def join(L):
    """Rows of several files -> one set. A statement that several texts share is one row, with the first of its labels in the alphabet"""
    T={t:[r for f in L for r in f[t]] for t in TABLES}; one={}
    for r in T['statements']:
        k=json.dumps(r,sort_keys=True,ensure_ascii=False)
        if r['id'] not in one or k<one[r['id']][0]: one[r['id']]=(k,r)
    T['statements']=[r for _,r in one.values()]; return T
def rows(base,entity,passages,work_passages,claim,kept={}):
    """-> (the tables, corrections, errors)"""
    L=[]; E=[]; C=[]; t=lambda v:v if v is None or isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    for p in sorted(glob.glob(os.path.join(base,'sayings','*.json'))):
        j=json.load(open(p,encoding='utf-8')); T,e,_=rows_of(j,entity,passages,work_passages,claim,kept); L.append(T); E+=['sayings, '+m for m in e]
        C+=[dict(about=c['id'] if c['table'] in('voice','profile','judgement','trait') else hid({'saying':'SY','stance':'SC','interpretation':'SI','text':'ST'}[c['table']],j['batch'],*([c['text'],c['record']] if c['table']!='text' else [c['text']])),what=c['field'],before=t(c.get('before')),after=t(c.get('after')),cause=c.get('cause') or 'misreading',reason=c['reason_es'],corrected_on=c['on'],batch=j['batch']) for c in j.get('corrections') or []]
    T=join(L) if L else {t:[] for t in TABLES}; known=kept.get('tellers'); once=set()
    if known is not None: known=known|speakers(T,kept.get('work_of') or {})
    of={r['id'] for t in('voices','profiles','judgements') for r in T[t]}; E+=[f'sayings, {c["batch"]}: a correction is about {c["about"]}, and no voice, profile or judgement has that identifier' for c in C if c['about'][:3] in('VO-','PF-','JD-') and c['about'] not in of]
    for r in T['voices']:
        if r['id'] in once: E.append(f'sayings, {r["batch"]}: the voice "{r["speaker"]}" of {r["source_id"] or r["work_id"]} is in two files. Change it where it is, with a correction')
        once.add(r['id'])
        if known is not None and (r['source_id'] or r['work_id'],r['speaker']) not in known: E.append(f'sayings, {r["batch"]}: nobody called "{r["speaker"]}" speaks in {r["source_id"] or r["work_id"]}')
    E+=['sayings, '+m for m in lost_sides(T['voice_sides'],{r['id'] for r in T['voices']})]
    if 'characters' in kept:
        E+=['sayings, '+m for m in nobody(T['voice_people'],{r['id']:r['work_id'] for r in T['voices']},kept['characters'])]
        E+=['sayings, '+m for m in unfounded(T['profiles'],T['judgements'],dict(kept,voices={r['id']:r['source_id'] or r['work_id'] for r in T['voices']},joined={r['voice_id']:r['who_id'] for r in T['voice_people'] if r['how']=='is'},said=passages_of(passages,work_passages,kept['work_of']),stances={a['id'] for a in T['stances']}))]
    once=set()
    for r in T['phrase_groups']:
        if r['id'] in once: E.append(f'sayings, {r["batch"]}: a phrase of {r["record_id"]} is put under {r["group_code"]} in two files')
        once.add(r['id'])
    if 'traits' in kept: E+=['sayings, '+m for m in misplaced(T,{(a['id'],a['words']) for a in T['stances']},kept['traits'])]
    return T,C,E
