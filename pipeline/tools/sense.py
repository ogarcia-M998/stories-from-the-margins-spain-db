"""Mistakes of sense: entries that are well formed and cannot be true, or hardly. validate.py calls sense(). Nearly all are warnings,
because the past holds stranger things than a rule foresees (the dead were tried, and an acquitted man could be fined)."""
import re,collections,math,os,unicodedata
from lib import *; import vocabulary as V,limits as LM
AFTER={'resides_in','vecino_of','was_in','occupation','age','marriage','stays_in','signature'}
SERVES={'galleys':'(?:year|month|day|life)','flogging':'(?:lash|stroke)','fine':'(?!lash|year|month|day)','prison':'(?:year|month|day|life)','banishment':'(?:year|month|day|life|league)','presidio':'(?:year|month|day|life)'}
def rng(s):
    try: return parse_date(s)
    except Exception: return None,None
_GEO={}
def geo(s):
    """-> the place of the gazetteer that a wording goes to, or None"""
    if not _GEO and os.path.exists(BASE+'data/places.json'):
        z=read_json(BASE+'data/places.json'); by={x['id']:x for x in z['places']}
        for k,v in z['wordings'].items():
            v=v if isinstance(v,dict) else {'id':v}
            if v.get('id') in by: _GEO[norm(k)]=by[v['id']]
    return _GEO.get(norm(str(s or '')))
def km(p,q):
    if None in(p.get('lat'),q.get('lat')): return 0
    a,b,c,d=(math.radians(float(x)) for x in(p['lat'],p['lon'],q['lat'],q['lon'])); return 12742*math.asin(math.sqrt(math.sin((c-a)/2)**2+math.cos(a)*math.cos(c)*math.sin((d-b)/2)**2))
def limits(e,a,P,X,F,J,L,w,born):
    """Outside the table of tools/limits.py, or impossible inside one life"""
    yr=lambda s,last=0:int((rng(s)[last] or rng(s)[1-last])[:4]) if s and any(rng(s)) else None
    def when(h): o=X.get(h.get('object')) or X.get(h['subject']) or {}; return h.get('date') or o.get('date')
    def out(t,lim,where,what):
        x,y=yr(t),yr(t,1)
        if y and lim[0] and y<lim[0]: a(where,f'{what} in {y}: we know of none before {lim[0]}. Wrong date, wrong code, or a find that deserves a note?')
        if x and lim[1] and x>lim[1]: a(where,f'{what} in {x}: we know of none after {lim[1]}. Wrong date, wrong code, or somebody speaking of the past?')
    for h in L:
        t=when(h); q=h['predicate']; g=h.get('value')
        if q=='group' and h.get('stance','affirms')=='affirms':
            if g in LM.GROUP_YEARS: out(t,LM.GROUP_YEARS[g],w(h),g)
            if g=='LEG.ENSLAVED' and yr(t) and yr(t)>LM.SLAVERY_IN_SPAIN:
                z=geo(h.get('place') or (X.get(h.get('said_in')) or {}).get('place'))
                if not z or z.get('country')=='España': a(w(h),f'enslaved in {yr(t)}: slavery had ended in Spain (not yet in Cuba or Puerto Rico)')
        z_=geo(h.get('place') or (X.get(h.get('said_in')) or {}).get('place')) or {}
        if h.get('speaker') in LM.SPEAKER_YEARS and z_.get('country','España') in LM.INQUISITION_COUNTRIES: out(h.get('date_said') or t,LM.SPEAKER_YEARS[h['speaker']],w(h),'speaker '+h['speaker'])
        for x in h.get('offences') or []:
            if isinstance(x,dict):
                if x.get('code') in LM.OFFENCE_YEARS: out(t,LM.OFFENCE_YEARS[x['code']],w(h),'the charge '+x['code'])
                if x.get('code') in LM.MEN_ONLY_OFFENCES and (P.get(h['subject']) or {}).get('sex')=='female' and h.get('value')!='victim': a(w(h),f'a woman charged with {x["code"]}: it is the act of a confessor. Was she the one solicited?')
        for x in h.get('penalties') or []:
            if isinstance(x,dict) and x.get('kind') in LM.MEN_ONLY_PENALTIES and (P.get(h['subject']) or {}).get('sex')=='female': a(w(h),f'a woman sent to {x["kind"]}: the sentence was for men. Is it the right person, or was it changed for the house of correction ("galera de mujeres" is prison)?')
            if isinstance(x,dict) and x.get('kind')=='flogging' and x.get('amount'):
                try: n=parse_measure(x['amount'])[1] or 0
                except Exception: n=0
                if n>LM.LASHES: a(w(h),f'{x["amount"]}: more than any sentence known to us')
        for k in('place','value') if q in('was_in','resides_in','vecino_of','native_of') else ('place',):
            z=geo(h.get(k)) or {}
            if z.get('country') in LM.AMERICA: out(t,(LM.FIRST_IN_AMERICA,None),w(h),'somebody in '+z['name'])
            if z.get('country')=='Filipinas': out(t,(LM.FIRST_IN_PHILIPPINES,None),w(h),'somebody in '+z['name'])
        if h['subject'] in born and yr(t):
            age=yr(t)-int(born[h['subject']][0][:4])
            if q=='takes_part_in' and g=='convicted' and age<LM.AGE_CONVICTED: a(w(h),f'convicted at about {age} years old?')
        if q in('father_of','mother_of') and h['subject'] in born and h.get('object') in born:
            age=int(born[h['object']][1][:4])-int(born[h['subject']][0][:4])
            if 0<=age<(LM.AGE_MOTHER if q=='mother_of' else LM.AGE_FATHER) and h.get('tie_kind','birth')=='birth': a(w(h),f'a parent at about {age} years old?')
    for k,o in X.items():
        ty=(F.get(o.get('source')) or {}).get('type'); z=geo(o.get('place')) or {}
        if o.get('speaker') in LM.SPEAKER_YEARS and z.get('country','España') in LM.INQUISITION_COUNTRIES: out(o.get('date'),LM.SPEAKER_YEARS[o['speaker']],'events.'+k,'speaker '+o['speaker'])
        if re.search(r'(?i)\b(?:la|santa) inquisici[oó]n\b',str(o.get('title_es'))) and o.get('type')=='PROSECUTION': out(o.get('date'),(1232,1834),'events.'+k,'a trial by the Inquisition')
        if re.search(r'(?i)inquisici[oó]n de (?:valladolid|sevilla|c[oó]rdoba|toledo|cuenca|llerena|granada|murcia|logroño|santiago)',str(o.get('title_es'))): out(o.get('date'),LM.SPEAKER_YEARS['inquisition'],'events.'+k,'a tribunal of the Inquisition of Castile')
        if z.get('country') in LM.AMERICA: out(o.get('date'),(LM.FIRST_IN_AMERICA,None),'events.'+k,'an event in '+z['name'])
    for k,o in F.items():
        if o.get('type') in LM.SOURCE_YEARS and o.get('date'): out(o['date'],LM.SOURCE_YEARS[o['type']],'sources.'+k,'a source of type '+o['type'])
    par=collections.defaultdict(set); wed=collections.defaultdict(set)
    for h in L:
        if h['predicate'] in('father_of','mother_of'): par[h.get('object')].add(h['subject'])
        if h['predicate'] in('spouse_of','partner_of'): wed[h['subject']].add(h.get('object')); wed[h.get('object')].add(h['subject'])
    for k,s in par.items():
        for x in s&wed.get(k,set()): a('persons.'+str(k),f'{x} is both parent and spouse of the same person: two people with one name?')
    # the end of a life: death, burial, or a sentence of death carried out
    end={}
    for h in L:
        t=when(h) if h['predicate']=='takes_part_in' else h.get('date'); x=rng(t)[1] if t else None
        if x and (h['predicate'] in('death','burial') or any(isinstance(y,dict) and y.get('kind') in('death','execution') and y.get('state')=='carried_out' for y in h.get('penalties') or []) or any(isinstance(y,dict) and y.get('code')=='executed' for y in h.get('outcomes') or [])): end.setdefault(h['subject'],[]).append((x,h))
    for k,E_ in end.items():
        x,h0=min(E_,key=lambda t:t[0])
        for h in L:
            if h['subject']!=k or h is h0 or not h.get('date') or h.get('presence')=='not_there': continue
            y=rng(h['date'])[0]
            if y and y>x and not(h['predicate'] in('death','burial') and y[:4]==x[:4]) and (h['predicate'] in LM.PRESENT|{'occupation','stays_in','age','testimony'}): a(w(h),f'in {y[:4]}, after {h0["predicate"] if h0["predicate"]!="takes_part_in" else "being executed"} in {x[:4]}: another person, or a sentence that was not carried out?')
    # two exact days, two far places
    S=collections.defaultdict(set)
    for h in L:
        z=geo(h.get('place') or (h.get('value') if h['predicate'] in('was_in','resides_in') else None)); t=str(h.get('date') or '')
        if h['predicate'] in LM.PRESENT and h.get('presence') not in {'barred_from','sent_to','bound_for','sought_in','not_there'} and z and re.fullmatch(r'\d{4}-\d\d-\d\d',t) and t<'1850': S[h['subject']].add((t,z['id'],z['name'],z.get('lat'),z.get('lon')))
    import datetime
    for k,s in S.items():
        s=sorted(s,key=str)
        for x,y in zip(s,s[1:]):
            n=km(dict(lat=x[3],lon=x[4]),dict(lat=y[3],lon=y[4])); g=(datetime.date.fromisoformat(y[0])-datetime.date.fromisoformat(x[0])).days
            if n>200 and n>LM.KM_A_DAY*(g+1): a('persons.'+str(k),f'in {x[2]} on {x[0]} and in {y[2]} on {y[0]}, {round(n)} km apart: two people, or a wrong date?')
    # one figure against another of the same speaker
    N=collections.defaultdict(dict)
    for h in L:
        for m in h.get('measures') or []:
            if isinstance(m,dict) and m.get('aspect') and m.get('amount') and not m.get('of_sex'):
                try: r=parse_measure(m['amount'])
                except Exception: continue
                N[h.get('object') if h['predicate']=='takes_part_in' else h['subject'],h.get('speaker'),h.get('source')].setdefault(m['aspect'],(r[0] or r[1],r[1] or r[0]))
    for (k,_,_),z in N.items():
        for less,more in(('executed','tried'),('executed','sentenced_to_death'),('convicted','tried'),('sentenced_to_death','convicted'),('died','affected')):
            if less in z and more in z and z[less][0] and z[more][1] and z[less][0]>z[more][1]: a(str(k),f'{less} {z[less][0]:g} and {more} {z[more][1]:g}: one of the two is wrong, or they count different things')
def general(e,a,P,X,F,J,L,w,born,dead):
    """What cannot be true of anybody, or goes against the entry's own words. Numbers and words are in tools/limits.py"""
    first=lambda t:(rng(t)[0] or '') if t else ''; last=lambda t:(rng(t)[1] or '') if t else ''; year=lambda s:int(s[:4])
    ev=lambda h:X.get(h.get('object')) or {}
    def when(h): return h.get('date') or (ev(h).get('date') if h['predicate']=='takes_part_in' else None)
    ties=collections.defaultdict(set); ends=collections.defaultdict(list); roles=collections.defaultdict(set); died=collections.defaultdict(list); births=collections.defaultdict(list)
    for h in L:
        k,q,o,v=h['subject'],h['predicate'],h.get('object'),h.get('value'); t=when(h); f,z=first(t),last(t)
        # --- age at any act
        if k in born and z and q not in('birth','baptism','native_of','death','burial','father_of','mother_of','sibling_of','property') and not(q=='takes_part_in' and v in('mentioned','affected','beneficiary')):
            n=year(z)-int(born[k][0][:4]); m=year(f or z)-int(born[k][1][:4]) if born[k][1] else n
            if m>LM.OLDEST: a(w(h),f'at {m} years old? Another person with the same name, or a wrong date')
            elif q=='takes_part_in' and v in LM.AGE_ROLE and 0<=n<LM.AGE_ROLE[v]: a(w(h),f'{v} at about {n} years old?')
            elif q=='stays_in' and v in LM.AGE_STAY and 0<=n<LM.AGE_STAY[v]: a(w(h),f'{v} at about {n} years old?')
        # --- after a death
        if q in('spouse_of','partner_of') and f:
            for x in(k,o):
                if x in dead and dead[x][1] and f>dead[x][1]: a(w(h),f'dated {f[:4]}, and {x} died in {dead[x][1][:4]}')
        if q in('father_of','mother_of') and k in dead and dead[k][1] and o in born and int(born[o][0][:4])-year(dead[k][1])>(1 if q=='father_of' else 0): a(w(h),f'born in {born[o][0][:4]}, when this parent had died in {dead[k][1][:4]}')
        if q=='mother_of' and k in born and o in born and int(born[o][0][:4])-int(born[k][1][:4])>LM.OLDEST_MOTHER: a(w(h),f'a mother at {int(born[o][0][:4])-int(born[k][1][:4])}?')
        if q in('testimony','called') and h.get('speaker')=='self' and k in dead and dead[k][1] and f and f>dead[k][1]: a(w(h),'speaks after having died')
        # --- saying, happening and writing
        if h.get('date_said') and f and last(h['date_said']) and last(h['date_said'])<f and h.get('modality') not in('ordered','threatened','asked','deduced') and h.get('presence') not in('bound_for','sent_to'): a(w(h),f'said in {h["date_said"]}, before it happened ({t})')
        s=F.get(h.get('source')) or {}
        if s.get('type') in LM.OLD_PAPERS and s.get('date') and f and last(s['date']) and year(f)-year(last(s['date']))>LM.LATE: a(w(h),f'of {f[:4]}, taken from a paper of {s["date"]}: a paper does not tell what came after it. Wrong date or wrong source?')
        # --- against the entry's own quotation
        c=norm(str(h.get('quote') or ''))
        if c:
            Y={int(y) for y in re.findall(r'\b(1[2-9]\d\d)\b',c)}
            if Y and h.get('date') and re.fullmatch(r'\d{4}(?:-\d\d){0,2}',str(h['date'])) and q not in('age','native_of') and all(abs(y-int(h['date'][:4]))>1 for y in Y) and not h.get('date_said'): a(w(h),f'dated {h["date"]}, and the quotation says {", ".join(map(str,sorted(Y)))}')
            if q in('native_of','vecino_of','resides_in','occupation','age') and P.get(k,{}).get('name'):
                me=set(norm(P[k]['name']).split()); hit=[x for x,p in P.items() if x!=k and p.get('name') and len(p['name'].split())>1 and f' {norm(p["name"])} ' in f' {c} ' and not me&set(norm(p['name']).split())]
                if hit and not me&set(c.split()): a(w(h),f'the quotation names {hit[0]} and not {k}: of whom is it said?')
        # --- our words, or today's, in a period mouth
        if h.get('speaker') not in V.MODERN and h.get('speaker') not in(None,'not_recorded') and (f or '1')<'1850':
            m=re.search(LM.MODERN_WORDS,norm(' '.join(str(h.get(x) or '') for x in('term','term_unconfirmed'))))
            if m: a(w(h),f'"{m[0]}" is a word of our time: nobody said it in {f[:4] or "that period"}. If it is ours, speaker researcher; the paper\'s own word goes in term')
        # --- sums and punishments nobody could pay or serve
        for x in h.get('money') or []:
            if not isinstance(x,dict) or not x.get('amount'): continue
            try: r=parse_measure(x['amount'])
            except ValueError: continue
            n=max(y or 0 for y in r[:2])
            if r[2] in LM.UNIT_YEARS and f and year(f)<LM.UNIT_YEARS[r[2]]: a(w(h),f'{x["amount"]} in {f[:4]}: that coin did not exist yet')
            if (x.get('per') in('day','week') or x.get('kind')=='wage') and n>LM.WAGE.get(r[2],1e9): a(w(h),f'{x["amount"]} as a wage?')
            if x.get('counterpart') and x['counterpart']==k: a(w(h),'pays himself or herself: who is the other side?')
        if q=='property' and o==k: a(w(h),'the owner and what is owned are the same person')
        for x in h.get('penalties') or []:
            if not isinstance(x,dict) or not x.get('amount'): continue
            try: r=parse_measure(x['amount'])
            except ValueError: continue
            if r[2]=='year' and max(y or 0 for y in r[:2])>LM.YEARS_SERVED: a(w(h),f'{x["kind"]} of {x["amount"]}?')
        for x in h.get('measures') or []:
            if not isinstance(x,dict) or not x.get('amount'): continue
            try: r=parse_measure(x['amount'])
            except ValueError: continue
            if x.get('aspect') in LM.OF_PEOPLE and r[2] in LM.NOT_PEOPLE: a(w(h),f'{x["aspect"]} counted in {r[2]}')
            if r[2] in('person','household') and max(y or 0 for y in r[:2])>LM.PEOPLE: a(w(h),f'{x["amount"]}: more people than the whole empire had')
        if h.get('date_end') and f and last(h['date_end']) and q=='stays_in' and year(last(h['date_end']))-year(f)>LM.LONGEST_STAY: a(w(h),f'a stay of {year(last(h["date_end"]))-year(f)} years?')
        if q in('occupation',) and norm(str(v or '')) and geo(v): a(w(h),f'"{v}" is a place: the trade and the town exchanged?')
        sx=(P.get(k) or {}).get('sex'); y_=norm(' '.join(str(h.get(x) or '') for x in('value','term','term_unconfirmed')))
        if sx=='male' and (q=='health' and re.search(r'\b(?:embarazada|prenada|encinta|parida)\b',y_) or q=='occupation' and re.fullmatch(LM.WOMENS_TRADES,y_.split(' ')[0] if y_ else '')): a(w(h),f'"{v}" of a man: the right person?')
        # --- gathered for what needs two entries
        if q in V.TIES and o: ties[k,o].add(q)
        if q=='takes_part_in':
            roles[k,o].add(v); C={x.get('code') for x in h.get('outcomes') or [] if isinstance(x,dict)}; S_={x.get('kind') for x in h.get('penalties') or [] if isinstance(x,dict) and x.get('state','ordered') in('ordered','confirmed','carried_out')}; D_={x.get('kind') for x in h.get('penalties') or [] if isinstance(x,dict) and x.get('state')=='carried_out'}; ends[k,o].append((h,C,S_-{'costs','warning','security'},D_))
        if q in('death','burial') and h.get('date') and h.get('status')!='disputed': died[k,q].append(h)
        if q=='birth' and re.fullmatch(r'\d{4}-\d\d-\d\d',str(h.get('date') or '')): births[k].append(h)
        if q in('group','called') and h.get('speaker')=='researcher' and any(re.search(r'\b(?:se )?apellid',norm(str(x))) for x in h.get('arguments') or []) and not any('apellid' not in norm(str(x)) for x in h.get('arguments') or []): e(w(h),'a surname proves no group: nobody is put in one for being called so')
    for (k,o),L_ in ends.items():
        C=set().union(*[x[1] for x in L_]); S_=set().union(*[x[2] for x in L_]); D_=set().union(*[x[3] for x in L_]); sup=any(x[0].get('date') and y[0].get('date') and x[0]['date']!=y[0]['date'] for x in L_ for y in L_)
        if C&{'acquitted','dismissed'} and S_ and not sup: a('persons.'+str(k),f'{sorted(C&{"acquitted","dismissed"})[0]} and sentenced ({sorted(S_)[0]}) in {o}: two rulings need two dates; one of them may be wrong')
        if 'pardoned' in C and D_&{'death','execution'}: a('persons.'+str(k),f'pardoned and executed in {o}')
        if roles[k,o]&{'witness','judge'} and C&{'convicted'}: a('persons.'+str(k),f'{sorted(roles[k,o]&{"witness","judge"})[0]} and convicted in {o}: one person?')
        if 'complainant' in roles[k,o] and roles[k,o]&{'accused','convicted'}: a('persons.'+str(k),f'complainant and accused in one case ({o}): if they sued one another, say so in note')
        if roles[k,o]=={'victim'} and any(x[0].get('offences') for x in L_): a('persons.'+str(k),f'a victim with an offence of their own in {o}: whose is the charge?')
    for (k,o),s in ties.items():
        r=ties.get((o,k),set())
        if k<o or not r:
            for x,y in(({'father_of','mother_of'},{'sibling_of'}),({'father_of'},{'mother_of'})):
                if (s|r)&x and (s|r)&y: a('persons.'+str(k),f'{sorted((s|r)&x)[0]} and {sorted((s|r)&y)[0]} of the same person ({o})')
        if k<str(o):
            for x in('master_of','father_of','mother_of'):
                if x in s and x in r: a('persons.'+str(k),f'{x} {o}, and {o} is {x} {k}')
    up=collections.defaultdict(set); [up[o].add(k) for (k,o),s in ties.items() if s&{'father_of','mother_of'}]
    for k in list(up):
        seen,todo=set(),set(up[k])
        while todo:
            x=todo.pop()
            if x==k: a('persons.'+str(k),'their own ancestor: a circle of parents'); break
            if x not in seen: seen.add(x); todo|=up.get(x,set())
    for (k,q),L_ in died.items():
        Y=sorted((first(h['date']),last(h['date'])) for h in L_ if first(h['date']) and last(h['date']))
        if len(Y)>1 and Y[0][1][:4]<Y[-1][0][:4] and any(h.get('source')==g.get('source') and h.get('speaker')==g.get('speaker') for h in L_ for g in L_ if h is not g): a('persons.'+str(k),f'two dates of {q} in one source: {Y[0][0][:4]} and {Y[-1][0][:4]}. Two people?')
    for k,L_ in births.items():
        if len({h['date'] for h in L_})>1: a('persons.'+str(k),'two exact dates of birth: two people, or two sources that disagree (then status disputed)')
    for k,o in X.items():
        x,y=first(o.get('date')),last(o.get('date_end') or o.get('date'))
        if x and y and year(y)-year(x)>LM.LONGEST_CASE and o.get('type') in('PROSECUTION','LAWSUIT','VIOLENCE') and o.get('date_kind') in(None,'duration'): a('events.'+k,f'a {o["type"].lower()} of {year(y)-year(x)} years?')
        g=geo(o.get('place')) or {}
        if g.get('country')=='Filipinas' and y and year(y)<LM.FIRST_IN_PHILIPPINES: a('events.'+k,f'an event in {g["name"]} in {y[:4]}')
    for h in L:
        p,o=X.get(h['subject']),X.get(h.get('object'))
        if not p or not o or not p.get('date') or not o.get('date'): continue
        x0,x1=first(p['date']),last(p.get('date_end') or p['date']); y0,y1=first(o['date']),last(o.get('date_end') or o['date'])
        if h['predicate'] in('follows','continues') and x1 and y0 and x1<y0: a(w(h),f'follows something later than itself ({p["date"]}, {o["date"]})')
        if h['predicate']=='cause_of' and x0 and y1 and y1<x0: a(w(h),f'the effect ({o["date"]}) is earlier than the cause ({p["date"]})')
        if h['predicate']=='part_of' and x0 and y1 and (year(x0)>year(y1)+1 or x1 and y0 and year(x1)<year(y0)): a(w(h),f'part of something of another time ({p["date"]}, {o["date"]})')
def sense(d,e,a,P,G,X,F):
    """e(where,message) error, a(where,message) warning"""
    J=[h for h in d.get('claims') or [] if isinstance(h.get('subject'),str) and isinstance(h.get('predicate'),str)]; stands=lambda h:h.get('status','current') not in V.NOT_STANDING and h.get('modality')!='asked' and h.get('stance')!='denies'
    L=[h for h in J if stands(h)]; w=lambda h:f'claims ({h["subject"]} {h["predicate"]} {h.get("object") or str(h.get("value"))[:30]})'
    # --- one life: birth, baptism, death, ages
    B={}; T={}; D={}; Bw=collections.defaultdict(list)
    for h in J:
        by=h.get('superseded_by'); by=by if isinstance(by,list) else [by]
        if any(x and x in(h.get('key'),h.get('id')) for x in by): e(w(h),'superseded by itself')
        if h.get('speaker','researcher') in V.MODERN and h['predicate']!='gender_reading' and re.search(V.FOR_BEING_A_WOMAN,' '.join(str(h.get(x) or '') for x in('value','note','why'))): a(w(h),'"por ser mujer" in our own words: a reading of ours goes in gender_reading; if the source says it, name the speaker')
        for m in h.get('money') or []:
            if isinstance(m,dict) and m.get('of_sex') in('male','female') and ((d.get('persons') or {}).get(h['subject']) or {}).get('sex') in('male','female') and (d['persons'][h['subject']]['sex']!=m['of_sex']) and m.get('kind')=='wage': a(w(h),f'a wage of_sex {m["of_sex"]} on somebody of the other sex: of_sex is for whoever earned it')
    for h in L:
        k,q=h['subject'],h['predicate']
        if q in('birth','baptism') and h.get('date'):
            x,y=rng(h['date'])
            if q=='birth' and x: B[k]=(x,y or x) if k not in B else B[k]
            if q=='baptism' and x: T[k]=(x,y or x)
        if q=='death' and h.get('date'): D[k]=rng(h['date'])
    for k in B:
        if k in T and T[k][1]<B[k][0]: a('persons.'+k,'baptised before being born')
    born={k:v for k,v in {**T,**B}.items()}
    for h in L:
        k,q=h['subject'],h['predicate']; when=rng(h['date'])[1] if h.get('date') else rng(X[h['object']]['date'])[1] if q=='takes_part_in' and h.get('object') in X and X[h['object']].get('date') else None
        if k in born and when and q not in('birth','baptism') and not(q=='takes_part_in' and h.get('value')=='mentioned'):
            if k in B and when<born[k][0]: a(w(h),f'in {when[:4]}, before being born ({born[k][0][:4]}): wrong date, or another person?')
            elif q in('marriage','spouse_of','occupation') and int(when[:4])-int(born[k][0][:4])<10: a(w(h),f'at {int(when[:4])-int(born[k][0][:4])} years old?')
        if q=='age' and k in B and h.get('date') and not h.get('exclude_from_dates'):
            r=None
            try: r=birth_from_age(h.get('value'),*rng(h['date']))
            except Exception: pass
            if r and (r[1]+1<int(B[k][0][:4]) or r[0]-1>int(B[k][1][:4])): a(w(h),f'this age does not go with being born in {B[k][0][:4]}: enter both only if the sources disagree, and then exclude_from_dates on the one you do not believe')
        if q=='takes_part_in' and k in D and D[k][1] and when and h.get('value') in('accused','convicted','defendant','witness','petitioner','complainant','judge','author','signatory','countersigner') and h.get('presence')!='not_there':
            x=rng(X[h['object']]['date'])[0] if h.get('object') in X and X[h['object']].get('date') else None
            if x and x>D[k][1]: a(w(h),'after the person had died: a trial of the dead? Then add presence: not_there. If not, another person')
    # --- a place that our own text gives somebody and no field of theirs has
    root=lambda s:norm(re.sub(r'\s*\(.*','',str(s or ''))); mine=collections.defaultdict(set); known=set()
    for h in L:
        z=[h.get('place'),*[y.get('place') for y in h.get('places') or [] if isinstance(y,dict)],*([h.get('value')] if h['predicate'] in V.PLACE_ATTRIBUTES else [])]+[y for x in h.get('penalties') or [] if isinstance(x,dict) for y in x.get('places') or [] if isinstance(y,str)]
        o=(X.get(h.get('object')) or G.get(h.get('object')) or {}) if h['predicate'] in('takes_part_in','stays_in','member_of') else {}; z+=[o.get('place'),o.get('place_affected')]+[y.get('place') for y in o.get('places') or [] if isinstance(y,dict)]
        for k in(h['subject'],h.get('object')): mine[k]|={root(y) for y in z if y}
        known|={root(y) for y in z if y}
    plain=lambda s:''.join(x for x in unicodedata.normalize('NFD',s) if unicodedata.category(x)!='Mn'); people=None; inside=lambda y,t:re.search(r'(?<!\w)'+re.escape(y)+r'(?!\w)',t)
    for k,p in P.items():
        t=plain(' '.join(str(p.get(y) or '') for y in('summary_es','life_story_es'))); low=norm(t); lost=sorted(y for y in known-mine[k] if len(y)>3 and y in low and inside(y,low))
        if lost:   # a surname or a common word is not a place
            if people is None: people=sorted({plain(str(x)) for q in P.values() for x in [q.get('name')]+(q.get('aliases') or []) if isinstance(x,str) and len(x)>3},key=lambda x:(-len(x),x))
            for x in people:
                if x in t: t=t.replace(x,' _ ')
            low=norm(re.sub(r'(?<!\w)[a-z]\w*',lambda m:m[0] if m[0] in('de','del','la','las','el','los') else ' _ ',t)); lost=[y for y in lost if inside(y,low)]
        if lost: a('persons.'+str(k),f'our own text names {", ".join(lost)} and no claim or event of this person has it. Were they there? Say so in a field; if not, say what the place was to them')
    limits(e,a,P,X,F,J,L,w,born); general(e,a,P,X,F,J,L,w,born,D)
    marr=collections.defaultdict(set)
    for h in L:
        if h['predicate']=='spouse_of' and h.get('date') and len(h['date'])==10:
            for x,y in((h['subject'],h.get('object')),(h.get('object'),h['subject'])): marr[x,h['date']].add(y)
    for (k,t),s in marr.items():
        if len(s)>1: a('persons.'+str(k),f'married to {len(s)} people on {t}')
    # --- ties the wrong way round
    sold={h['subject'] for h in L if h['predicate']=='group' and h.get('value')=='LEG.ENSLAVED' and h.get('stance','affirms')=='affirms'}
    for h in L:
        s,o=h['subject'],h.get('object')
        if h['predicate']=='master_of' and s in sold and o not in sold: a(w(h),'an enslaved person as the owner of somebody who is not: is the tie upside down? The subject is the owner')
        if h['predicate'] in('father_of','mother_of') and s in born and o in born and born[o][1]<born[s][0]: a(w(h),'the child was born before the parent: is the tie upside down?')
        if h['predicate']=='called' and h.get('modality')=='charged': e(w(h),'a charge is not a word that classes the person: use charged_with, or offences on takes_part_in')
        if h['predicate']=='called' and re.match(r'(?i)\s*(?:acusad|condenad|procesad|denunciad|sospechos)[oa]s? (?:de|por)\b',str(h.get('term') or h.get('term_unconfirmed') or h.get('value') or '')): a(w(h),'"accused of…" is a charge: use charged_with')
        if h['predicate'] in('group','called') and (h.get('value')=='COM.OTHER' and re.search(V.WOMEN_ANY,norm(' '.join(str(h.get(x) or '') for x in('term','term_unconfirmed')))) or re.fullmatch(V.WOMEN_WORD,norm(str(h.get('term') or h.get('term_unconfirmed') or ''))) and str(h.get('value')) in('None','mujeres','mujer','mugeres')): e(w(h),'women are not a group: leave the claim out, or say in value what the speaker holds against them')
        if h['predicate']=='gender_reading' and h.get('speaker') in V.MODERN and h.get('modality') not in('deduced','alleged'): e(w(h),'a reading of ours, or of a scholar, is modality deduced (or alleged): no document records it')
        if h['predicate']=='gender_reading' and h.get('speaker') in(None,'not_recorded'): e(w(h),'gender_reading needs to know whose reading it is: "not_recorded" is no answer. If it is ours, speaker researcher')
        if h['predicate']=='gender_reading' and h.get('speaker') not in V.MODERN and not h.get('quote'): e(w(h),'a period speaker who gives sex as the reason needs the quotation that says so. If the argument is ours, speaker researcher and modality deduced')
        if h.get('modality')=='deduced' and h['predicate'] in('group','called') and h.get('speaker') not in V.MODERN and h.get('speaker') not in(None,'not_recorded'): e(w(h),f'deduced, by {h["speaker"]}? What we deduce is ours: speaker researcher. If they said it, modality alleged or recorded, with their word')
        if h.get('speaker')=='self' and h.get('speaker_id') and h['speaker_id']!=h['subject'] and h['subject'] in P and not(h.get('id') and h['speaker_id']==(P.get(h['subject']) or {}).get('id')): e(w(h),f'self means that {h["subject"]} speaks, and speaker_id is {h["speaker_id"]}: write the kind that {h["speaker_id"]} is here (witness, defendant, litigant, family, neighbour…)')
        if 'sex' in (h.get('grounds') if isinstance(h.get('grounds'),list) else [h.get('grounds')]) and h['predicate']!='gender_reading':
            if h.get('speaker') in(None,'not_recorded'): e(w(h),'sex as a reason needs to know who says so: "not_recorded" is no answer here')
            if not h.get('quote') and not h.get('term'): a(w(h),'sex as a reason with a word that is not copied from the source')
    # --- order of stops
    J2=collections.defaultdict(list); [J2[h['subject'],h.get('journey') or h.get('source')].append(h) for h in L if h.get('sequence') is not None]
    for (k,j),q in J2.items():
        q.sort(key=lambda h:h['sequence'])
        for x,y in zip(q,q[1:]):
            if x['sequence']==y['sequence'] and (x.get('value') or x.get('place'))!=(y.get('value') or y.get('place')): a('persons.'+str(k),f'two stops of "{j}" with the number {x["sequence"]}')
            if x.get('date') and y.get('date') and (rng(x['date'])[0] or '0')>(rng(y['date'])[1] or '9'): a('persons.'+str(k),f'stop {y["sequence"]} of "{j}" is dated before stop {x["sequence"]}')
    # --- sums and punishments
    for h in L:
        for m in h.get('money') or []:
            if not isinstance(m,dict): continue
            if re.search(r'\b\d{1,3}\.\d{3}\b',str(m.get('amount'))): e(w(h),f'amount "{m["amount"]}": the point is the decimal sign here. Write 1500, not 1.500')
            if m.get('kind') in V.MONEY_OUT and m.get('direction')=='in' and P.get(h['subject']): a(w(h),f'{m["kind"]} received by {h["subject"]}: is it the one who pays? If this is the lord or the court that collects it, leave a note')
            t=' '.join(str(m.get(x) or '') for x in('words','our_words'))+' '+str(h.get('value') or '')
            if m.get('kind')=='price_of_person' and not m.get('for_how_many') and 'no consta cuánt' not in str(m.get('our_words')) and (not P.get(h['subject']) or re.search(r'\b(?:\d+|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|varios|todos) (?:esclav|person|pieza|cautiv|hombre|mujer|niñ|negr|mor[oa]s|berberisc)',t,re.I)): a(w(h),'price of several people? Say how many in for_how_many, or in our_words "no consta cuántas personas"; otherwise it will read as the price of one')
        ends={x.get('code') for x in h.get('outcomes') or [] if isinstance(x,dict)}
        for x in h.get('penalties') or []:
            if not isinstance(x,dict): continue
            if re.search(r'\b\d{1,3}\.\d{3}\b',str(x.get('amount'))): e(w(h),f'amount "{x["amount"]}": the point is the decimal sign here')
            try: u=parse_measure(x['amount'])[2] if x.get('amount') else None
            except ValueError: u=None
            if u and x.get('kind') in SERVES and not re.match(SERVES[x['kind']],u): a(w(h),f'{x["kind"]} counted in {u}')
            if ends&{'acquitted'} and x.get('state','ordered') in('ordered','confirmed','carried_out') and x.get('kind') not in('costs','warning','security'): a(w(h),'acquitted and punished in one claim: two rulings? Then two claims')
            if h.get('value') in('victim','witness','judge','complainant','protector'): a(w(h),f'a punishment on whoever is {h.get("value")}: is it that of the accused?')
            if x.get('state')=='conditional' and not x.get('condition'): e(w(h),'conditional needs "condition": only if what?')
            if x.get('state')=='threatened' and h['predicate'] not in('threatens','takes_part_in','charged_with'): a(w(h),'threatened goes with the predicate threatens, on the event of the law or order')
    # --- cases
    role=collections.defaultdict(set); [role[h['subject'],h.get('object')].add(h.get('value')) for h in L if h['predicate']=='takes_part_in']
    for (k,o),r in role.items():
        if 'judge' in r and r&{'accused','convicted','victim','defendant'}: a('persons.'+str(k),f'judge and {sorted(r-{"judge"})[0]} in the same case ({o})')
        if 'accused' in r and 'victim' in r: a('persons.'+str(k),f'accused and victim in one event ({o}): two events, or a mistake?')
    for h in L:
        if h['predicate']=='takes_part_in' and h.get('value')=='convicted' and X.get(h.get('object'),{}).get('type')=='LAWSUIT' and not h.get('offences'): a(w(h),'convicted in a civil suit: use defendant, with the outcome lost_as_defendant')
        if h['predicate']=='cause_of' and h.get('modality') in(None,'recorded') and not h.get('speaker'): pass
    for k,o in X.items():
        if o.get('subtype')=='requisitoria' and o.get('place_role')=='happened': e('events.'+k,'a wanted notice: the town of the court is where it was decided, not where anything happened')
        for m in o.get('impacts') or []:
            if isinstance(m,dict) and m.get('group_code')=='COM.OTHER' and re.search(V.WOMEN_ANY,norm(str(m.get('target') or o.get('title_es') or ''))): e('events.'+k,'women are not a group: leave group_code out, and use applies_to_sex with the words of the speaker')
            if isinstance(m,dict) and m.get('mechanism')=='tax' and not m.get('group_code'): a('events.'+k,'tax is a tribute because of WHO they are, and no group is named: a levy on everybody has no mechanism')
            if isinstance(m,dict) and m.get('mechanism')=='punish' and re.search(r'(?i)torment|tortur',str(m.get('quote') or '')+str(m.get('target') or '')): a('events.'+k,'torture during a trial is no punishment: it is attack, with the harm torture on the claim of the person')
            if isinstance(m,dict) and m.get('group_code') and str(m['group_code']).startswith('COM.OTHER') and not m.get('target'): a('events.'+k,'COM.OTHER: say in target who they are')
        if 'COM.OTHER' in (o.get('groups') or []): e('events.'+k,'COM.OTHER in groups says nothing: enter a claim group with the word of the source')
        for t in [' '.join(str(o.get(x) or '') for x in('title_es','description_es'))]+[' '.join(str(m.get(x) or '') for x in('target','agent')) for m in o.get('impacts') or [] if isinstance(m,dict)]:
            if re.search(V.FOR_BEING_A_WOMAN,re.sub('«[^»]*»','',t)): a('events.'+k,'"for being a woman" in our own text: who says it? Put it in grounds with the speaker, or in a claim gender_reading; the title says what happened')
    for k,o in X.items():
        for g,x in V.ACT_TOO.items():
            if g in (o.get('groups') or []) and o.get('type')=='PROSECUTION' and set(o.get('offences') or [])&x: e('events.'+k,f'{g} in groups of a prosecution for just that: what the case is about goes in offences; the name goes in a claim group about whoever is called so')
    for k,o in G.items():
        if re.search(V.CHARGE_LABEL,re.sub('«[^»]*»|(?:en|de) Brujas','',str(o.get('description_es') or '')),re.I) and not re.search(r'(?i)acusad|llamad|tenid|por |contra|segun|según',str(o.get('description_es'))): a('collectives.'+k,'the description calls these people by a charge: describe them otherwise ("hombres acusados de…"), or put the word between marks')
        if re.search(V.FOR_BEING_A_WOMAN,str(o.get('description_es') or '')): a('collectives.'+k,'"for being a woman" in our own text: who says it?')
        if 'COM.OTHER' in (o.get('groups') or []): e('collectives.'+k,'COM.OTHER in groups says nothing: enter a claim group with the word of the source')
    # --- our own texts must not call people by a charge
    for k,o in P.items():
        if re.search(V.CHARGE_LABEL,re.sub('«[^»]*»','',str(o.get('descriptor') or '')),re.I): a('persons.'+k,'the descriptor calls the person by a charge: describe them otherwise ("hombre acusado de…")')
        m=re.match(r'\W*(?:un[oa]? )?('+V.CHARGE_LABEL+')',str(o.get('summary_es') or ''),re.I)
        if m: a('persons.'+k,f'the summary opens by calling the person "{m[1]}": say who says so, or who charges them')
        if re.search(r'(?i)^\W*(?:dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|varios|varias|unos|unas|algun[oa]s|los|las)\b',str(o.get('descriptor') or (o.get('name') if str(o.get('name') or '').startswith('[') else None) or '')) or re.search(r'(?i)\b(?:dos|tres|cuatro|cinco|seis) (?:hombres|mujeres|personas|desconocid[oa]s|niñ[oa]s|hij[oa]s|herman[oa]s)\b',str(o.get('descriptor') or (o.get('name') if str(o.get('name') or '').startswith('[') else None) or '')) and not re.search(r'(?i)\b(?:uno|una|otro|otra|hij[oa]|madre|padre|hermano|hermana|mujer|hombre|marido|viuda|persona) de\b',str(o.get('descriptor') or (o.get('name') if str(o.get('name') or '').startswith('[') else None) or '')): a('persons.'+k,'several people in one record: make it a collective')
        if re.search(V.FOR_BEING_A_WOMAN,re.sub('«[^»]*»','',' '.join(str(o.get(x) or '') for x in('summary_es','life_story_es','descriptor')))): a('persons.'+k,'"for being a woman" in our own text: who says it? Use grounds with the speaker, or gender_reading')
        if re.search(r'(?i)(?:^|[.;,] )\W*(?:de \d+ años, |arrier[oa] y |un[oa]? )?'+V.CHARGE_LABEL_PLUS,re.sub('«[^»]*»','',str(o.get('summary_es') or ''))) : a('persons.'+k,'the summary calls the person by a charge: say who says so, or who charges them')
    for k,o in X.items():
        if o.get('type') not in('RULE','MEASURE','GRACE','JURISDICTION','CONFLICT') and re.search(V.CHARGE_LABEL,str(o.get('title_es') or ''),re.I) and not re.search(r'(?i)acusad|por |como |llama|contra|causa|proces|ley|pragm|orden|bando|cédula|«|"',str(o.get('title_es'))): a('events.'+k,'the title calls people by a charge')
    for h in L:
        if h['predicate']=='occupation' and re.search(r'^(?:'+V.CHARGE_LABEL+')$',str(h.get('value') or ''),re.I): e(w(h),'a charge entered as a trade')
    # --- one paper twice, one person twice
    seen={}
    for k,o in F.items():
        if o.get('pares_id'):
            j=seen.setdefault(str(o['pares_id']),k)
            if j!=k and source_key(F[j])!=source_key(o): a('sources.'+k,f'the same PARES number as {j}, with another shelfmark')
    nm=collections.defaultdict(list); [nm[norm(o['name'])].append(k) for k,o in P.items() if o.get('name') and len(norm(o['name']).split())>1]
    told={frozenset(x.get('ids') or []) for x in d.get('not_same') or []}|{frozenset((h['subject'],h.get('object'))) for h in J if h['predicate']=='possibly_same'}
    fam={(h['subject'],h.get('object')) for h in J if h['predicate'] in V.TIES}
    twin=[(k,j) for n,ks in nm.items() for i,k in enumerate(ks) for j in ks[i+1:] if frozenset((k,j)) not in told and (k,j) not in fam and (j,k) not in fam]
    if twin: a('persons',f'{len(twin)} pairs of records with the same name: one person entered twice? If you know they are two, say so in not_same; if you doubt it, possibly_same. '+'; '.join(f'{x} and {y}' for x,y in twin[:6]))
    for h in J:
        for k in('date','date_end'):
            x=rng(h[k])[0] if h.get(k) else None
            if x and x>'1945' : a(w(h),f'{k} {h[k]}: is the year right?')
            if x and x<'1100': a(w(h),f'{k} {h[k]}: a year of another era? date is always in our reckoning; the document\'s own goes in date_as_written')
        if h.get('calendar') and not h.get('date_as_written'): e(w(h),'calendar needs date_as_written: the date as the document gives it. "date" is the same day in our reckoning')
    def unconverted(o):   # in Castile and Aragon the year began on 25 March or 25 December: from January to March "1502" is our 1503
        t=str(o.get('date') or '')
        if o.get('calendar') in('spanish_era','islamic','hebrew','republican'): return bool(t[:4].isdigit() and re.search(r'\b'+t[:4]+r'\b',str(o.get('date_as_written') or '')))   # those years are never ours
        return o.get('calendar') in('year_from_incarnation','year_from_easter') and '01-01'<=t[5:10]<=('03-24' if o['calendar']=='year_from_incarnation' else '03-21') and re.search(r'\b'+t[:4]+r'\b',str(o.get('date_as_written') or ''))
    for h in J:
        if unconverted(h): e(w(h),f'date {h["date"]} is the year of the document, which counts otherwise ({h["calendar"]}): give the same day in our reckoning')
    for k,o in X.items():
        if unconverted(o): e('events.'+k,f'date {o["date"]} is the year of the document, which counts otherwise ({o["calendar"]}): give the same day in our reckoning')
        if o.get('calendar') and not o.get('date_as_written'): e('events.'+k,'calendar needs date_as_written: the date as the document gives it. "date" is the same day in our reckoning')
        x=rng(o['date'])[0] if o.get('date') else None
        if x and x<'1100': a('events.'+k,f'date {o["date"]}: a year of another era? date is always in our reckoning')
