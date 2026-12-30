#!/usr/bin/env python3
"""Rebuilds the WHOLE database from data/. Nothing in generated/ is ever edited.
  python3 build.py                 build
  python3 build.py --incorporate   check the batches of incoming/, build with them, and only if that works move them to data/batches/
  python3 build.py --check         do everything and write nothing
Tables, columns, types and links come from schema_def.py; the logic of each value is here. The order of the files never changes the result."""
import functools,sys,os,glob,sqlite3,shutil,collections,csv,tempfile,datetime,copy,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import vocabulary as V, schema_def as D, stamp as ST_, passages as PS, arguments as ARG_, works as WO_, sayings as SY_, reading_pass as RP_, samples as SM_, support as SU, trades as TR, place_names as PN, page_numbers as PG
from validate import validate,check_life
DD=collections.defaultdict; MIN,MAX='0000-01-01','9999-12-31'
class Stop(Exception): pass
CLAIM_COLS=[c['name'] for c in D.TABLES['claims']['columns']]
# ---------------------------------------------------------------- decisions
NEEDS=dict(same_person=('ids',),same_life=('main','members','probability','reason'),not_same=('ids',),same_event=('ids',),not_same_event=('ids',),same_collective=('ids',),not_same_collective=('ids',),refute=('targets','reason'),change_status=('targets','status','reason'),tie=('subject','predicate','object','probability'),text=('person',),reassign=('targets','from','to','reason'),withdraw=('reason',),cancel=('cancels','reason'))
MAY={'id','type','decided_on','author','probability','reason','model','arguments','value','by','records','batch','targets','summary_es','life_story_es','summary_en','life_story_en','translation_status','not_to_confuse_with','level','sex','name','tie_kind','rests_on','harms','clashes'}
KIND_OF=dict(same_person='P',not_same='P',same_event='E',not_same_event='E',same_collective='C',not_same_collective='C')
def in_brackets(d):
    """How somebody without a name is shown: their description between square brackets, once, also if the reader wrote them already"""
    return d if re.fullmatch(r'\[[^\[\]]*\]',d) else '['+d+']'
def check_decision(x):
    E=[]; t=x.get('type')
    if t not in V.VOCAB['decision_type']: return [f'type "{t}" does not exist ({", ".join(V.VOCAB["decision_type"])})']
    E+=[f'missing "{k}"' for k in NEEDS[t]+('id','decided_on','author') if x.get(k) in(None,'',[])]
    E+=[f'unknown key "{k}"' for k in x if k not in MAY and k not in NEEDS[t]]
    for k in('ids','targets','records'):
        if x.get(k) is not None and not(isinstance(x[k],list) and all(isinstance(i,str) and (ANY_ID.fullmatch(i) or t=='withdraw' and k=='targets' and re.fullmatch(r'[A-Z]{2}-[0-9a-f]{12}',i)) for i in x[k])): E.append(k+' must be a list of identifiers')
    if t in KIND_OF and not E:
        if any(i[0]!=KIND_OF[t] for i in x['ids']): E.append(f'{t} takes identifiers {KIND_OF[t]}-…')
        if len(set(x['ids']))<2: E.append('two different identifiers at least')
        if t.startswith('same') and not(isinstance(x.get('probability'),(int,float)) and x['probability']>=95): E.append('joining needs probability 95 or more. Below that, use a claim possibly_same')
    if t=='same_life' and not E: E+=check_life(x)
    if t=='change_status' and x.get('status') not in V.VOCAB['status']: E.append('status is not in the list')
    if t=='change_status' and x.get('status')=='superseded' and not x.get('by'): E.append('superseded needs "by": the claims that took its place')
    T_=x.get('targets') if isinstance(x.get('targets'),list) else []; B_=x.get('by') if isinstance(x.get('by'),list) else []
    if t in('refute','change_status') and any(str(i)[0] not in 'HEC' for i in T_): E.append(f'{t} takes claims, events or collectives: a person or a source is not refuted. Withdraw it if it was entered by mistake, or refute what is said of it')
    if t=='reassign' and any(str(i)[0]!='H' for i in T_): E.append('reassign takes claims')
    if t=='reassign' and str(x.get('from'))[:1]!=str(x.get('to'))[:1]: E.append(f'reassign from {x.get("from")} to {x.get("to")}: a claim about one kind of thing cannot pass to another kind')
    if t=='reassign' and x.get('from')==x.get('to'): E.append('reassign to the same')
    if set(B_)&set(T_): E.append('superseded by itself')
    if t=='withdraw' and not(x.get('batch') or x.get('targets')): E.append('withdraw needs batch or targets')
    if t=='tie' and not E:
        q,o,s=x['predicate'],str(x['object']),str(x['subject']); p=x['probability']
        if isinstance(p,bool) or not isinstance(p,(int,float)) or not 0<=p<=100: E.append('probability must be a number from 0 to 100')
        if s==o: E.append('tie with oneself')
        if q=='takes_part_in':
            if o[0]!='E' or s[0]=='E': E.append('takes_part_in joins a person or collective with an event')
            if x.get('value') not in V.VOCAB['role']: E.append(f'value must be a role ({", ".join(V.VOCAB["role"])})')
        elif q in V.TIES:
            if 'E' in(s[0],o[0]): E.append(f'{q} does not join events')
            elif 'C' in(s[0],o[0]) and q not in V.COLLECTIVE_MAY and not(q=='possibly_same' and s[0]==o[0]): E.append(f'{q} joins two persons')
        elif q in V.EVENT_LINKS or q=='part_of' and s[0]=='E':
            if (s[0],o[0])!=('E','E'): E.append(f'{q} joins two events')
        elif q in('member_of','stays_in') and (s[0]!='P' or o[0]!='C'): E.append(f'{q} joins a person with a collective')
        elif q not in V.VOCAB['predicate'] or q in V.ATTRIBUTES: E.append(f'"{q}" is not a tie')
        if isinstance(p,float) and 0<p<=1: E.append('probability goes from 0 to 100, not from 0 to 1')
        bad=[k for k in x.get('harms') or [] if k not in V.VOCAB['harm']]
        if bad: E.append(f'harms: {bad} not in the list')
        if q=='takes_part_in' and x.get('value')=='victim' and not x.get('harms'): E.append('a victim needs "harms": the codes of what they suffered (harm_not_stated is an answer)')
        if x.get('tie_kind') and (x['tie_kind'] in V.PARENT_KINDS)!=(q in('father_of','mother_of')): E.append('tie_kind: birth, adoptive, foster and step go with father_of and mother_of; the rest with tied_to')
    if t=='text' and not x.get('records'): E.append('text needs "records": the records of the person when the text was written (build.py --records P-… prints them)')
    return E
def load_decisions(stop):
    L=[]
    for p in files('data/decisions'):
        for i,x in enumerate(read_json(p)):
            x.setdefault('id',os.path.basename(p)[:-5]+f'#{i+1}'); L.append(x); [stop(f'decision {x["id"]} ({os.path.basename(p)}): {m}') for m in check_decision(x)]
    rep=[k for k,n in collections.Counter(x['id'] for x in L).items() if n>1]
    if rep: stop(f'decisions with the same id: {rep}')
    ids={x['id'] for x in L}; [stop(f'decision {x["id"]} cancels {x["cancels"]}, which does not exist') for x in L if x.get('cancels') and x['cancels'] not in ids]
    pair={}
    for x in L:
        if x.get('type')=='tie' and x['id'] not in {y.get('cancels') for y in L}:
            k=(x.get('subject'),x.get('predicate'),x.get('object'),x.get('value'))
            if k in pair and pair[k][1]!=x.get('probability'): stop(f'decisions {pair[k][0]} and {x["id"]} give one tie two probabilities: cancel one')
            pair[k]=(x['id'],x.get('probability'))
    by=DD(list); [by[x['cancels']].append(x['id']) for x in L if x.get('cancels')]
    def active(i,seen=()): return not any(j not in seen and active(j,seen+(i,)) for j in by.get(i,()))   # cancelling a cancellation restores the first
    return L,[x for x in L if active(x['id']) and x.get('type')!='cancel']
# ---------------------------------------------------------------- ledger: what has ever existed
LED=BASE+'data/ledger/'
def ledger():
    """id -> last fingerprint. A line is: identifier, fingerprint, date. Lines are only added."""
    o={}
    if os.path.exists(LED+'ids.txt'):
        for l in open(LED+'ids.txt'):
            q=l.split()
            if len(q)>1: o[q[0]]=q[1]   # half a line is what an interrupted build leaves: that identifier is written again
    pub=open(LED+'public.txt').read().split() if os.path.exists(LED+'public.txt') else []
    return o,pub
# ---------------------------------------------------------------- small rules
def precision(h):   # the nearest date first: a year before a decade, a day before a year
    a,b=h['date_from'],h['date_to']; d=lambda s:int(s[:4])*372+int(s[5:7])*31+int(s[8:10])
    return (not(a and b),int(b[:4])-int(a[:4]) if a and b else 0,d(b)-d(a) if a and b else 0)
def nearer(L):   # of dates that agree with the first, the most exact goes first. Dates that contradict it keep their order
    f=L[0] if L else None
    if not f or not(f['date_from'] and f['date_to']): return L
    k=min((h for h in L if h['status']==f['status'] and h['predicate']==f['predicate'] and h['date_from'] and h['date_to'] and f['date_from']<=h['date_from'] and h['date_to']<=f['date_to']),key=lambda h:(precision(h),h is not f))
    return [k]+[h for h in L if h is not k]
def midway(t,a,b):
    """the middle of a range for putting it in order. "1585~..1586-04~" lies between those two years: the margin that ~ adds is wider on one side, and would send it back to 1583"""
    if t and '~' in t and '..' in t.strip('.') and a and b:
        try: x,y=parse_date(t.replace('~',''))[:2]
        except Exception: x=y=None
        if x and y and a<=x<=y<=b: return middle(x,y)
    return middle(a,b)
def middle(a,b):
    if not(a and b): return a or b
    f=lambda s:datetime.date(int(s[:4]),int(s[5:7]),min(int(s[8:]),28))
    return (f(a)+(f(b)-f(a))/2).isoformat() if a[:7]!=b[:7] else a if a==b else a[:8]+f'{(int(a[8:])+int(b[8:]))//2:02d}'
ADULT={'LEG.ENSLAVED','LEG.FREED','REL.MUSLIM','REL.MUDEJAR','REL.JEW','REL.CONVERSO','REL.MORISCO','ORI.BERBERISCO','ORI.TURCO','ORI.NEGRO','ORI.INDIGENOUS','ORI.CANARIAN'}
def birth(hs,me,av):
    hs=[h for h in hs if h.get('stance')!='denies']   # what somebody denies is not a fact about them
    order=lambda q:nearer(sorted((h for h in hs if h['predicate']==q and (h['date_from'] or h['date_to'])),key=lambda h:(h['status']!='current',h['basis']!='written',*precision(h)[:2],h['id'])))
    N_,B=order('birth'),order('baptism')
    if N_:
        if any(x['date_to'] and y['date_from'] and x['date_to']<y['date_from'] for x in N_ for y in N_): av.append(['births_disagree',me])
        return N_[0]['date_from'],N_[0]['date_to'],'documented'
    I=[x for x in(birth_from_age(h['value'],h['date_from'],h['date_to']) for h in hs if h['predicate']=='age' and not h['exclude_from_dates']) if x]
    a=b=t=None
    if I:
        a,b,t=max(x[0] for x in I),min(x[1] for x in I),'computed'
        if a>b: a,b,t=min(x[0] for x in I),max(x[1] for x in I),'computed_ages_disagree'; av.append(['ages_disagree',me,sorted(I)])
    if B:   # a baptism dates the birth only if it is not of an adult (enslaved people, converts…)
        x=B[0]
        if t and x['date_from'] and int(x['date_from'][:4])>b+1: av.append(['adult_baptism_or_wrong_age',me])
        elif not t and any(h['predicate']=='group' and h['value'] in ADULT for h in hs): return None,x['date_to'],'before_baptism'
        else: return x['date_from'],x['date_to'],'baptism'
    return (f'{a:04d}-01-01',f'{b:04d}-12-31',t) if t else (None,None,None)
def group_state(q):   # q: claims of one name on one person
    live=[h for h in q if h['standing']]
    if not live: return 'overruled' if any(h['status']=='overruled' for h in q) else None
    pos={h['stance'] for h in live}; af=[h for h in live if h['stance']=='affirms']
    if not af: return 'denied' if pos&{'denies'} else 'doubted' if pos&{'doubts'} else 'compared' if pos=={'compares'} else 'reported_only'
    if pos&{'denies','disputes_grounds','doubts'}: return 'disputed'
    me=[h for h in af if h['speaker']=='self']
    if me and any(not h['coercion'] for h in me): return 'affirmed_by_self'
    if all(h['speaker'] in V.MODERN for h in af): return 'analytical'
    return 'self_under_coercion' if me and len(me)==len(af) else 'attributed'
def voice_of(h):   # the same rule as voice() in schema_def.py
    s=h.get('speaker'); return 'ours' if s=='researcher' else 'modern' if s in V.MODERN else 'not_recorded' if s in(None,'not_recorded') else 'period_as_reported' if h.get('method') in('catalogue','index','study','search') else 'period'
INSTITUTIONAL={'RULE','GRACE','PROSECUTION','LAWSUIT','MEASURE','JURISDICTION'}
def place_role(o):   # what a place is, when the reader did not say
    if o.get('place_role'): return o['place_role'],['place_role'] if 'place_role' in (o.get('assumed') or []) else None
    if o.get('subtype')=='requisitoria': return 'decided',['place_role']
    if o.get('places_affected') or o.get('place_affected') and norm(o['place_affected'])!=norm(o.get('place')): return 'decided',['place_role']
    return ('unknown' if o['type'] in INSTITUTIONAL else 'happened'),['place_role']
# ================================================================ the build
def compute(batches,today,known_ledger,public,av):
    """batches: {name: batch}. -> rows of every table, and what must be written if all goes well"""
    ST=[]; stop=ST.append
    def halt():
        if ST: raise Stop('\n'.join(ST[:60])+(f'\n… and {len(ST)-60} more' if len(ST)>60 else ''))
    all_dec,dec=load_decisions(stop); halt()
    live_={x['id'] for x in dec}; cut_=[x for x in all_dec if x['id'] not in live_ and x.get('type')!='cancel']
    names_=sorted(batches)
    # --- what has been withdrawn
    gone={}; wb={x['batch']:x for x in dec if x['type']=='withdraw' and x.get('batch')}
    for b in wb:
        if b not in batches: stop(f'decision {wb[b]["id"]}: batch {b} does not exist')
    for x in dec:
        if x['type']=='withdraw':
            for i in x.get('targets') or []: gone[i]=x
    # --- read the blocks
    records,evs,cols,srcs,raw,remarks={}, {}, {}, {}, DD(list), []; corr,nov,disc,leads,readings,given,links_,checks_,objs,prim,sea_,ruls,gbas,gcon,gatt,brea,plnm,plrl,inst,irel,ipow,iact,smak=[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[]; REP={}; KEYS={}; left=DD(list); rdin={}
    for l in names_:
        d=batches[l]; F=d.get('sources') or {}; ref=ST_.refs(d); src=ST_.sources(d); inf=d['reports']; REP[l]=inf; out=wb.get(l)
        for z in('sources',)+tuple(IDS.values()):
            for k,o in (d.get(z) or {}).items():
                if not o.get('id'): stop(f'{l}: {z}.{k} has no identifier. Batches enter through incoming/')
        if any(not h.get('id') for h in d.get('claims') or []): stop(f'{l}: claims without identifier. Batches enter through incoming/')
        if ST: continue
        KEYS[l]={h['key']:h['id'] for h in d.get('claims') or [] if h.get('key')}
        if not out:
            for k,o in F.items():
                q=srcs.setdefault(o['id'],dict(id=o['id'],_rows=[])); q['_rows'].append((l,o))
                if o.get('note'): remarks.append(dict(source_id=o['id'],kind='note',value=o['note'],batch=l))
                for y in o.get('read_in') or []: rdin[o['id'],src(y)]=l
                if o.get('copy_of'): remarks.append(dict(source_id=o['id'],kind='copy',other_source_id=src(o['copy_of']),batch=l))
        for z,T in(('persons',records),('events',evs),('collectives',cols)):
            for k,o in (d.get(z) or {}).items():
                i=o['id']
                if out or i in gone: gone.setdefault(i,out); left[i].append((z[:-1],o.get('name') or o.get('descriptor') or o.get('title_es') or o.get('description_es'))); continue
                if i in T: stop(f'{i} is in two batches: {T[i]["batch"]} and {l}'); continue
                T[i]=dict(o,batch=l,local_key=k)
                if o.get('source'): T[i].update(source_id=src(o['source']),method=o.get('method') or src(o['source'],'method'),page=o.get('page') or src(o['source'],'page'))
                if o.get('speaker_id'): T[i].update(speaker_ref=ref(o['speaker_id']))
        for h in d.get('claims') or []:
            i=h['id']
            if out or i in gone: gone.setdefault(i,out); left[i].append(('claim',None)); continue
            raw[i].append((l,ST_.content(h,ref,src),h))
        if out: continue
        for n,c in enumerate(d.get('not_same') or []):
            q=[ref(k) for k in c['ids']]; dec.append(dict(id=f'{l}#not_same{n+1}',type='not_same' if q[0][0]=='P' else 'not_same_collective',ids=q,reason=c['reason'],author=d['created_by'],decided_on=d['created_on']))
        for o in d.get('passages') or []: given.append(dict({k:v for k,v in o.items() if k not in('source','read_in_source','key')},key=(l,o['key']) if o.get('key') else None,source_id=src(o['source']),read_in_source_id=src(o['read_in_source']) if o.get('read_in_source') else None,reports=inf,where={}))
        links_+=[dict(o,batch=l) for o in d.get('links') or []]; checks_+=[dict(o,batch=l) for o in d.get('checks') or []]
        leads+=[dict(o,date_text=o.get('date'),batch=l) for o in d.get('leads') or []]; readings+=[dict(o,source_id=src(o['source']),batch=l) for o in d.get('readings') or []]
        remarks+=[dict(o,source_id=src(o['source']),other_source_id=src(o['other_source']) if o.get('other_source') else None,batch=l) for o in d.get('source_remarks') or []]
        prim+=[dict(o,source_id=src(o['source']),primary_source_id=src(o['primary_source']) if o.get('primary_source') else None,batch=l) for o in d.get('primary_sources') or []]
        sea_+=[dict(o,batch=l) for o in d.get('searches') or []]
        ruls+=[dict(o,source_id=src(o['source']),rule_source_id=src(o['rule_source']) if o.get('rule_source') else None,only_known_from_this_side=int(bool(o.get('only_known_from_this_side'))),batch=l) for o in d.get('rules_invoked') or []]
        for k_,L_ in(('place_names',plnm),('place_relations',plrl)):
            for n,o in enumerate(d.get(k_) or []):
                f1,f2=parse_date(o.get('date')); _,g2=parse_date(o.get('date_end')); L_.append(dict(o,id=hid('PN' if k_=='place_names' else 'PR',l,o.get('key') or n),source_id=src(o['source']),date_text=o.get('date'),date_from=f1,date_to=f2,date_end_to=g2,batch=l))
        for k_,L_,p_ in(('institutions',inst,None),('institution_relations',irel,'IR'),('institution_powers',ipow,'IP'),('institution_acts',iact,'IA'),('source_makers',smak,None)):
            for n,o in enumerate(d.get(k_) or []):
                x=dict(o,batch=l)
                if p_: f1,f2=parse_date(o.get('date')); _,g2=parse_date(o.get('date_end')); x.update(id=hid(p_,l,o.get('key') or n),date_text=o.get('date'),date_from=f1,date_to=f2,date_end_to=g2)
                if o.get('source'): x['source_id']=src(o['source'])
                L_.append(x)
        gbas+=[dict(o,source_id=src(o['source']),group_code=o.get('group'),argument_id=o.get('argument'),found_by=o.get('found_by') or 1,batch=l) for o in d.get('group_bases') or []]
        gatt+=[dict(o,source_id=src(o['source']),group_code=o.get('group'),argument_id=o.get('argument'),found_by=o.get('found_by') or 1,batch=l) for o in d.get('group_attributes') or []]
        brea+=[dict(o,source_id=src(o['source']),group_code=o.get('group'),argument_id=o.get('argument'),found_by=o.get('found_by') or 1,batch=l) for o in d.get('basis_readings') or []]
        GC=lambda n,o,l=l:hid('GC',l,o.get('key') or n); by_=dict((o['key'],GC(n,o)) for n,o in enumerate(d.get('group_consequences') or []) if o.get('key'))
        gcon+=[dict(o,id=GC(n,o),source_id=src(o['source']),group_code=o.get('group'),argument_id=o.get('argument'),even_if=int(bool(o.get('even_if'))),only_known_from_this_side=int(bool(o.get('only_known_from_this_side'))),undoes_id=by_.get(o.get('undoes')),found_by=o.get('found_by') or 1,batch=l) for n,o in enumerate(d.get('group_consequences') or [])]
        corr+=[dict(c,about=ref(c['about']) or c['about'],batch=l) for c in d.get('corrections') or []]; nov+=[dict(c,about=ref(c['about']),batch=l) for c in d.get('novelty') or []]; disc+=[dict(c,batch=l) for c in d.get('discarded') or []]
        objs+=[dict(o,id=hid('O',l,n)) for n,o in enumerate(d.get('objections') or [])]
    halt()
    for f in files('data/objections'): objs+=read_json(f)
    # --- sources
    for i,y in rdin:
        if y not in srcs or y==i: stop(f'{rdin[i,y]}: read_in of the source {i} names {y}, which is no other source of the database')
    for i,q in srcs.items():
        R=q.pop('_rows'); ks=DD(list); [ks[source_key(o)].append(l) for l,o in R]
        if len(ks)>1: stop(f'source {i} has different references: '+'; '.join(f'"{k}" in {", ".join(sorted(set(v))[:3])}' for k,v in sorted(ks.items()))+'. Correct them all with tools/correct.py')
        f=lambda k:next((o[k] for _,o in R if o.get(k)),None)
        ro_={o['role'] for _,o in R if o.get('role')}; q['_role']=min(ro_,default=None)
        if len(ro_)>1: stop(f'source {i}: readers give it different roles: {", ".join(sorted(ro_))}. Correct one with tools/correct.py')
        q.update({k:f(k) for k in('shelfmark','title','type','url','pares_id','credit','found_by')},reuse=f('reuse') or 'unknown',date=date_union([o.get('date') for _,o in R]))
        try: q['date_from'],q['date_to']=parse_date(q['date'])
        except ValueError: q['date_from']=q['date_to']=None
        if not q['url'] and q['pares_id'] and str(q['pares_id']).isdigit(): q['url']='https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/'+str(q['pares_id'])   # its record in the catalogue
        q['variants']=sorted({o['shelfmark'] for _,o in R if o.get('shelfmark')}-{q['shelfmark']})
        ps={str(o['pares_id']) for _,o in R if o.get('pares_id')}
        if len(ps)>1: av.append(['source_with_two_pares_ids',i,q['shelfmark'],sorted(ps)])
    # --- claims: the same identifier is the same claim, whatever batch repeats it
    claims={}; quotes=DD(list); seen_links=[]
    for i in sorted(raw):
        L=raw[i]; c0=ST_.sha(L[0][1])
        for l,c,_ in L[1:]:
            if ST_.sha(c)!=c0:
                df=[k for k in sorted(set(c)|set(L[0][1])) if c.get(k)!=L[0][1].get(k)]
                stop(f'claim {i} says different things in {L[0][0]} and {l} ({", ".join(df)}). Correct both with tools/correct.py')
        l,c,h=L[0]; q=h['predicate']; v=None if h.get('value') is None else str(h['value'])
        f1,f2=parse_date(h.get('date')); _,g2=parse_date(h.get('date_end')); said_=parse_date(h.get('date_said')); assumed=list(h.get('assumed') or [])
        x=dict(c,id=i,source_id=c['source'],value=v,batch=l,made_by='reader',date_text=h.get('date'),date_from=f1,date_to=f2,date_end_to=g2,said_from=said_[0],said_to=said_[1],status=h.get('status','current'),exclude_from_dates=int(bool(h.get('exclude_from_dates'))))
        for k in('superseded_by','rests_on','rival_of','same_statement','answers','answered_by'):
            for bl,_,hh in L:
                for t in hh.get(k) or []:
                    j=KEYS[bl].get(t) or ST_.refs(batches[bl])(t) or t
                    seen_links.append((j,'answers',i) if k=='answered_by' else (i,k,j))   # written on the question or on the answer, it is one link
        if not h.get('modality'): x['modality']='deduced' if h.get('basis')=='inferred' else 'recorded'; assumed.append('modality')
        if q=='group' and not h.get('stance'): x['stance']='affirms'; assumed.append('stance')
        if q in V.TIES and not h.get('basis'):   # with a probability somebody estimated it: nobody read it
            x['basis']='inferred' if h.get('probability') is not None else 'written'; assumed.append('basis')
            if x['basis']=='inferred' and x.get('modality')=='recorded' and 'modality' in assumed: x['modality']='deduced'
        if h.get('date') and '..' in h['date'] and f1 and f2 and not h.get('date_kind') and q not in('birth','death','baptism','burial','marriage'): x['date_kind']='unknown'
        if q in('birth','death','baptism','burial','marriage') and f1 and f2 and f1[:7]!=f2[:7] and not h.get('date_kind'): x['date_kind']='within'
        x['assumed']=sorted(set(assumed)) or None
        x['place_text']=v if q in V.PLACE_ATTRIBUTES else h.get('place')
        x['speaker_name']=h.get('speaker_id'); x['speaker_id']=c.get('speaker_id') if ID.fullmatch(str(c.get('speaker_id'))) else None
        if x['speaker_id']: x['speaker_name']=None
        claims[i]=x; sq=set()
        for bl,_,hh in L:
            if hh.get('quote') and hh['quote'] not in sq: sq.add(hh['quote']); quotes[i].append(dict(text=hh['quote'],language=hh.get('quote_language'),en=hh.get('quote_en'),reports=REP[bl]))
    halt()
    # --- what the builder takes from the blocks of events and collectives
    def made(ver,pred,n,o,**k):
        i=hid('H','block',ver,pred,n)
        if i in claims: return   # somebody wrote it out, to keep what it said before a correction
        f1,f2=parse_date(k.get('date_text')); _,g2=parse_date(k.get('date_end'))
        claims[i]=dict(dict(id=i,subject=ver,predicate=pred,source_id=o.get('source_id'),page=o.get('page'),method=o.get('method'),modality={'alleged':'alleged','ordered':'ordered'}.get(o.get('reality'),'recorded') if pred!='reality_is' else 'recorded',assumed=['modality'],speaker=o.get('speaker') or 'not_recorded',speaker_id=o.get('speaker_ref'),speaker_name=None if o.get('speaker_ref') else o.get('speaker_id'),status=o.get('status','current') if o.get('status') in V.OUR_ERROR else 'current',reason=o.get('note') if o.get('status') in V.OUR_ERROR else None,exclude_from_dates=0,batch=o['batch'],made_by='builder',date_from=f1,date_to=f2,date_end_to=g2,reading_confidence=o.get('reading_confidence'),interpretation_confidence=o.get('interpretation_confidence')),**k)
    for i,o in evs.items():
        a,b=parse_date(o['date']); dk=o.get('date_kind') or('unknown' if '..' in o['date'] and a and b else None)
        made(i,'occurred_on',0,o,date_text=o['date'],date_end=o.get('date_end'),date_kind=dk,date_as_written=o.get('date_as_written'),calendar=o.get('calendar'),date_basis=o.get('date_basis'))
        if o.get('place') or o.get('places'): r,s=place_role(o); made(i,'occurred_at',0,o,value=r,place_text=o.get('place') or ' o '.join(x['place'] for x in o['places']),place_words=o.get('place_words'),place_confidence=o.get('place_confidence'),places=o.get('places'),assumed=sorted(['modality']+(s or [])))
        if o.get('place_affected'): made(i,'occurred_at',1,o,value='took_effect',place_text=o['place_affected'])
        for x in o.get('places_affected') or []:   # one claim for each place that a decision reached. With a reason, it is ours and not the paper's
            made(i,'occurred_at',norm(x['place']),o,value='took_effect',place_text=x['place'],place_confidence=x.get('confidence'),**(dict(note=x['reason'],arguments=['+ '+x['reason']],speaker='researcher',speaker_id=None,speaker_name=None,modality='deduced',basis='inferred') if x.get('reason') else {}))
        made(i,'reality_is',0,o,value=o['reality'])
    for i,o in cols.items():
        if o.get('type'): made(i,'nature_is',0,o,value=o['type'])
        if o.get('sex'): made(i,'sex',0,o,value=o['sex'])
        for g in sorted(set(as_l(o.get('groups')))): made(i,'group',g,o,value=g,stance='affirms',modality='deduced',speaker='researcher',speaker_id=None,speaker_name=None,assumed=['modality','stance','speaker'],term=None)   # the list "groups" is where WE file it: what a source calls them is a claim
    # --- decisions on claims and versions
    last={}
    for x in dec:
        if x['type'] in('refute','change_status','reassign'):
            for i in x['targets']:
                say=(x['type']=='reassign',x.get('status','refuted') if x['type']!='reassign' else (x['from'],x['to']))
                if (i,say[0]) in last and last[i,say[0]][0]!=say[1] and not(say[0] and last[i,True][0][1]==x['from']): stop(f'decisions {last[i,say[0]][1]} and {x["id"]} say different things of {i}: cancel one of them')
                last[i,say[0]]=(say[1],x['id'])
    exists=lambda i:i in claims or i in records or i in evs or i in cols or i in srcs
    for x in dec:
        for k in('ids','targets','records'):
            for i in x.get(k) or []:
                if not exists(i) and i not in gone and not i.startswith('T-'): stop(f'decision {x["id"]} ({x["type"]}) points to {i}, which does not exist')
        for k in('person','subject','object','from','to'):
            if x.get(k) and x['type'] in('text','tie','reassign') and not exists(x[k]): stop(f'decision {x["id"]} ({x["type"]}): {k} {x[k]} does not exist'+(' any more: it was withdrawn' if x[k] in gone else ''))
        if x['type'] in('refute','change_status'):
            st=x.get('status','refuted') if x['type']=='change_status' else 'refuted'
            for i in x['targets']:
                for o in [claims.get(i),evs.get(i),cols.get(i)]:
                    if o: o['status']=st; o['reason']=x['reason']
                if i[0] in 'EC' and st in V.OUR_ERROR:
                    for h in claims.values():
                        if h['made_by']=='builder' and h['subject']==i: h['status']=st; h['reason']=x['reason']
                seen_links+=[(i,'superseded_by',j) for j in x.get('by') or []]
        if x['type']=='tie':
            i=hid('H','dec',x['id']); claims[i]=dict(id=i,subject=x['subject'],predicate=x['predicate'],object=x['object'],value=x.get('value'),harms=[dict(code=k) for k in x.get('harms') or []],tie_kind=x.get('tie_kind'),basis='inferred',probability=x['probability'],arguments=x.get('arguments'),status='current',modality='deduced',speaker='researcher',exclude_from_dates=0,note=x.get('reason'),batch='decision:'+x['id'],made_by='decision',date_text=None,date_from=None,date_to=None,date_end_to=None)
            seen_links+=[(i,'rests_on',j) for j in list(x.get('rests_on') or [])+[j for j in re.findall(r'H-[0-9a-f]{12}',json.dumps(x.get('arguments') or []))]]
        if x['type']=='reassign':
            for i in x['targets']:
                h=claims.get(i)
                PK_=('subject','object','speaker_id','said_in','on_behalf_of','heard_from','decided_by'); cp=[m for m in h.get('money') or [] if x['from'] in(m.get('counterpart'),m.get('collected_by'))] if h else []
                if not h or not cp and x['from'] not in [h.get(k) for k in PK_]: stop(f'decision {x["id"]}: claim {i} does not name {x["from"]}'); continue
                for k in PK_:
                    if h.get(k)==x['from']: h[k]=x['to']
                if cp: h['money']=[dict(m,**{k:x['to'] for k in('counterpart','collected_by') if m.get(k)==x['from']}) for m in h['money']]
    # where a punishment sends somebody, or from where it banishes them: an order, never a presence. Made after the decisions, so that it follows its sentence
    for h in [h for h in claims.values() if h.get('penalties')]:
        for n,x in enumerate(h['penalties']):
            for t in x.get('places') or []:
                i=hid('H','penalty',h['id'],n,t); claims[i]=dict(id=i,subject=h['subject'],predicate='was_in',value=t,place_text=t,presence=x['place_sense'],modality='ordered',assumed=None,said_in=h['object'] if h['predicate']=='takes_part_in' else None,exclude_from_dates=0,batch=h['batch'],made_by='builder',**{k:h.get(k) for k in('source_id','page','method','speaker','speaker_id','speaker_name','decided_by','status','reason','date_text','date_from','date_to','date_end','date_end_to','date_kind')}); seen_links.append((i,'rests_on',h['id']))
    for h in list(claims.values()):
        for k in CLAIM_COLS: h.setdefault(k,None)
        for k in('subject','object','speaker_id','said_in','on_behalf_of','heard_from','decided_by'):
            r=h.get(k)
            if r and ID.fullmatch(str(r)) and not exists(r): stop(f'claim {h["id"]} ({h["batch"]}): {k} {r} '+('has been withdrawn by '+gone[r]['id']+': withdraw or reassign this claim too' if r in gone else 'does not exist'))
        h['subject_record'],h['object_record']=h['subject'],h.get('object')
    halt()
    # --- joining, always reversible
    order={i:n for n,i in enumerate(public)}; auto=[]; blocked=set()
    def join(T,t,tno):
        pa={i:i for i in T}; ms={i:{i} for i in T}; no=set()
        def r(i):
            while pa[i]!=i: pa[i]=pa[pa[i]]; i=pa[i]
            return i
        for x in dec:
            if x['type']==tno: q=[i for i in x['ids'] if i in T]; no|={frozenset((a,b)) for a in q for b in q if a!=b}
        def unite(a,b,why):
            A,B=r(a),r(b)
            if A==B: return False
            if any(frozenset((u,v)) in no for u in ms[A] for v in ms[B]):
                if why: av.append(['join_blocked',why,a,b]); blocked.add(why)
                return False
            pa[B]=A; ms[A]|=ms.pop(B); return True
        for x in sorted((x for x in dec if x['type']==t),key=lambda x:x['id']):
            q=[i for i in x['ids'] if i in T]; [unite(q[0],b,x['id']) for b in q[1:]]
        return r,ms,unite
    def finish(ms):   # the public identifier: the member that was public first; if none, the smallest
        o={}; c={}
        for m in ms.values(): k=min(m,key=lambda i:(order.get(i,1<<60),i)); c[k]=sorted(m); o.update({i:k for i in m})
        return o,c
    rp,mp,unite=join(records,'same_person','not_same')
    # the same-named father (or mother) of one child is one person: worked out here, so that it goes when its reason goes
    par=[h for h in claims.values() if h['predicate'] in('father_of','mother_of') and h['basis']=='written' and h['status']=='current' and h.get('stance')!='denies']
    while True:
        P_=DD(set); [P_[rp(h['object']),h['predicate'],h.get('tie_kind') or 'birth'].add(h['subject']) for h in par if h['object'] in records and h['subject'] in records]; ch=0
        for (kid,q,_),s in sorted(P_.items()):
            s=sorted(s); nn=[set(norm(records[i].get('name')).split())-{'de','del','la','las','los','y','i'} for i in s]
            if len({rp(i) for i in s})<2 or not all(nn) or any(not(a<=b or b<=a) for a in nn for b in nn): continue   # "Francisco" and "Francisco Virosta" agree; "Francisco Gil" and "Francisco Virosta" do not
            for b in s[1:]:
                if unite(s[0],b,None): ch+=1; auto.append(dict(id=f'auto:parent:{s[0]}:{b}',type='same_person',ids=[s[0],b],probability=96,author='build.py',decided_on='2026-12-24',reason=f'names that agree and the same tie ({q}) with one child, whose records are joined'))
        if not ch: break
    pmap,mp=finish(mp); _,me,_=join(evs,'same_event','not_same_event'); emap,me=finish(me); _,mc,_=join(cols,'same_collective','not_same_collective'); cmap,mc=finish(mc)
    R=lambda i:pmap.get(i) or emap.get(i) or cmap.get(i) or i
    for x in all_dec:   # after undoing a joining, somebody must look at what was entered on the joined person
        if x.get('type') in('same_person','same_event','same_collective') and x not in dec and len({R(i) for i in x['ids']})>1:
            q=[h['id'] for h in claims.values() if h['made_by']=='reader' and any(h.get(k) in x['ids'] and h['batch']!=(records.get(h[k]) or evs.get(h[k]) or cols.get(h[k]))['batch'] for k in('subject_record','object_record') if h.get(k) in x['ids'])]
            q+=[h['id'] for h in claims.values() if h['made_by']!='builder' and (any(h.get(k) in x['ids'] for k in('speaker_id','on_behalf_of','heard_from','decided_by')) or any(m.get(k) in x['ids'] for m in h.get('money') or [] for k in('counterpart','collected_by')))]+[y['id'] for y in dec if y['type'] in('tie','protect','text') and set([y.get('subject'),y.get('object'),y.get('person')]+(y.get('ids') or []))&set(x['ids'])]
            if q: av.append(['look_again_after_unjoining',x['id'],sorted(q)])
        elif x.get('type') in('same_person','same_event','same_collective') and x not in dec and all(i in records or i in evs or i in cols for i in x['ids']): av.append(['cancelled_but_still_joined_by_others',x['id'],'they are one through other joinings: cancel those too, or enter a not_same'])
    for h in claims.values():
        for k in('subject','object','speaker_id','said_in','on_behalf_of','heard_from','decided_by'):
            if h.get(k) and ID.fullmatch(str(h[k])): h[k]=R(h[k])
        if h.get('object') and h['object']==h['subject'] and h['predicate']!='possibly_same': av.append(['tie_with_oneself_after_joining',h['id'],h['subject']])
        h['money']=[dict(m,**{k:R(m[k]) for k in('counterpart','collected_by') if m.get(k)}) for m in h.get('money') or []]; h['measures']=[dict(m,**{k:R(m[k]) for k in('out_of_id',) if m.get(k)}) for m in h.get('measures') or []]
    # --- places
    pl=read_json(BASE+'data/places.json') if os.path.exists(BASE+'data/places.json') else {'places':[],'wordings':{}}; EN_=read_json(BASE+'schema/place-names-en.json'); other_=lambda a,b:b if b!=a else None; pl['places']=[dict(x,name_en=other_(x['name'],x.get('name_en') or EN_['places'].get(x['id'])),**{k+'_en':other_(x.get(k),EN_['areas'].get(x.get(k))) for k in('province','region','country')}) for x in pl['places']]   # the English names of today: only where they differ
    LG={x['id']:x for x in pl['places']}; LIT={norm(k):v if isinstance(v,dict) else {'id':v} for k,v in pl['wordings'].items()}
    for k,v in LIT.items():
        if v.get('id') and v['id'] not in LG: stop(f'places.json: "{k}" goes to {v["id"]}, which does not exist')
    UNSURE={norm(k) for k in pl.get('not_located') or {}}
    def entry(s,doubtful=False):   # a doubtful wording may have an answer of its own ("[dudoso] Cañete"): it comes first
        own='dudoso '+norm(s)
        if doubtful and own in UNSURE: return {}
        return (LIT.get(own) if doubtful else None) or LIT.get(norm(s)) or ({} if norm(s) in UNSURE else LIT.get(own)) or {}
    def geo(s,doubtful=False): v=entry(s,doubtful) if s else {}; return v['id'] if v.get('id') and v.get('confidence',95)>=60 else None
    preads=[]
    for h in claims.values():
        s=h.get('place_text'); h['place_id']=geo(s,(h.get('place_confidence') or 100)<60)
        if h.get('places'): h['place_id']=None; preads+=[dict(claim_id=h['id'],place_text=x['place'],place_id=geo(x['place']),confidence=x.get('confidence'),reason=x.get('reason')) for x in h['places']]
        elif s and h.get('place_confidence') is None: h['place_confidence']=entry(s).get('confidence')
        if h.get('place_confidence') is not None and h['place_confidence']<40: h['place_id']=None   # a doubtful place keeps its coordinates, with the doubt beside them; an improbable one does not
    for o in plnm+plrl:
        t,RF=o['place'],ST_.refs(batches[o['batch']]); spot=lambda s:(s,LG[s]['name']) if s in LG else (geo(s),s)
        o['place_id'],o['place_text']=spot(t)
        if o['source_id'] not in srcs: stop(f'{o["batch"]}: a name or a relation of the place {t} names a source that does not exist: {o["source_id"]}'); continue
        if o.get('other_place'): o['other_place_id'],o['other_text']=spot(o['other_place'])
        for k,m in(('collective',cmap),('event',emap)):
            if o.get(k):
                j=RF(o[k]) or o[k]
                if j not in m: stop(f'{o["batch"]}: place_relations names something that does not exist: {o[k]}'); continue
                o[k+'_id']=m[j]
    inst_={}; iname={}; inames=[]
    for t_,L_ in(('institutions',inst),('institution_relations',irel),('institution_powers',ipow),('institution_acts',iact),('source_makers',smak)):
        for o in L_:
            RF=ST_.refs(batches[o['batch']])
            if o.get('source_id') and o['source_id'] not in srcs: stop(f'{o["batch"]}: {t_} names a source that does not exist: {o["source_id"]}')
            for k,c_,m in(('collective','collective_id',cmap),('institution','institution_id',cmap),('other','other_id',cmap),('event','event_id',emap),('rule_event','rule_event_id',emap),('person','person_id',None)):
                if o.get(k):
                    j=RF(o[k]) or o[k]; j=R(j) if m is None else m.get(j)
                    if not j or m is None and not exists(j): stop(f'{o["batch"]}: {t_} names something that does not exist: {o[k]}'); continue
                    o[c_]=j
            if o.get('claim'): o['claim_id']=KEYS[o['batch']].get(o['claim'],o['claim'])
            if o.get('place'): o['place_id'],o['place_text']=(o['place'],LG[o['place']]['name']) if o['place'] in LG else (geo(o['place']),o['place'])
            if o.get('over'): o['over_whom']=o['over']
            if o.get('claim_id') and o['claim_id'] not in claims: stop(f'{o["batch"]}: {t_} names a claim that does not exist: {o["claim_id"]}')
            if t_=='institutions':
                z=inst_.setdefault(o['collective_id'],o)
                if z is not o and(z['kind'],z['unit'])!=(o['kind'],o['unit']): stop(f'{o["batch"]}: {o["collective_id"]} is already {z["kind"]}, {z["unit"]} in {z["batch"]}, and here {o["kind"]}, {o["unit"]}')
                for s in o.get('names') or []:
                    q=norm(s); who=iname.setdefault(q,o['collective_id'])
                    if who!=o['collective_id']: stop(f'{o["batch"]}: the name "{s}" belongs to two institutions, {who} and {o["collective_id"]}')
                    elif not any(y['collective_id']==who and y['name']==s for y in inames): inames.append(dict(collective_id=who,name=s,search_key=q,batch=o['batch']))
            else:
                for c_ in('institution_id','other_id'):
                    if o.get(c_) and o[c_] not in inst_: stop(f'{o["batch"]}: {t_}: {o[c_]} is not in institutions: say there what kind of body it is')
    inst=list(inst_.values())
    # --- does it stand?
    clinks=sorted({(a,k,R(b) if ID.fullmatch(b) else b) for a,k,b in seen_links}); rests=DD(list); [rests[a].append(b) for a,k,b in clinks if k=='rests_on']
    ok_ver=lambda T,i:T[i].get('status','current') not in V.OUR_ERROR;   # a first trial that a second one replaced, or a law later revoked, did happen
    ev_ok={c:any(ok_ver(evs,i) for i in m) for c,m in me.items()}; col_ok={c:any(ok_ver(cols,i) for i in m) for c,m in mc.items()}
    contested={x['source_id'] for x in remarks if x['kind'] in('forged','altered') and x.get('speaker') not in('self','litigant','lawyer','family','accused')}; spoken={x['source_id'] for x in remarks if x['kind'] in('forged','altered')}
    for h in claims.values():
        if h['made_by']=='builder' and h['subject_record'][0] in 'EC' and h['predicate']!='was_in': ver=evs.get(h['subject_record']) or cols.get(h['subject_record']); h['status']=ver.get('status','current') if ver.get('status') in V.OUR_ERROR else 'current'
        h['undermined']='event_refuted' if any(h.get(k) in ev_ok and not ev_ok[h[k]] or h.get(k) in col_ok and not col_ok[h[k]] for k in('subject','object','said_in')) else 'source_contested' if h.get('source_id') in spoken else None
        if h['predicate']=='possibly_same' and h['subject']==h.get('object') and not h['undermined']: h['undermined']='joined_since'   # the doubt was settled: they are one record now
    fell=lambda j:j in gone or (j in claims and (claims[j]['status'] in V.OUR_ERROR or claims[j]['undermined'] in('rests_on_refuted','event_refuted') or claims[j]['undermined'] and claims[j].get('source_id') in contested)) or (j in ev_ok and not ev_ok[j])
    while True:
        n=0
        for i,js in rests.items():
            if i in claims and claims[i]['undermined']!='rests_on_refuted' and any(fell(j) for j in js): claims[i]['undermined']='rests_on_refuted'; n+=1
        if not n: break
    for a,k,b in clinks:
        if k=='superseded_by' and a in claims and fell(b): av.append(['replaced_by_something_that_fell',a,b])
        if b not in claims and b not in gone and not exists(b): stop(f'claim {a}: {k} {b}, which does not exist')
    halt()
    for h in claims.values(): h['standing']=int(h['status'] not in V.NOT_STANDING and h['modality']!='asked' and not(h['undermined'] in('rests_on_refuted','event_refuted','joined_since') or h['undermined'] and h.get('source_id') in contested))
    # --- summaries of events and collectives
    about=DD(list); [about[h['subject']].append(h) for h in claims.values()]; ev2=[]; 
    pick=lambda T,m,c:sorted(m,key=lambda i:(not ok_ver(T,i),i!=c,-len(T[i].get('description_es') or ''),i))
    def one(k,T,m): return next((T[i][k] for i in m if T[i].get(k)),None)
    def dates(L):
        """Versions that can all be true: what they share. Versions that cannot: all of it, marked."""
        L=[h for h in L if h['date_from'] or h['date_to']]
        if not L: return None,None,None,0
        a,b=max(h['date_from'] or MIN for h in L),min(h['date_to'] or MAX for h in L); tx=list(dict.fromkeys(h['date_text'] for h in sorted(L,key=lambda h:(precision(h),h['date_from'] or MIN,h['id']))))
        if a<=b: return tx[0],a if a!=MIN else None,b if b!=MAX else None,0
        a,b=min(h['date_from'] or MIN for h in L),max(h['date_to'] or MAX for h in L)
        return ' / '.join(dict.fromkeys(h['date_text'] for h in sorted(L,key=lambda h:(h['date_from'] or MIN,h['id'])))),a if a!=MIN else None,b if b!=MAX else None,1
    for c,m in me.items():
        m=pick(evs,m,c); b=evs[m[0]]; A=[h for h in about[c] if h['standing']] or [h for h in about[c] if h['made_by']=='builder']
        on=[h for h in A if h['predicate']=='occurred_on']; at=sorted((h for h in A if h['predicate']=='occurred_at'),key=lambda h:(h['subject_record']!=m[0],h['made_by']!='builder',h['value']=='took_effect',h['value']=='unknown',h['id'])); rl=sorted({h['value'] for h in A if h['predicate']=='reality_is'})
        tx,a,z,dis=dates(on); en=[h['date_end_to'] for h in on if h['date_end_to']]; main=next((h for h in at if h['value']!='took_effect'),at[0] if at else None); aff=next((h for h in at if h is not main and h['value']=='took_effect'),None)
        rp_=DD(set); [rp_[h['value']].add(h['place_id'] or norm(h['place_text'])) for h in at if h.get('sequence') is None and not h.get('journey')]   # the stops of an expedition are not rival places
        ef=DD(set); [ef[h['subject_record']].add(h['place_id'] or norm(h['place_text'])) for h in at if h['value']=='took_effect' and h.get('sequence') is None and not h.get('journey')]; rp_.pop('took_effect',0); ef=list(ef.values()); far=any(not x&y for k,x in enumerate(ef) for y in ef[k+1:])   # a decision may reach several places: they disagree only if two versions share none
        afs=[h for h in at if h is not main and h['value']=='took_effect' and aff and h['subject_record']==aff['subject_record']]; several=len({h['place_id'] or norm(h['place_text']) for h in afs})>1
        aft,afi=(b.get('place_affected') or ', '.join(sorted({h['place_text'] for h in afs})),None) if several else (aff and aff['place_text'],aff and aff['place_id'])
        ev2.append(dict(b,id=c,title_en=one('title_en',evs,m),description_en=one('description_en',evs,m),subtype=one('subtype',evs,m),freedom=one('freedom',evs,m),response=one('response',evs,m),date_text=tx or b['date'],date_from=a,date_to=z,date_end_to=max(en) if en else None,date_kind=next((h['date_kind'] for h in on if h.get('date_kind')),None),date_disputed=dis,
          place=main and main['place_text'],place_id=main and main['place_id'],place_role=main and main['value'],place_affected=aft,place_affected_id=afi,place_disputed=int(far or any(len(s)>1 for s in rp_.values())),reality=rl[0] if len(rl)==1 else 'versions_differ' if rl else b['reality'],
          speaker_name=None,_sp=R(b['speaker_ref']) if b.get('speaker_ref') else b.get('speaker_id'),status=b.get('status','current'),undermined='source_contested' if all(evs[i].get('source_id') in spoken for i in m) else None,standing=int(ev_ok[c] and not all(evs[i].get('source_id') in contested for i in m)),n_versions=len(m),_m=m,sort_date=midway(tx or b['date'],a,z)))
    E2={e['id']:e for e in ev2}
    pred=[(h['object'],h['subject']) for h in claims.values() if h['standing'] and h['predicate'] in('follows','responds_to','carries_out','revokes') and h.get('object') in E2 and h['subject'] in E2]+[(h['subject'],h['object']) for h in claims.values() if h['standing'] and h['predicate']=='cause_of' and h.get('object') in E2 and h['subject'] in E2]
    for _ in range(12):
        ch=0
        for x,y in sorted(pred):
            p,q=E2[x]['sort_date'],E2[y]['sort_date']
            if p and q and p>q and p<=(E2[y]['date_to'] or MAX): E2[y]['sort_date']=p; ch+=1
        if not ch: break
    for x,y in sorted(pred):
        if E2[x]['date_from'] and E2[y]['date_to'] and E2[x]['date_from']>E2[y]['date_to']: av.append(['order_contradicts_dates',x,y])
    col2=[]
    for c,m in mc.items():
        m=pick(cols,m,c); b=cols[m[0]]; A=[h for h in about[c] if h['standing']]; ty=sorted({h['value'] for h in A if h['predicate']=='nature_is'}); sx=sorted({h['value'] for h in A if h['predicate']=='sex'}); ds=[parse_date(cols[i]['date']) for i in m if cols[i].get('date')]
        col2.append(dict(b,id=c,description_en=one('description_en',cols,m),type=b.get('type') if b.get('type') in ty else ty[0] if ty else None,type_disputed=int(len(ty)>1),sex=sx[0] if len(sx)==1 else 'mixed' if sx else None,place=one('place',cols,m),place_id=geo(one('place',cols,m)),date_text=' / '.join(dict.fromkeys(cols[i]['date'] for i in m if cols[i].get('date'))) or None,date_from=min(x[0] or MIN for x in ds) if ds else None,date_to=max(x[1] or MAX for x in ds) if ds else None,standing=int(col_ok[c]),_m=m))
        for k,z in(('date_from',MIN),('date_to',MAX)): col2[-1][k]=None if col2[-1][k]==z else col2[-1][k]
    def place_in_order(h):   # "before December 1677" goes at the start of that December
        if h.get('date_from') or not h.get('date_to'): return midway(h.get('date_text'),h.get('date_from'),h.get('date_to'))
        t=h['date_text'].lstrip('.').strip()
        try: return parse_date(t)[0] or h['date_to']
        except Exception: return h['date_to']
    for h in claims.values():   # the place of a punishment is ordered on the day of its sentence
        if h['made_by']=='builder' and h.get('presence') in('sent_to','barred_from') and h.get('said_in') in E2 and not h.get('date_text') and ' / ' not in (E2[h['said_in']].get('date_text') or ' / '): h.update({k:E2[h['said_in']].get(k) for k in('date_text','date_from','date_to','date_end_to','date_kind')})
    for h in claims.values(): h['sort_date']=E2[h['object']]['sort_date'] if h['predicate']=='takes_part_in' and not h.get('date_text') else place_in_order(h) if h.get('date_text') else None
    told=DD(list); [told[h['subject'],h['source_id'],h['batch']].append(h) for h in claims.values() if h.get('sequence') is not None and h['sort_date']]
    for L in told.values():   # where the speaker gives the order, dates that allow it follow it
        L.sort(key=lambda h:h['sequence'])
        for a,b in zip(L[-2::-1],L[:0:-1]):
            if a['sort_date']>b['sort_date'] and (a['date_from'] or MIN)<=b['sort_date']: a['sort_date']=b['sort_date']
    # --- persons
    byP=DD(list)
    for h in claims.values():
        byP[h['subject']].append(h)
        if h.get('object') and h['object']!=h['subject']: byP[h['object']].append(h)
    def seen(own,dt=None):
        """The dates at which sources place somebody, or some body, in life -> (starts, ends, every date in papers)"""
        ds,de,ment=[],[],[]
        for h in own:
            f1,f2=(h['date_from'],h['date_end_to'] or h['date_to']) if h.get('date_text') else (E2[h['object']]['date_from'],E2[h['object']]['date_end_to'] or E2[h['object']]['date_to']) if h['predicate']=='takes_part_in' else (None,None)
            ment+=[x for x in(f2,parse_date(h['date_said'])[1] if h.get('date_said') else None) if x]
            if h['predicate']=='native_of' or h.get('stance')=='denies' or h.get('date_kind') in('scope_only','published') or h['modality'] in('ordered','asked') or h['predicate']=='takes_part_in' and h['value']=='mentioned' or dt and f1 and f1>dt: continue
            if f1: ds.append(f1)
            if f2: de.append(min(f2,dt) if dt else f2)
        return ds,de,ment
    applied=lambda mine:(lambda G_:{g:s for g,q in sorted(G_.items()) if (s:=group_state(q))})(by_value(mine)); by_value=lambda mine:{v:[h for h in mine if h['predicate']=='group' and h['value']==v] for v in {h['value'] for h in mine if h['predicate']=='group'}}
    pers=[]; study=lambda i:batches[records[i]['batch']]['study']; ORD={'main':3,'connected':2,'background':1}; texts=DD(list)
    for x in dec:
        if x['type']=='text':
            c=R(x['person'])
            if set(x['records'])<=set(mp[c]): texts[c].append(x)
            else: av.append(['text_no_longer_applies',x['id'],'the person was unjoined after the text was written'])
    for c,m in sorted(mp.items()):
        m=sorted(m,key=lambda i:(i!=c,-len(records[i].get('summary_es') or ''),i)); fs=[records[i] for i in m]; hs=byP[c]; mine=[h for h in hs if h['subject']==c]; own=[h for h in mine if h['standing']]; T=texts[c]
        first=lambda k:next((x[k] for x in reversed(T) if x.get(k)),None) or next((f[k] for f in fs if f.get(k)),None)
        n=next((x['name'] for x in reversed(T) if x.get('name')),None) or first('name')
        if n: w=set(norm(n).split()); n=max((f['name'] for f in fs if f.get('name') and w<=set(norm(f['name']).split())),key=lambda s:(len(norm(s).split()),s==n,s),default=n)   # "Claudio" gives way to "Claudio Moreno Tomás"
        a,b,t=birth(own,c,av); wrote={x['decided_on'] for x in T}
        story=next((x['life_story_es'] for x in reversed(T) if x.get('life_story_es')),None) or max((f['life_story_es'] for f in fs if f.get('life_story_es')),key=lambda s:(len(s),s),default=None)
        if len({f['sex'] for f in fs if f.get('sex')})>1: av.append(['joined_with_different_sex',c,n])
        df=nearer(sorted((h for h in own if h['predicate'] in('death','burial') and h.get('stance')!='denies' and (h['date_from'] or h['date_to'])),key=lambda h:(h['status']!='current',*precision(h)[:2],h['predicate']!='death',h['id'])))
        if any(x['date_to'] and y['date_from'] and x['date_to']<y['date_from'] for x in df for y in df if x['predicate']==y['predicate']): av.append(['deaths_disagree',c,n])
        dt=df[0]['date_to'] if df else None; ds,de,ment=seen(own,dt)
        if dt:
            for h in own:
                if h['predicate'] in('age','marriage','birth','baptism','resides_in','occupation') and h['date_from'] and h['date_from']>dt: av.append(['claim_after_death',c,n,h['id']])
            if a and dt<a: av.append(['dies_before_birth',c,n])
        mets={h.get('method') for h in own if h.get('method')}; sx=[h for h in own if h['predicate']=='sex']; s0=first('sex')
        lv=max((f['level'] for f in fs),key=ORD.get)
        pers.append(dict(id=c,name=n,label=n or in_brackets(fs[0].get('descriptor') or 'sin nombre'),sex='disputed' if len({h['value'] for h in sx})>1 or any(h.get('stance') in('denies','doubts') for h in sx) or s0 and any(h['value']!=s0 for h in sx) or len({f['sex'] for f in fs if f.get('sex')})>1 else s0 or (sx[0]['value'] if sx else None),level=lv,study=sorted({s for i in m for s in (records[i].get('study') or [study(i)])}) if lv!='background' else None,reason=first('reason'),
          birth_from=a,birth_to=b,birth_basis=t,death_from=df[0]['date_from'] if df else None,death_to=dt,death_basis=df[0]['modality'] if df else None,active_from=min(ds) if ds else None,active_to=max(de) if de else None,mentioned_until=max(ment) if ment else None,
          groups=applied(mine),**{k:first(k) for k in('summary_es','summary_en','life_story_en','translation_status')},life_story_es=story,story_to_check=int(any(h['undermined'] in('rests_on_refuted','event_refuted') for h in mine) or any(x['type'] in('refute','change_status') and any(claims[i]['subject']==c or claims[i].get('object')==c for i in x['targets'] if i in claims) and not any(w>x['decided_on'] for w in wrote) for x in dec if x['type'] in('refute','change_status') and (first('summary_es') or story))),
          not_to_confuse_with=' | '.join(dict.fromkeys(f['not_to_confuse_with'] for f in fs if f.get('not_to_confuse_with'))) or None,_mets=mets,n_sources=len({h['source_id'] for h in own if h.get('source_id')}),disputed=int(any(h['status']=='disputed' for h in own)),note=' | '.join(dict.fromkeys(f['note'] for f in fs if f.get('note'))) or None))
    PP={p['id']:p for p in pers}
    for k in col2:   # what is worked out for a person is worked out for a collective too, by the same rule
        mine=[h for h in byP[k['id']] if h['subject']==k['id']]; own=[h for h in mine if h['standing']]; ds,de,ment=seen(own)
        k.update(groups=applied(mine),active_from=min(ds) if ds else None,active_to=max(de) if de else None,mentioned_until=max(ment) if ment else None,_mets={h.get('method') for h in own if h.get('method')},n_sources=len({h['source_id'] for h in own if h.get('source_id')}),disputed=int(any(h['status']=='disputed' for h in own)),study=sorted({batches[cols[i]['batch']]['study'] for i in k['_m']}) if k.get('level')!='background' else None)
    # --- joined lives: persons of 80 to 94 that are probably one. Nothing of theirs is moved
    lives=[]; lpers=[]; lcl=[]; inlife={}; apart={frozenset((R(a),R(b))) for x in dec if x['type']=='not_same' for a in x['ids'] for b in x['ids'] if a!=b}
    for x in dec:
        if x['type']!='same_life': continue
        v=hid('V','life',x['id']); L_={R(x['main']):dict(is_main=1,probability=100)}
        for m in x['members']:
            c=R(m['person'])
            if c in L_: av.append(['life_member_already_joined',x['id'],m['person']]); continue
            L_[c]=dict(is_main=0,probability=m['probability'],linked_to=R(m['linked_to']),link_probability=m['link_probability'],arguments=m['arguments'])
        bad=[c for c in L_ if c not in PP]
        if bad: stop(f'decision {x["id"]}: {bad} is not a person today'); continue
        for c in L_:
            if c in inlife: stop(f'decision {x["id"]}: {c} is already in the life {inlife[c]}')
            inlife[c]=v
        for a in L_:
            for b in L_:
                if a<b and frozenset((a,b)) in apart: stop(f'decision {x["id"]}: a decision not_same keeps {a} and {b} apart')
        if len(L_)<2: av.append(['life_of_one',x['id'],v]); [inlife.pop(c) for c in L_]; continue
        for c in L_: PP[c]['life_id']=v
        for n_,c in enumerate(sorted(L_,key=lambda c:(PP[c]['active_from'] or MAX,PP[c]['active_to'] or MAX,c))): lpers.append(dict(L_[c],life_id=v,person_id=c,position=n_+1))
        lives.append(dict(id=v,main_person_id=R(x['main']),name=PP[R(x['main'])]['label'],probability=x['probability'],reason=x['reason'],n_persons=len(L_),decided_on=x['decided_on'],author=x['author']))
        for k in x.get('clashes') or []:
            q=(k.get('claims') or [])+[None,None]
            for i in q[:2]:
                if i and i not in claims: stop(f'decision {x["id"]}: clash with {i}, which does not exist')
            w=[next((c for c in L_ if i and c in(claims[i]['subject'],claims[i].get('object'))),None) for i in q[:2]]
            lcl.append(dict(life_id=v,kind=k['kind'],person_id=w[0],other_person_id=w[1],claim_id=q[0],other_claim_id=q[1],note=k['note'],found_by='reader'))
        Z=sorted(L_)
        for n_,a in enumerate(Z):
            for b in Z[n_+1:]:
                p,q=PP[a],PP[b]; say=lambda k,note,i=None,j=None:lcl.append(dict(life_id=v,kind=k,person_id=a,other_person_id=b,claim_id=i,other_claim_id=j,note=note,found_by='builder'))
                if p['sex'] and q['sex'] and p['sex']!=q['sex']: say('sex','Los papeles no dicen el mismo sexo')
                if p['birth_from'] and p['birth_to'] and q['birth_from'] and q['birth_to'] and (p['birth_from']>q['birth_to'] or q['birth_from']>p['birth_to']): say('age','Las fechas de nacimiento que salen de los papeles no coinciden')
                for g,h in((p,q),(q,p)):
                    if g['death_to'] and h['active_to'] and h['active_to']>g['death_to']: say('date','Uno aparece vivo después de la muerte del otro')
                D_=lambda c:[(h['date_from'],h['place_id'],h['id']) for h in byP[c] if h['subject']==c and h['standing'] and h.get('place_id') and h['date_from'] and h['date_from']==h['date_to'] and h['predicate'] in('was_in','stays_in')]
                for d1,l1,i in D_(a):
                    for d2,l2,j in D_(b):
                        if d1==d2 and l1!=l2: say('place',f'El mismo día, {d1}, en dos lugares',i,j)
    # --- coherence of families
    kids=DD(set); prog=DD(set)
    for h in claims.values():
        if h['predicate'] in('father_of','mother_of') and h['standing'] and h.get('stance')!='denies' and h.get('tie_kind') in(None,'birth'):
            u,v=h['subject'],h['object']; kids[u].add(v); p,q=PP.get(u),PP.get(v)
            if h['basis']=='written' and h['status']=='current': prog[v,h['predicate']].add(u)
            if p and q and p['death_to'] and q['birth_from'] and int(q['birth_from'][:4])>int(p['death_to'][:4])+(h['predicate']=='father_of'): av.append(['born_after_parent_died',h['id'],p['label'],q['label']])
            if p and q and all(z[k] for z in(p,q) for k in('birth_from','birth_to')):
                mn=int(q['birth_to'][:4])-int(p['birth_from'][:4]); mx=int(q['birth_from'][:4])-int(p['birth_to'][:4])
                if mn<12 or mx>(56 if h['predicate']=='mother_of' else 80): av.append(['impossible_parental_age',h['id'],p['label'],q['label']])
            if p and p['sex']==('male' if h['predicate']=='mother_of' else 'female'): av.append(['parent_of_the_other_sex',h['id'],p['label']])
    for (v,k),s in sorted(prog.items()):
        if len(s)>1: av.append(['several_documented_parents',k,v,sorted(s)])
    st={}
    for s in sorted(kids):
        if s in st: continue
        stack=[(s,iter(sorted(kids[s])))]; st[s]=1
        while stack:
            u,it=stack[-1]; v=next(it,None)
            if v is None: st[u]=2; stack.pop()
            elif st.get(v)==1: av.append(['parentage_cycle',u,v])
            elif v not in st: st[v]=1; stack.append((v,iter(sorted(kids.get(v,())))))
    # --- detail rows
    imp=[]; eg={}; en_={}; off_={}; money=[]; meas=[]; codes=[]; offs=[]; outs=[]; pens=[]; harms=[]; W=lambda o:dict(words=o.get('words'),our_words=o.get('our_words'))
    for h in claims.values():
        y=int(h['date_from'][:4]) if h.get('date_from') else None; c=h['id']
        for n,m in enumerate(h['money']):
            lo,hi,u,unc=parse_amount(m['amount'],m.get('system'),V.UNITS,y); dr=m.get('direction') or(None if m['kind'] in V.MONEY_NEEDS_DIRECTION|V.MONEY_NO_DIRECTION else 'out' if m['kind'] in V.MONEY_OUT else 'in')
            money.append(dict(m,id=hid('M',c,n),claim_id=c,counterpart=m.get('counterpart') or(h['object'] if h.get('object') and h['object'][0] in 'PC' else None),direction=None if m['kind']=='freedom_price' else dr,amount=norm_amount(str(m['amount'])),quantity_min=lo,quantity_max=hi,unit=u,uncertain=unc,system_inferred=int(bool(m.get('system_inferred'))),each=int(bool(m.get('each'))),part=int(bool(m.get('part')))))
        for n,m in enumerate(h['measures']):
            lo,hi,u,unc=parse_measure(m['amount']); o1=parse_measure(m['out_of']) if m.get('out_of') else (None,None)
            meas.append(dict(m,id=hid('Z',c,n),claim_id=c,quantity_min=lo,quantity_max=hi,unit=u,uncertain=unc,part=int(bool(m.get('part'))),out_of_min=o1[0],out_of_max=o1[1]))
        for x in h.get('codes') or []: x=x if isinstance(x,dict) else {'code':x}; b,_,n=x['code'].partition(':'); codes.append(dict(claim_id=c,code=b,figure=float(n) if n else None,words=x.get('words')))
        for o in h.get('offences') or []: offs.append(dict(claim_id=c,code=o['code'],act=o.get('act'),degree=o.get('degree'),derived=int(bool(o.get('derived'))),**W(o)))
        if h.get('predicate')=='takes_part_in' and h.get('value')=='convicted' and not h.get('outcomes'): outs.append(dict(claim_id=c,code='convicted',derived=1))   # the role says it
        for o in h.get('outcomes') or []: outs.append(dict(claim_id=c,code=o['code'],date_text=o.get('date'),derived=int(bool(o.get('derived'))),**W(o)))
        for o in h.get('harms') or []: harms.append(dict(claim_id=c,code=o['code'],**W(o)))
        for o in h.get('penalties') or []:
            lo,hi,u,_=parse_measure(o['amount']) if o.get('amount') else (None,)*4
            pens.append(dict(claim_id=c,kind=o['kind'],amount=o.get('amount'),quantity_min=lo,quantity_max=hi,unit=u,each=int(bool(o.get('each'))),joint=o.get('joint'),state=o['state'],condition=o.get('condition'),derived=int(bool(o.get('derived'))),**W(o)))
    PASSING=lambda g:g[:4] in('LEG.','HEA.','POV.') or g in('REL.PENANCED','MOV.FUGITIVE')   # a state that begins and ends: it goes on an event only if the dates meet
    carry=DD(set); [carry[h['subject']].add(h['value']) for h in claims.values() if h['predicate']=='group' and h['standing'] and h['stance']=='affirms']
    for e in ev2:
        c=e['id']; here=set().union(*[carry[h['subject']] for h in byP[c] if h['predicate']=='takes_part_in' and h['standing'] and h['value'] not in('judge','enforcer','witness','summoned','mentioned','protector')] or [set()])
        for i in e['_m']:
            for g in as_l(evs[i].get('absent_groups')): eg[c,g]='absence'
            for n,z in enumerate(evs[i].get('impacts') or []):
                imp.append(dict(z,id=hid('I',i,n),event_id=c,version_id=i,grounds=as_l(z.get('grounds')) or None))
                if z.get('group_code'): eg[c,z['group_code']]='impact'
            for g in as_l(evs[i].get('groups')): eg.setdefault((c,g),'participant' if g in here else 'our_reading')
        # what a paper of this event calls those it is about, when nobody had put the group on the event. In a wanted notice the witness is somebody it looks for
        about={h['subject'] for h in byP[c] if h['predicate']=='takes_part_in' and h['standing'] and h.get('stance')!='denies' and h['value'] not in('judge','enforcer','mentioned','protector','signatory','countersigner')+(() if e.get('subtype')=='requisitoria' else ('witness','summoned'))}; own={evs[i].get('source_id') for i in e['_m']}|{h['source_id'] for h in byP[c]}
        for h in [h for s in sorted(about) for h in byP[s] if h['subject']==s and h['predicate']=='group' and h['standing'] and h['stance']=='affirms' and h.get('speaker') not in('researcher','scholar') and h.get('modality')!='deduced' and h.get('basis')!='inferred' and (h.get('said_in')==c or h['source_id'] and h['source_id'] in own and (not PASSING(h['value']) or h.get('date_from') and e.get('date_from') and h['date_from'][:4]<=(e.get('date_end_to') or e.get('date_to') or e['date_from'])[:4] and (h.get('date_end_to') or h.get('date_to') or h['date_from'])[:4]>=e['date_from'][:4]))]: eg.setdefault((c,h['value']),'named_in_its_papers')
        VO_=['period','period_as_reported','modern','not_recorded','ours']; who={h['subject'] for h in byP[c] if h['predicate']=='takes_part_in' and h['standing']}
        for (e_,g),b in [x for x in eg.items() if x[0][0]==c]:   # the best voice behind the name, in this event
            vs=[] if b=='absence' else [voice_of(h) for s in who for h in byP[s] if h['subject']==s and h['predicate']=='group' and h['value']==g and h['standing'] and h['stance']=='affirms']+[voice_of(dict(speaker=z.get('speaker'),method=evs[i].get('method'))) for i in e['_m'] for z in evs[i].get('impacts') or [] if z.get('group_code')==g and z.get('speaker')]
            papers={evs[i].get('source_id') for i in e['_m']}|{k['source_id'] for k in byP[c]}
            near=[] if b=='absence' else [voice_of(h) for s in who for h in byP[s] if h['subject']==s and h['predicate']=='group' and h['value']==g and h['standing'] and h['stance']=='affirms' and (h['source_id'] in papers or h.get('said_in')==c)]+[voice_of(dict(speaker=z.get('speaker'),method=evs[i].get('method'))) for i in e['_m'] for z in evs[i].get('impacts') or [] if z.get('group_code')==g and z.get('speaker')]
            here_=min(near,key=VO_.index) if near else None; best=min(vs,key=VO_.index) if vs else 'ours'
            en_[c,g]=here_ if here_ and here_.startswith('period') else 'only_in_another_paper' if best.startswith('period') else here_ or best
        off={x for i in e['_m'] for x in as_l(evs[i].get('offences'))}|{o['code'] for h in byP[c] if h['predicate']=='takes_part_in' and h['standing'] and h.get('stance')!='denies' for o in h.get('offences') or []}
        off_[c]=off&V.WAY_OF_LIFE
        e['concerns']='marginalisation' if any(b!='our_reading' or g[:4]!='OCC.' for (e_,g),b in eg.items() if e_==c and (b=='impact' or g[:4]!='OCC.')) or off&V.WAY_OF_LIFE else 'life'
    for c in corr+nov:
        if c['about'][:2]=='T-' or ARG_ID.fullmatch(c['about']): continue   # a passage, or an argument: looked for when they are ready
        if not exists(c['about']): stop(f'correction or novelty in {c["batch"]} about {c["about"]}, which does not exist'); continue
        c['about']=R(c['about'])
    halt()
    names=[]
    for i,f in sorted(records.items()):
        for t,q in(('main',[f.get('name')]),('spelling',f.get('spellings') or []),('alias',f.get('aliases') or [])): names+=[dict(record_id=i,wording=s,type=t) for s in q if s and not any(y['wording']==s and y['type']==t for y in f.get('names') or [])]
        for x in f.get('names') or []: names.append(dict(record_id=i,wording=x['wording'],type=x['type'],source_id=ST_.sources(batches[f['batch']])(x['source']) if x.get('source') else None,speaker=x.get('speaker'),date_text=x.get('date'),doubtful=int(bool(x.get('doubtful')))))
    names=[dict(dict(doubtful=0),**x,person_id=pmap[x['record_id']],search_key=norm(x['wording']),loose_key=loose(x['wording'])) for x in names]
    # --- the source layer, and what rests on it
    disk=PS.load(stop); halt(); wd=disk[4]
    QS=[dict(x,source_id=claims[i]['source_id'],method=claims[i].get('method'),page=claims[i].get('page'),where=dict(claim_id=i,impact=0)) for i in sorted(quotes) for x in quotes[i]]
    for i,o in sorted(evs.items()):
        z=dict(source_id=o['source_id'],method=o['method'],page=o.get('page'),language=o.get('quote_language'),reports=REP[o['batch']])
        if o.get('quote'): QS.append(dict(z,text=o['quote'],en=o.get('quote_en'),where=dict(event_id=emap[i],impact=0,_v=i)))
        QS+=[dict(z,text=m['quote'],where=dict(event_id=emap[i],impact=1,_v=i)) for m in o.get('impacts') or [] if m.get('quote')]
    psg,locs,plinks,unver,new,PK=PS.harvest(QS,given,srcs,disk,today)
    for k,why,t in new.pop('refused'): stop(f'passage {k[1] if k else ""} of {k[0] if k else "a batch"} cannot enter: {why}: {t}')
    halt()
    if wb:   # a document that leaves with its batch takes with it the words copied from it. The files of data/passages/ keep them, so the decision can be undone
        off={i for i,x in psg.items() if x['source_id'] not in srcs}; psg={i:x for i,x in psg.items() if i not in off}; locs=[o for o in locs if o['passage_id'] not in off]; plinks=[o for o in plinks if o['passage_id'] not in off]
        for x in psg.values():
            if x.get('read_in_source_id') and x['read_in_source_id'] not in srcs: x['read_in_source_id']=None
    else: off=set()
    pid=lambda l,k:k if re.fullmatch(r'(?:T|WP)-[0-9a-f]{12}',k) else PK.get((l,k)); wq=WO_.words(BASE+'data'); say_=collections.ChainMap(psg,wq)   # the words of works too, for a link that a reader writes. No rule ever looks for a quotation among them
    for o in links_:
        t=pid(o['batch'],o['passage']); c=KEYS[o['batch']].get(o.get('claim'),o.get('claim')); e=o.get('event') and (ST_.refs(batches[o['batch']])(o['event']) or o['event'])
        if t in wq and wq[t]['truth']=='fiction': stop(f'{o["batch"]}: {c or e} cannot rest on {t}: it is the words of a work that presents itself as invented'); continue
        if t not in say_ or c and c not in claims or e and e not in evs: stop(f'{o["batch"]}: a link joins {o["passage"]} and {c or e}, and one of them does not exist (or the passage was not accepted)'); continue
        plinks.append(dict(passage_id=t,claim_id=c,event_id=e and emap[e],impact=0,relation=o['relation'],words=o.get('words'),words_en=o.get('words_en'),page=o.get('page'),decided_by='reader',reason=o['reason']))
    # a link whose words were found on another image than the one the statement cites goes to the passage of the cited image, when there is one: the same words, such as a signature, stand on many
    pgs=DD(set); [pgs[o['passage_id']].add(o.get('page')) for o in locs]; at_=DD(list); [at_[x['source_id']].append(x) for x in psg.values()]; here=DD(set); moved=[]; spare=[]
    stray=[x for x in plinks if x.get('claim_id') in claims and x['passage_id'] in psg and x['relation']!='contradicts' and PS.elsewhere(claims[x['claim_id']].get('page'),pgs[x['passage_id']])]; sid={id(x) for x in stray}
    [here[x['claim_id']].add(x['passage_id']) for x in plinks if x.get('claim_id') in claims and id(x) not in sid and x['relation']=='supports' and PS.images(claims[x['claim_id']].get('page'))]
    for x in stray:
        h=claims[x['claim_id']]; w=x.get('words'); im=PS.images(h['page']); y=min((y for y in at_[h['source_id']] if w and w in y['text'] and any(im&PS.images(p) for p in pgs[y['id']])),key=lambda y:(len(y['text']),y['id']),default=None)
        if y: x.update(passage_id=y['id'],page=h['page']); moved.append(h['id'])
        elif here[h['id']]: spare.append(x)   # the cited image has a passage that may support it: decided below, once each link has been judged
    at=lambda x:(x['passage_id'],x.get('claim_id'),x.get('event_id')); read={at(x) for x in plinks if x['decided_by']=='reader' and x['relation'] in('supports','contradicts')}
    plinks=[x for x in plinks if not(x['decided_by']=='reader' and x['relation']=='not_judged' and at(x) in read)]   # "nobody has judged it" ends when a reader does
    moved_off={(c['about'],t) for c in corr if c['what']=='passage_links' for t in set(re.findall(r'T-[0-9a-f]{12}',str(c.get('before') or '')))-set(re.findall(r'T-[0-9a-f]{12}',str(c.get('after') or '')))}   # a reader moved the statement to another passage, and the correction says from which: the rule does not bring it back
    plinks=[x for x in plinks if not(x['decided_by']=='rule' and (x.get('claim_id'),x['passage_id']) in moved_off)]
    low={at(x) for x in plinks if x['decided_by']=='reader' and x['relation']!='supports'}   # a reader who says that these words do not say it prevails over the rule, and over an earlier link
    plinks=[x for x in plinks if x['decided_by']=='reader' and x['relation']!='supports' or at(x) not in low]
    for o in prim:
        c=KEYS[o['batch']].get(o.get('claim'),o.get('claim')); e=o.get('event') and (ST_.refs(batches[o['batch']])(o['event']) or o['event'])
        if c and c not in claims or e and e not in emap or any(o.get(k) and o[k] not in srcs for k in('source_id','primary_source_id')): stop(f'{o["batch"]}: primary_sources names {c or e or o["source_id"]}, which does not exist'); continue
        o.update(claim_id=c,event_id=e and emap[e])
    for o in ruls:
        c=KEYS[o['batch']].get(o.get('claim'),o.get('claim')); RF=ST_.refs(batches[o['batch']]); e,g=[o.get(k) and (RF(o[k]) or o[k]) for k in('event','rule_event')]
        if c and c not in claims or any(x and x not in emap for x in(e,g)) or any(o.get(k) and o[k] not in srcs for k in('source_id','rule_source_id')): stop(f'{o["batch"]}: rules_invoked names a claim, event or source that does not exist: {o["rule"][:60]}'); continue
        o.update(claim_id=c,event_id=e and emap[e],rule_event_id=g and emap[g])
    for o in gbas+gcon+gatt+brea:
        c=KEYS[o['batch']].get(o.get('claim'),o.get('claim')); e=o.get('event') and (ST_.refs(batches[o['batch']])(o['event']) or o['event'])
        if c and c not in claims or e and e not in emap or o['source_id'] not in srcs: stop(f'{o["batch"]}: group_bases, group_consequences, group_attributes or basis_readings names a claim, event or source that does not exist: {(o.get("words") or str(o))[:60]}'); continue
        o.update(claim_id=c,event_id=e and emap[e])
    said_b={(o['claim_id'] or o['event_id'] or o['argument_id']) for o in gbas if o.get('claim_id') or o.get('event_id') or o.get('argument_id')}; once_b=collections.Counter()
    for o in brea:
        s=o.get('same_words_as'); s=o['same_words_as']=KEYS[o['batch']].get(s,s); a=o.get('claim_id') or o.get('event_id') or o['argument_id']; once_b[a,o['group_code'],o.get('group_named')]+=1
        if s and s not in claims: stop(f'{o["batch"]}: basis_readings, same_words_as names a claim that does not exist: {s}')
        elif o['result']=='said' and (s or a) not in said_b: stop(f'{o["batch"]}: basis_readings says "said" for {s or a}, and group_bases has no row for it')
    [stop(f'basis_readings: {a} was read {n} times for the same group. One row, and found_by says how many read it') for (a,_,_),n in once_b.items() if n>1]
    checks=list(disk[2])
    for o in checks_:
        q={z:pid(o['batch'],o[k]) for z,k in(('passage_id','passage'),('second_passage_id','second_passage'),('preferred_passage_id','preferred')) if o.get(k)}
        if any(x not in psg for x in q.values()): stop(f'{o["batch"]}: a check names a passage that does not exist or was not accepted: {o["passage"]}'); continue
        checks.append(dict(o,**q))
    halt()
    lab={e['id']:e['title_es'] for e in ev2}; lab.update({p['id']:p['name'] or '' for p in pers}); lab.update({c['id']:c['description_es'] for c in col2}); lb=lambda i:lab.get(i,'')
    for x in plinks:
        if x.get('decided_by')=='rule' and x.get('claim_id') and x['claim_id'] in claims and not SU.said(x['words'],dict(claims[x['claim_id']],offences=claims[x['claim_id']].get('offences')),lb): x['relation']='not_judged'
    sp_={id(x) for x in spare}; held={x['claim_id'] for x in plinks if x.get('claim_id') and x['relation']=='supports' and id(x) not in sp_}; n_=len(plinks); plinks=[x for x in plinks if not(id(x) in sp_ and x['claim_id'] in held)]   # a link to another image goes only when one that supports the statement remains: no statement loses its words
    print(f'   {len(moved)} links moved to the image that their statement cites, {n_-len(plinks)} to another image left out; {len(stray)-len(moved)-n_+len(plinks)} stay where the words were read')
    unver=[dict({k:v for k,v in x.items() if k!='where'},claim_id=x['where'].get('claim_id'),event_id=x['where'].get('event_id')) for x in unver]; plinks=[json.loads(x) for x in sorted({json.dumps({k:v for k,v in x.items() if k!='_v'},sort_keys=True,ensure_ascii=False) for x in plinks})]
    NW=DD(list); [NW[x['person_id']].append(x['wording']) for x in names]; pn={p['id']:p['name'] for p in pers}
    for x in plinks: g=x.get('claim_id') and claims[x['claim_id']]['subject'] if x.get('claim_id') in claims else None; x['names_person']=SU.names_whom(x['words'],say_[x['passage_id']]['text'],[pn[g],*NW[g]]) if g in pn else None
    LK=DD(list); LE=DD(list); LN=DD(list); [LK[x['claim_id']].append(x['passage_id']) if x.get('claim_id') else LE[x['event_id']].append((x['passage_id'],x['words'])) for x in plinks if x['relation']=='supports']; [LN[x['claim_id']].append(x['passage_id']) for x in plinks if x['relation']=='not_judged']; UN={x['claim_id'] for x in unver}; UE={x['event_id'] for x in unver}
    for h in claims.values():
        EV_=LE[h['subject']] if h['made_by']=='builder' else []; L=LK[h['id']] or [p for p,w in EV_ if SU.said(w,h,lb) or h['predicate']=='occurred_on' and h['date_from'] and int(h['date_from'][:4]) in SU.numbers(w)]; near=LN[h['id']] or EV_; un=h['id'] in UN or h['made_by']=='builder' and h['subject'] in UE
        h['evidence']='inferred' if h.get('basis')=='inferred' or not h.get('source_id') or h['modality']=='deduced' and h.get('speaker')=='researcher' else ('transcribed' if any(say_[p]['words_by']=='document' for p in L) else 'described') if L else 'passage_not_judged' if near else 'quote_unverified' if un else 'inferred' if h['modality']=='deduced' and h.get('speaker')!='scholar' else 'no_transcription_yet'
    # --- why a statement has no words that support it. A link takes the row away, except where the page says otherwise: a reader closes that one
    gaps=[]; f_=BASE+'data/support-gaps.tsv'
    for l in open(f_,encoding='utf-8').read().split('\n')[1:] if os.path.exists(f_) else []:
        if not l: continue
        i,k,r_=l.split('\t'); h=claims.get(i)
        if k not in V.VOCAB['support_gap']: stop(f'support-gaps.tsv, {i}: unknown code {k}')
        if not h and i not in gone: stop(f'support-gaps.tsv: {i} does not exist')
        if not h or not h['standing'] or LK.get(i) and k!='page_says_otherwise': continue
        if k=='own_deduction' and h['evidence']!='inferred': k='not_checked'   # one of the two is wrong, and a reader must say which
        gaps.append(dict(claim_id=i,code=k,decided_by='reader' if k=='page_says_otherwise' else 'rule',report=r_ or None))
    again={x[k] for x in checks if x['result'] in('agrees','differs') for k in('passage_id','second_passage_id') if x.get(k)}; rr={claims[i]['subject'] for i,L in list(LK.items())+list(LN.items()) if set(L)&again}
    for p in pers+col2: m=p['_mets']; p['verification']='reread' if p['id'] in rr else 'image' if m&{'image','blind_rereading'} else 'htr_ocr' if m&{'htr','ocr'} else 'indirect'
    # --- the name of a group in a passage copied from the document of the event, when nobody has noted who says it
    pe=DD(set); [pe[x['event_id']].add(x['passage_id']) for x in plinks if x.get('event_id')]; ce={h['id']:h['object'] for h in claims.values() if h['predicate']=='takes_part_in' and h['standing']}
    [pe[ce[x['claim_id']]].add(x['passage_id']) for x in plinks if x.get('claim_id') in ce]
    for (e,g),v in list(en_.items()):
        if v in('ours','only_in_another_paper') and g in V.GROUP_WORDS and any(re.search(V.GROUP_WORDS[g],norm(psg[t]['text'])) for t in pe[e] if t in psg and psg[t]['words_by'] in('document','archive_staff')): en_[e,g]='in_the_passage'
    named_=DD(list); [named_[e].append((g,b)) for (e,g),b in eg.items()]
    for e in ev2:   # which reasons put it under marginalisation: the same ones that decide `concerns`, told apart
        c=e['id']; W_=set()
        if off_.get(c): W_.add('charge')
        for g,b in named_[c]:
            if b=='impact': W_.add('measure')
            elif g[:4]!='OCC.': W_.add('name_our_reading' if en_[c,g]=='ours' else 'name_in_source')
        e['concerns_because']=[k for k in V.VOCAB['concerns_because'] if k in W_]
        if bool(W_)!=(e['concerns']=='marginalisation'): stop(f'{c}: concerns and concerns_because disagree')
    # --- which paper writes each form of a name: what the reader says, else the one document whose copied words hold it, else the only document of the record
    cited=DD(set); fallen=DD(set); [(cited if h['standing'] else fallen)[h[k]].add(h['source_id']) for h in claims.values() if h['made_by']=='reader' and h.get('source_id') for k in('subject_record','object_record') if h.get(k) in records]; txt=DD(str)   # a claim that no longer stands gives the name only if no other does
    for x in psg.values(): txt[x['source_id']]+=' | '+norm(x['text'])
    for x in names:
        if x.get('source_id'): x['source_basis']='stated'; continue
        S=cited[x['record_id']] or fallen[x['record_id']]; hit=sorted(s for s in S if x['search_key'] and f" {x['search_key']} " in f' {txt[s]} ')
        if not hit and cited[x['record_id']]: hit=sorted(s for s in fallen[x['record_id']] if x['search_key'] and f" {x['search_key']} " in f' {txt[s]} ')   # the paper does write the name, though what we made of it fell
        if len(hit)==1: x['source_id'],x['source_basis']=hit[0],'found_in_passage'
        elif len(S)==1 and not hit: x['source_id'],x['source_basis']=min(S),'only_source'
        else: x['source_basis']='not_recorded'
    # --- trades that can be counted, and English for the free texts
    said=read_json(BASE+'data/trades.json') if os.path.exists(BASE+'data/trades.json') else {}; trd=[]; unk=collections.Counter()
    for k,v in said.items():
        for x in v:
            if x not in V.VOCAB['trade']: stop(f'data/trades.json: "{k}": {x} is not in the list trade')
    for h in claims.values():
        if h['predicate']=='occupation' and h.get('value'):
            by_='reader' if h['value'] in said else 'rule'; cs=said[h['value']] if h['value'] in said else TR.trades(h['value']); trd+=[dict(claim_id=h['id'],code=x,basis=by_) for x in cs]
            if not cs and h['value'] not in said: unk[h['value']]+=1
    if unk: av.append(['trades_without_a_code',len(unk),sorted(unk)[:400]])
    tra={}   # the English of a text of ours by the text, and that of the words of a document by (text, 'quotation')
    for f in files('data/translations'):
        kind_='quotation' if os.path.basename(f).startswith('quotes-') else 'ours'
        for x in read_json(f):
            k_=x['es'] if kind_=='ours' else (x['es'],kind_)
            if k_ in tra and tra[k_]['text_en']!=x['en'] and tra[k_]['status']==x.get('status','machine'): stop(f'data/translations: two English texts for "{x["es"][:60]}"')
            if k_ not in tra or x.get('status')=='reviewed': tra[k_]=dict(text_es=x['es'],text_en=x['en'],status=x.get('status','machine'),kind=kind_)
    # an English text of ours that no batch gives comes from data/translations, by the very Spanish text; when the Spanish changes, its old English no longer applies
    def in_english(L,status,*F):
        for o in L:
            for f in F:
                t=tra.get(o.get(f+'_es')) if not o.get(f+'_en') else None
                if t:
                    o[f+'_en']=t['text_en']
                    if status and (t['status']=='machine' or not o.get('translation_status')): o['translation_status']=t['status']
    in_english(pers,1,'summary','life_story'); in_english(ev2,1,'title','description'); in_english(col2,0,'description','life_story'); in_english(inst,0,'note')
    for o,es,en in[(p,p['label'],None) for p in pers]+[(k,k['description_es'],k.get('description_en')) for k in col2]:   # the label in English, and who made it if we know: only the very text of data/translations says it
        x=tra.get(es); x=x if x and x.get('kind')!='quotation' else None; o['label_en']=en or (x['text_en'] if x and x['text_en']!=es else None); o['label_status']=x['status'] if x and x['text_en']==o['label_en'] else None
    # --- hypotheses, searches, objections
    folder=lambda t:[y for f in files('data/'+t) for y in read_json(f)]; hyp=folder('hypotheses'); hev=[]
    for h in hyp:
        if not h.get('rivals') or not h.get('what_would_change_it') or h.get('status') not in('open','weakened','abandoned'): stop(f'hypothesis {h.get("id")}: needs rivals, what_would_change_it and status')
        for x in h.get('evidence') or []:
            t=x.get('target')
            if t and not exists(t) and t not in gone: stop(f'hypothesis {h["id"]} rests on {t}, which does not exist')
            hev.append(dict(hypothesis_id=h['id'],side=x['side'],target_id=t and R(t),text=x.get('text'),fallen=int(bool(t) and (t in gone or t in claims and not claims[t]['standing'] or R(t) in ev_ok and not ev_ok[R(t)]))))
    sea=folder('searches')+[{k:v for k,v in s.items() if k!='batch'} for s in sea_]
    for i,n_ in collections.Counter(s.get('id') for s in sea).items():
        if n_>1: stop(f'search {i}: the identifier is used {n_} times. Give the new one another')
    for s in sea:
        for k in s:
            if k not in {c['name'] for c in D.TABLES['searches']['columns']}|{'period'}: stop(f'search {s.get("id")}: unknown key {k}')
        if s.get('period'): s['date_from'],s['date_to']=parse_date(s['period'])
    known_s={s['id'] for s in sea}; [stop(f'source {i}: found_by names the search {q["found_by"]}, which does not exist') for i,q in srcs.items() if q.get('found_by') and q['found_by'] not in known_s]
    for o in objs:
        if not exists(R(o['about'])) and o['about'] not in gone: stop(f'objection about {o["about"]}, which does not exist')
    [stop(f'correction in {c["batch"]} about the passage {c["about"]}, which does not exist') for c in corr if c['about'][:2]=='T-' and c['about'] not in psg]
    # --- arguments: the reasons that the documents give
    said_in_=collections.defaultdict(list); [said_in_[x['source_id']].append(x['text']) for x in psg.values()]
    known_places_={x['id'] for x in pl['places']}
    corr=list(corr)+WO_.corrections(BASE+'data'); WORK,bad_=WO_.rows(BASE+'data',lambda i:i if i in srcs or i in known_places_ else R(i) if exists(R(i)) else None); [stop(m) for m in bad_]
    # --- one collection of documents: the books of those works go among the sources, and their words among the passages
    new_,home_,wpsg,wloc,bad_=WO_.documents(WORK,srcs,known_ledger); [stop(m) for m in bad_]; srcs.update({x['id']:x for x in new_}); own_={x['source_id'] for x in psg.values()}; carries=DD(list)
    for x in WORK['work_editions']: carries[home_[x['id']]].append(next(w for w in WORK['works'] if w['id']==x['work_id']))
    for i,q in srcs.items(): q['role'],q['role_from']=WO_.role(q,q.pop('_role',None),[w['discourse'] for w in carries.get(i,())])
    tale={i for i,L_ in carries.items() if all(w['truth']=='fiction' for w in L_)}; rests={x['claim_id'] for x in plinks if x.get('claim_id')}; made_up=DD(set); [made_up[x['source_id']].add(norm(x['text'])) for x in wpsg if x['source_id'] in tale]
    # nothing said of real people rests on fiction as if it were fact. A book of fiction can still give a fact outside its works, such as the date in a preface: then those words are copied as a passage of the book
    for i,h in claims.items():
        if h.get('source_id') in tale and h['made_by']=='reader' and i not in rests: stop(f'{h["batch"]}: {i} cites {h["source_id"]}, a book that carries only invented works, and no passage outside them shows it')
    for w_,L_ in(('an event',evs.values()),('group_bases',gbas),('group_consequences',gcon),('group_attributes',gatt)): [stop(f'{o["batch"]}: {w_} cites {o["source_id"]}, a book that carries only invented works, and nothing was copied from it outside them') for o in L_ if o.get('source_id') in tale-own_]
    [stop(f'passage {x["id"]} is given as words of the book {x["source_id"]}, and they are the words of an invented work: "{x["text"][:60]}"') for x in psg.values() if x['source_id'] in tale and any(norm(x['text']) in t for t in made_up[x['source_id']])]
    ARG,argcor,bad_=ARG_.rows(BASE+'data',lambda i:R(i) if R(i) in PP else None,lambda i:i if i in srcs else None,lambda s:geo(s),said_in_); [stop(m) for m in bad_]; known_a={x['id'] for t in list(ARG)[:2] for x in (ARG[t] if isinstance(ARG,dict) else t)}
    # --- sayings: texts broken down into who says what. Never counted with the claims
    char_={x['id'] for x in WORK['characters']}; names_of_={x['id']:x['name'] for x in WORK['characters']}; p_={i:(x['source_id'],x['text']) for i,x in psg.items()}; w_={x['id']:(x['edition_id'],x['text']) for x in WORK['work_passages']}
    SAY,saycor,bad_=SY_.rows(BASE+'data',lambda i:i if i in char_ else R(i) if exists(R(i)) else None,p_,w_,lambda i:i if i in claims else None,dict(SY_.kept(p_,w_,ARG['arguments'],WORK['portrayals']),traits=SY_.traits([dict(claim_id=o.get('claim_id'),event_id=o.get('event_id'),argument_id=o.get('argument_id'),words=o['words']) for o in gatt],WORK['portrayals']),tellers=SY_.tellers([dict(source_id=o.get('source_id'),speaker=o['speaker'],speaker_name=o.get('speaker_name')) for o in gatt],[dict(p,name=names_of_.get(p.get('speaker_id'))) for p in WORK['portrayals']]),work_of={x['id']:x['work_id'] for x in WORK['work_editions']},characters={x['id']:x['work_id'] for x in WORK['characters']},read={x['id']:x.get('read') for x in WORK['works']},sexes={x['id']:x['sex'] for x in pers},portrayals={x['id'] for x in WORK['portrayals']})); [stop(m) for m in bad_]
    wk_={x['id']:x['work_id'] for x in WORK['work_editions']}; apart_={i for t in SAY['saying_texts'] for i in t['passage_ids']+t['work_passage_ids']}
    PASS,bad_=RP_.rows(BASE+'data',{**{i:s for i,(s,_) in p_.items()},**{i:wk_.get(e) for i,(e,_) in w_.items()}},set(srcs)|{x['id'] for x in WORK['works']},apart_); [stop(m) for m in bad_]
    SAMP,bad_=SM_.rows(BASE+'data',srcs); [stop(m) for m in bad_]
    [stop(f'correction in {c["batch"]} about {c["about"]}, and no argument or text has that identifier') for c in corr if ARG_ID.fullmatch(c['about']) and c['about'] not in known_a]; corr=list(corr)+argcor+saycor
    [stop(f'{o["batch"]}: group_bases, group_consequences, group_attributes or basis_readings names {o["argument_id"]}, and no argument has that identifier') for o in gbas+gcon+gatt+brea if o['argument_id'] and o['argument_id'] not in known_a]
    # --- ledger: nothing disappears in silence
    now_={}
    for i,h in claims.items():
        if h['made_by']=='reader': now_[i]=ST_.sha(raw[i][0][1])
    for T in(records,evs,cols): now_.update({i:sha({k:v for k,v in o.items() if k not in('batch','source_id','method','speaker_ref')}) for i,o in T.items()})
    now_.update({i:sha([q['shelfmark'],q['title'],q['type'],q['date'],q['url'],q['pares_id'],q['reuse']]) for i,q in srcs.items()}); now_.update({i:sha({k:x.get(k) for k in PS.CORE}) for i,x in list(disk[0].items())+[(x['id'],x) for x in new['passages']]}); now_.update({'R-'+os.path.basename(p)[:-3]:'-' for p in glob.glob(PS.FROZEN+'*.md')})
    now_.update({'W-'+i[2:]:'-' for i in disk[4]}); now_.update({'O-'+sha([o.get(k) for k in('passage_id',)+PS.PLACE]):'-' for o in list(disk[1])+list(new['locations'])})
    now_.update({'L-'+sha([x.get('claim_id') or x.get('event_id'),x['passage_id'],'supports' if x['relation']=='not_judged' else x['relation']]):'-' for x in plinks if x.get('claim_id')})
    now_.update({x['id']:sha(x) for L_ in [*ARG.values(),*WORK.values(),*[SAY[t] for t in('saying_texts','sayings','stances','interpretations','question_replies','voices','profiles','judgements','phrase_groups')]] for x in L_})   # not the statements: their identifiers are made from what they say, so a corrected one is another
    for i in list(known_ledger):
        if i in now_:
            if i[0]=='T' and known_ledger[i] not in('0',now_[i]): stop(f'passage {i} has been changed: passages are never edited (a better reading is another passage; a reader\'s decision goes in passages/words-by)')
        elif i[0]=='F':
            if i not in gone: left[i].append(('source',None)); gone[i]=dict(id=None,reason='No batch in force cites it',decided_on=None)
        elif i[:2]=='L-': av.append(['link_to_passage_gone',i])
        elif i[:2]=='W-': stop(f'T-{i[2:]} was withdrawn, and the line that says so has gone from data/passages/withdrawn: bring it back, or the bad passage returns')
        elif i[:2]=='O-': stop(f'a location of a passage has been changed or deleted ({i}): rows are only added to data/passages/locations')
        elif i not in gone: stop(f'{i} has disappeared'+(': a frozen report is missing' if i[0]=='R' else ': bring it back, or enter a decision withdraw that names it and says why'))
    halt()
    changed=sorted(i for i,h in now_.items() if known_ledger.get(i,h) not in(h,'0'))
    if changed: av.append(['content_changed_since_last_build',changed])
    rel=read_json(BASE+'schema/release.json')
    sp=lambda e:PP[e]['label'] if e in PP else next((c['description_es'] for c in col2 if c['id']==e),e)
    for e in ev2: e['speaker_name']=sp(e['_sp']) if e['_sp'] and ID.fullmatch(str(e['_sp'])) else e['_sp']
    lit=collections.Counter(h['place_text'] for h in claims.values() if h.get('place_text')); lit.update(c['place'] for c in cols.values() if c.get('place')); lit.update(x['place_text'] for x in preads)
    def called_(v):   # the institution that a field names: by its identifier, or by one of its names, letter by letter without accents or a first article
        q=norm(v or ''); return v if v in inst_ else iname.get(q) or iname.get(re.sub('^(la|el|los|las) ','',q))
    imen=[]
    for f_,L_,k_,i_ in(('speaker',claims.values(),'speaker',None),('decided_by',claims.values(),'decided_by',None),('effect_agent',imp,'agent',None)):
        for h in L_:
            v=(h.get('speaker_id') or h.get('speaker_name')) if f_=='speaker' else h.get(k_); j=called_(v) if v else None
            if j: imen.append(dict(institution_id=j,field=f_,record_id=str(h['id']),words=None if v==j else v))
    del WORK['work_passages']; WORK['work_editions']=[dict(x,source_id=home_[x['id']]) for x in WORK['work_editions']]; SAY['saying_texts']=[dict(t,source_id=t['source_id'] or home_[t['edition_id']]) for t in SAY['saying_texts']]
    ROWS=dict(entities=[dict(id=p['id'],kind='person',label=p['label']) for p in pers]+[dict(id=e['id'],kind='event',label=e['title_es']) for e in ev2]+[dict(id=c['id'],kind='collective',label=c['description_es']) for c in col2],
     actors=actors_(pers,col2,inst),**ARG,**WORK,**SAY,**PASS,**SAMP,lives=lives,life_persons=lpers,life_clashes=lcl,records=[dict(f,id=i,person_id=pmap[i]) for i,f in records.items()],names=[dict(x,actor_id=x['person_id']) for x in names]+[dict(actor_id=x['collective_id'],wording=x['name'],type='in_our_records',source_basis='not_recorded',doubtful=0,search_key=x['search_key'],loose_key=loose(x['name']),batch=x['batch']) for x in inames],events=ev2,
     versions=[dict(o,id=i,entity_id=emap[i],speaker_name=o.get('speaker_id'),status=o.get('status','current')) for i,o in evs.items()]+[dict(o,id=i,entity_id=cmap[i],title_es=o['description_es'],description_es=None,speaker_name=o.get('speaker_id'),status=o.get('status','current')) for i,o in cols.items()],
     event_groups=[dict(event_id=e,group_code=g,basis=b,named_by=en_[e,g]) for (e,g),b in eg.items()],event_impacts=imp,claims=list(claims.values()),claim_links=[dict(claim_id=a,relation=k,other_id=b) for a,k,b in clinks if a in claims],place_readings=preads,
     money=money,measures=meas,claim_codes=codes,claim_trades=trd,translations=list(tra.values()),offences=offs,outcomes=outs,penalties=pens,harms=harms,sources=list(srcs.values()),source_remarks=remarks,source_read_in=[dict(source_id=i,read_in_source_id=y,batch=l) for (i,y),l in rdin.items()],primary_sources=prim,rules_invoked=ruls,place_names=plnm,place_relations=plrl,institution_relations=irel,institution_powers=ipow,institution_acts=iact,institution_mentions=imen,source_makers=smak,group_bases=gbas,group_consequences=gcon,group_attributes=gatt,basis_readings=brea,passages=list(psg.values())+wpsg,passage_locations=locs+wloc,passage_checks=checks,readings=readings,passage_links=plinks,unverified_quotes=unver,support_gaps=gaps,
     withdrawn=[dict(id=i,kind='reading' if i[1]!='-' else left[i][0][0] if left.get(i) else {'P':'person','E':'event','C':'collective','H':'claim','F':'source','T':'passage'}[i[0]],reason=x['reason'],by_decision=x['id'],withdrawn_on=x['decided_on']) for i,x in gone.items()]+[dict(id=i,kind='passage',code=x['code'],reason=x['reason'],text=disk[0][i]['text'],withdrawn_on=x['withdrawn_on']) for i,x in wd.items() if i not in gone],
     groups=[dict(g,code=k) for k,g in V.GROUPS.items()],vocabulary=[dict(vocabulary=v,code=c,label_en=x[0],label_es=x[1],definition_en=x[2],family=V.FAMILY.get(v,{}).get(c)) for v,L_ in V.VOCAB.items() for c,x in L_.items()],places=pl['places'],place_wordings=[dict(wording=k,n=n,place_id=geo(k),confidence=entry(k).get('confidence'),reason=entry(k).get('reason') or (pl.get('not_located') or {}).get(k)) for k,n in lit.items()],
     corrections=corr,novelty=nov,discarded=disc,searches=sea,leads=leads,hypotheses=hyp,hypothesis_evidence=hev,objections=objs,batches=[{k:v for k,v in batches[l].items() if k in('batch','study','created_on','created_by','model','reports','notes')} for l in names_],
     decisions=[dict({k:x.get(k) for k in('id','type','decided_on','author','probability','reason')},data=x,in_force=int(not any(x is y for y in cut_) and x['id'] not in blocked)) for x in all_dec+auto],meta=[dict(key=k,value=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)) for k,v in rel.items()]+[dict(key='schema',value='3'),dict(key='fingerprint',value=sha(now_))])
    for t,L in ROWS.items():   # our own English says places as the map does ("Seville"); the words of documents and the lists of codes stay as they are
        for k in [c['name'] for c in D.TABLES[t]['columns'] if c['name'].endswith('_en') and c['name']!='words_en' and t not in('places','groups','vocabulary')]:
            for f in L:
                if f.get(k) and f.get('kind')!='quotation': f[k]=PN.names(f[k])
    ROWS['page_numbers']=PG.rows(ROWS)
    srt=lambda t:lambda f:json.dumps([f.get(c['name']) for c in D.TABLES[t]['columns']],ensure_ascii=False,default=str)
    ROWS={t:sorted(L,key=srt(t)) if t not in('vocabulary','groups') else L for t,L in ROWS.items()}   # the same data give the same file
    left_out=sorted(k for k in lit if not geo(k)); return ROWS,new,now_,sorted({c for m in(mp,me,mc) for c in m}),left_out
def actors_(pers,col2,inst):
    """People, collectives and institutions, as the rows of one table"""
    of={o['collective_id']:o for o in inst}; L=[dict(p,kind='person',form=V.form('person')) for p in pers]
    for k in col2:
        o=of.get(k['id']); L.append(dict({a:b for a,b in k.items() if a not in('description_es','description_en')},kind='collective',label=k['description_es'],form=V.form('collective',k.get('type'),o)))
        if o: L[-1].update(institution_kind=o['kind'],institution_unit=o['unit'],institution_note_es=o.get('note') or o.get('note_es'),institution_note_en=o.get('note_en'),institution_batch=o['batch'])
    return L
def as_l(v): return v if isinstance(v,list) else [v] if v else []
# ================================================================ writing
def database(ROWS):
    """SQLite with types, codes and links checked. -> temporary file, rows as written"""
    fd,tmp=tempfile.mkstemp('.sqlite'); os.close(fd); db=sqlite3.connect(tmp); cx=db.cursor(); assert set(ROWS)==set(D.TABLES),set(ROWS)^set(D.TABLES)
    cell=lambda v:None if v in('',[],{}) else json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v; OUT={}
    for t,d in D.TABLES.items():
        cs=d['columns']; cx.execute(D.create(t,V.VOCAB)); rows=[]
        for f in ROWS[t]:
            r=[cell(f.get(c['name'])) for c in cs]
            r=[json.dumps([x],ensure_ascii=False) if c['type']=='J' and isinstance(x,str) and x[:1] not in '[{"' else x for c,x in zip(cs,r)]   # a batch may give a single reason as a word ("grounds": "document"); the table keeps lists
            for j,c in enumerate(cs):
                if r[j] is None and c['required'] and D.applies(c,f):
                    if c['type']=='J': r[j]='{}'
                    else: raise Stop(f'table {t}: "{c["name"]}" is required and empty in {f.get("id") or str(f)[:200]}')
            rows.append(r)
        try: cx.executemany(f'INSERT INTO "{t}" VALUES ('+','.join('?'*len(cs))+')',rows)
        except sqlite3.Error as x:
            cx.execute(f'DELETE FROM "{t}"')   # the rows before the bad one are already in: without this the first of them is blamed
            for r in rows:
                try: cx.execute(f'INSERT INTO "{t}" VALUES ('+','.join('?'*len(cs))+')',r)
                except sqlite3.IntegrityError as y:
                    raise Stop(f'table {t}: {y}: {str(r)[:300]}')
            raise Stop(f'table {t}: {x}')
        OUT[t]=rows
    for n,i in enumerate(D.INDEXES): cx.execute(f'CREATE INDEX ix{n+1} ON {i}')
    cx.execute('ANALYZE')   # before the views are saved: without it the slowest take minutes
    for v,(_,s) in D.VIEWS.items():
        cx.execute(f'CREATE VIEW {v} AS {s}')
        if v in D.SAVED:
            t,ix=D.SAVED[v]; cols=[c[0] for c in cx.execute(f'SELECT * FROM {v} LIMIT 0').description]; cx.execute(f'CREATE TABLE {t} AS SELECT * FROM {v} ORDER BY '+','.join(str(n+1) for n in range(len(cols))))
            for n,k in enumerate(ix): cx.execute(f'CREATE INDEX ix_{t}{n+1} ON {t}({k})')
            cx.execute(f'DROP VIEW {v}'); cx.execute(f'CREATE VIEW {v} AS SELECT * FROM {t}')   # whoever asks the view gets the saved rows, at once
    cx.execute('ANALYZE')
    db.commit(); assert cx.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    fk=cx.execute('PRAGMA foreign_key_check').fetchall()
    if fk: raise Stop(f'broken links: {collections.Counter((x[0],x[2]) for x in fk)} {fk[:5]}')
    for t,f,k in D.OF_ONE_KIND:   # both kinds are in actors now: where only people may stand, or only collectives, the join alone no longer says so
        x=cx.execute(f'SELECT x."{f}",COUNT(*) FROM {t} x JOIN actors a ON a.id=x."{f}" WHERE a.kind<>?',(k,)).fetchone()
        if x[1]: raise Stop(f'{t}.{f} is only for a {k}, and {x[1]} rows point to the other kind: {x[0]}')
    db.close(); return tmp,OUT
def graph(ROWS,folder):
    """Nodes and edges. PRIVATE: it carries names. An edge without its basis, status and speaker would pass a guess for a fact. Refuted ties and possibly_same do not go."""
    os.makedirs(folder,exist_ok=True)
    with open(folder+'nodes.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['id','kind','label','level','date_from','date_to'])
        for t,k,l,a,b in(('actors','person','label','active_from','active_to'),('events','event','title_es','date_from','date_to'),('actors','collective','label','date_from','date_to')): w.writerows([x['id'],k,x[l],x.get('level'),x.get(a),x.get(b)] for x in ROWS[t] if t=='events' or x['kind']==k)
    keep=['predicate','value','term','tie_kind','basis','probability','modality','stance','status','speaker','speaker_id','date_text','date_from','date_to','source_id','page','id']
    for f_,test in(('edges.csv',lambda h:h['predicate']!='possibly_same'),('possible_identities.csv',lambda h:h['predicate']=='possibly_same')):
        with open(folder+f_,'w',newline='',encoding='utf-8') as f:
            w=csv.writer(f); w.writerow(['from','to']+keep); w.writerows([h['subject'],h['object']]+[h.get(k) for k in keep] for h in ROWS['claims'] if h.get('object') and h['object']!=h['subject'] and h['standing'] and h.get('stance')!='denies' and test(h))
def write(ROWS,OUT,tmp):
    G=BASE+'generated/'; [os.makedirs(G+x,exist_ok=True) for x in('tables','graph','evidence')]
    shutil.copy(tmp,G+'marginalia.sqlite.tmp'); os.replace(G+'marginalia.sqlite.tmp',G+'marginalia.sqlite')
    for x in('tables','evidence'):
        for f in glob.glob(G+x+'/*.jsonl'):
            if os.path.basename(f)[:-6] not in D.TABLES: os.remove(f)
    for t,rows in OUT.items():
        cs=D.TABLES[t]['columns']; s=''.join(json.dumps({c['name']:json.loads(x) if c['type']=='J' else x for c,x in zip(cs,r) if x not in(None,'')},ensure_ascii=False)+'\n' for r in rows)
        for x in['tables']+(['evidence'] if D.LAYER[t] in(1,2) else []):
            with open(G+f'{x}/{t}.jsonl','w',encoding='utf-8') as f: f.write(s)
    with open(G+'evidence/README.md','w') as f: f.write('# Evidence\n\nThe documents and the words copied from them, with nothing of ours: no summaries, scores or joined persons. The meaning of each field is in `schema/data-dictionary.md`.\n\nThe public copy is made by `tools/export_public.py`.\n')
    graph(ROWS,G+'graph/')
def lock():
    p=BASE+'data/.lock'; os.makedirs(BASE+'data',exist_ok=True)
    try: fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY); os.write(fd,datetime.datetime.now().isoformat().encode()); os.close(fd)
    except FileExistsError: raise Stop(f'another build is working since {open(p).read()} (data/.lock). If you are sure that it died, delete that file')
    return p
def one_english():
    """before the long work: a Spanish text with two English ones stops the build, so say it in the first seconds"""
    T={}; bad=[]
    for f in files('data/translations'):
        kind='quotation' if os.path.basename(f).startswith('quotes-') else 'ours'
        for x in read_json(f):
            k=(x['es'],kind,x.get('status','machine'))
            if T.setdefault(k,x['en'])!=x['en']: bad.append(x['es'])
    return bad
def main(args):
    two=one_english()
    if two: print('NOTHING WAS CHANGED: two English texts for',len(two),'texts in data/translations:'); [print('  ',t[:80]) for t in two[:20]]; return 1
    today=datetime.date.today().isoformat(); now=datetime.datetime.now().isoformat(timespec='seconds'); av=[]; L=BASE+'data/batches/'; [os.makedirs(BASE+x,exist_ok=True) for x in('data/batches','data/decisions','data/ledger','audit','incoming')]
    dry='--check' in args; lk=None if dry else lock(); tmp=None
    try:
        batches={}; 
        for p in files('data/batches'): d=read_json(p); batches[os.path.basename(p)[:-5]]=d
        led,pub=ledger(); ids_of=lambda d:{o['id'] for z in('sources',)+tuple(IDS.values()) for o in (d.get(z) or {}).values() if o.get('id')}|{h['id'] for h in d.get('claims') or [] if h.get('id')}
        enter={}; refused=0; known=set(led).union(*[ids_of(d) for d in batches.values()] or [set()])
        rs=BASE+'data/ledger/reserved.txt'   # identifiers already given to batches that still wait in incoming/
        if os.path.exists(rs): known|=set(open(rs).read().split())
        if '--incorporate' in args:
            _,dec=load_decisions(lambda m:None); wd={i for x in dec if x['type']=='withdraw' for i in x.get('targets') or []}
            by_shelf={}; by_content={}
            for l in sorted(batches):
                d=batches[l]; [by_shelf.setdefault(source_key(o),o['id']) for o in (d.get('sources') or {}).values() if o.get('id')]; r,s=ST_.refs(d),ST_.sources(d); [by_content.setdefault(sha(ST_.content(h,r,s)),h['id']) for h in d.get('claims') or [] if h.get('id')]
            taken=set(known)
            for p in files('incoming'):
                n=os.path.basename(p)[:-5]
                try:
                    d=read_json(p); E=validate(d,p,known,new=True)[0]; away=[x for x in E if 'report does not exist' in x]
                    if away and '--without-reports' in args: E=[x for x in E if x not in away]; av.append(['entered_while_a_report_was_not_here',n,[x.split('does not exist ')[-1] for x in away]])   # its quotations wait in unverified_quotes, and a later build with the report finds them
                    given_={o['id'] for z in('sources',)+tuple(IDS.values()) for o in (d.get(z) or {}).values() if isinstance(o,dict) and o.get('id')}|{h['id'] for h in d.get('claims') or [] if isinstance(h,dict) and h.get('id')}
                    if not E and given_-known: r=ST_.refs(d); given_-={hid('H','block',r(h['subject']),h['predicate'],n_) for h in d.get('claims') or [] if h.get('id') for n_ in(0,1,h.get('value'))}   # a claim of the builder, written out to keep what it said
                    if not E and given_-known: E=[f'identifiers that nobody gave: {sorted(given_-known)[:4]}. Leave "id" out of what is new']
                    if not E: st=ST_.stamp(d,taken,by_shelf,by_content)
                    if not E and n in batches:
                        lost=sorted(i for i in ids_of(batches[n])-ids_of(d)-wd if i[0]!='F')
                        if lost: E=[f'it replaces {n} and loses {len(lost)} records or claims: {lost[:6]}. Keep them, or enter a decision withdraw that names them and says why']
                except Exception as x: E=['unreadable: '+str(x)]
                if E: print('REFUSED',n,f'({len(E)} errors)'); [print('   ',x) for x in E[:8]]; refused+=1
                else: enter[n]=d
            batches.update(enter)
        allids=set(known).union(*[ids_of(d) for d in batches.values()] or [set()])
        for n in sorted(batches):
            E=[x for x in validate(batches[n],n+'.json',allids)[0]]; miss=[x for x in E if 'report does not exist' in x]; E=[x for x in E if x not in miss]
            if miss: av.append(['report_missing',n,miss])   # moving a report must not stop the database
            if E: raise Stop(f'batch {n} is not valid:\n  '+'\n  '.join(E[:8]))
        ROWS,new,now_,public,not_located=compute(batches,today,led,pub,av)
        tmp,OUT=database(ROWS)
        if not dry:   # everything worked: only now is anything written
            for n,d in enter.items():
                if os.path.exists(L+n+'.json'): os.makedirs(BASE+'audit/previous',exist_ok=True); shutil.copy(L+n+'.json',BASE+f'audit/previous/{re.sub(chr(92)+"D","",now)}-{n}.json')
                write_json(L+n+'.json',d); os.remove(BASE+f'incoming/{n}.json'); print('enters',n)
            PS.save(new,now)
            with open(LED+'ids.txt','a') as f: f.write(('\n' if os.path.exists(LED+'ids.txt') and not open(LED+'ids.txt').read().endswith('\n') and os.path.getsize(LED+'ids.txt') else '')+''.join(f'{i} {h} {today}\n' for i,h in sorted(now_.items()) if led.get(i)!=h))
            with open(LED+'public.txt','a') as f: s=set(pub); f.write(''.join(i+'\n' for i in public if i not in s))
            write(ROWS,OUT,tmp)
            dist=lambda q,X:dict(collections.Counter(str(x.get(q)) for x in X).most_common()); pers=[p for p in ROWS['actors'] if p['kind']=='person']
            aud=dict(built=now,rows={t:len(r) for t,r in OUT.items()},anonymous=sum(not p['name'] for p in pers),person_level=dist('level',pers),verification=dist('verification',pers),claim_status=dist('status',ROWS['claims']),undermined=dist('undermined',ROWS['claims']),evidence=dist('evidence',ROWS['claims']),unverified=dist('why',ROWS['unverified_quotes']),event_types=dist('type',ROWS['events']),places_not_located=not_located,warning_types=dict(collections.Counter(a[0] for a in av)),warnings=av)
            write_json(BASE+'audit/last.json',aud)
        print(json.dumps(dict(rows={t:len(r) for t,r in OUT.items()},warnings=dict(collections.Counter(a[0] for a in av))),ensure_ascii=False,indent=1))
        for a in av:
            if a[0] in('content_changed_since_last_build','look_again_after_unjoining','text_no_longer_applies','link_to_passage_gone'): print(json.dumps(a,ensure_ascii=False)[:600])
        if '--records' in args: x=args[args.index('--records')+1]; print(x,'has the records',[r['id'] for r in ROWS['records'] if r['person_id']==next((q['person_id'] for q in ROWS['records'] if q['id']==x),None)])
        if refused: print(f'{refused} batch(es) of incoming/ were REFUSED and wait there; the rest entered'); return 2
        return 0
    finally:
        if lk: os.remove(lk)
        if tmp: os.remove(tmp)
if __name__=='__main__':
    try: sys.exit(main(sys.argv[1:]))
    except Stop as x: print('NOTHING WAS CHANGED. The build stopped:\n'+str(x),file=sys.stderr); sys.exit(1)
