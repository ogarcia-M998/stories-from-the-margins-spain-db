#!/usr/bin/env python3
"""python3 validate.py <batch.json> [...]   Errors = the batch does not enter. Warnings = look at them.
SPEC is the list of allowed keys; document.py prints it in the extraction guide."""
import sys,re,os,functools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import vocabulary as V, passages as PS, sense as SE
VO=V.VOCAB; ENTER={k:[c for c in v if c not in V.ONLY_SUMMARY.get(k,())] for k,v in VO.items()}
# key: type. t text, n number, % 0 to 100, b true or false, d date, L list of texts, r reference to a key or identifier, w reference or plain words, #list code, #list* list of codes, @kind list of objects. ! = required
SPEC=dict(
root='schema:n! batch:t! study:#study! created_on:t! created_by:t! model:t reports:L! notes:t sources:x persons:x collectives:x events:x claims:x corrections:x novelty:x discarded:x not_same:x passages:x links:x checks:x readings:x source_remarks:x primary_sources:x leads:x objections:x searches:x rules_invoked:x group_bases:x group_consequences:x group_attributes:x basis_readings:x place_names:x place_relations:x institutions:x institution_relations:x institution_powers:x institution_acts:x source_makers:x',
source='id:t shelfmark:t title:t type:#source_type date:d url:t pares_id:t method:#method! page:t note:t copy_of:r read_in:L reuse:#reuse credit:t found_by:t role:#source_role',
person='id:t name:t descriptor:t sex:#sex level:#level! reason:t study:#study* spellings:L aliases:L names:@name summary_es:t summary_en:t life_story_es:t life_story_en:t translation_status:t not_to_confuse_with:t note:t',
name='wording:t! type:#name_type! source:r speaker:#speaker date:d doubtful:b',
collective='id:t description_es:t! description_en:t life_story_es:t life_story_en:t type:#collective_type sex:#sex place:t date:d groups:#group* level:#level source:r page:t speaker:#speaker speaker_id:w note:t',
event='id:t title_es:t! title_en:t type:#event_type! subtype:t freedom:#freedom date:d! date_end:d date_kind:#date_kind date_as_written:t calendar:#calendar date_basis:#date_basis place:t place_role:#place_role place_words:t place_confidence:% places:@place place_affected:t places_affected:@place reality:#reality! speaker:#speaker speaker_id:w level:#level! reason:t groups:#group* absent_groups:#group* offences:#offence* impacts:@impact description_es:t! description_en:t translation_status:t source:r! page:t method:#method quote:t quote_language:t quote_en:t reading_confidence:% interpretation_confidence:% status:#status response:#response assumed:L note:t',
impact='group_code:#group domain:#domain! direction:#direction! mechanism:#mechanism grounds:#grounds* speaker:#speaker applies_to_sex:#sex scope_ordered:#scope scope_documented:#scope basis:#impact_basis! compared_with:t target:t agent:t agent_kind:#agent_kind quote:t note:t',
claim='id:t key:t subject:r! predicate:#predicate! object:r value:t term:t term_unconfirmed:t contrast:t tie_kind:#tie_kind date:d date_end:d date_kind:#date_kind date_said:d date_as_written:t calendar:#calendar date_basis:#date_basis sequence:n duration:t why:t place:t place_words:t place_confidence:% places:@place presence:#presence journey:t source:r! page:t method:#method quote:t quote_language:t quote_en:t reading_confidence:% interpretation_confidence:% modality:#modality speaker:#speaker speaker_id:w on_behalf_of:w heard_from:w said_in:r decided_by:w coercion:#coercion stance:#stance grounds:#grounds* basis:#basis probability:% arguments:L status:#status reason:t superseded_by:L rests_on:L answers:L answered_by:L rival_of:L same_statement:L alternative_reading:t exclude_from_dates:b assumed:L money:@money measures:@measure codes:x offences:@offence outcomes:@outcome penalties:@penalty harms:@harm note:t',
place='place:t! confidence:% reason:t',
money='kind:#money_kind! amount:t! system:#money_system system_inferred:b direction:#money_direction per:#per times:n for_how_many:n payment:#payment asset:#asset part:b of_sex:#sex joint:t words:t our_words:t counterpart:r each:b collected_by:r paid_by:#payer',
measure='aspect:#aspect! amount:t! origin:#figure_origin! formula:t per:#per sex:#sex part:b out_of:t out_of_id:r words:t our_words:t',
offence='code:#offence! words:t our_words:t act:t degree:#degree derived:b', outcome='code:#outcome! date:d words:t our_words:t derived:b', harm='code:#harm! words:t our_words:t',
penalty='kind:#penalty! amount:t each:b joint:t places:L place_sense:#presence state:#penalty_state! condition:t words:t our_words:t derived:b', code='code:t! words:t',
passage='key:t source:r! read_in_source:r page:t folio:t image_from:n image_to:n position:#position hand:t text:t! languages:L words_by:#words_by! read_from:#read_from! reader:#reader read_on:t transcription_rules:#transcription_rule* image_hash:t',
link='claim:t event:t passage:t! relation:#relation! words:t words_en:t page:t reason:t!',
check='passage:t! second_passage:t blind:b result:#check_result! differing_words:t preferred:t reason:t reader:#reader! checked_on:t!',
reading='source:r! images_read:t images_not_read:t not_found:t copied:#extent_copied not_copied:t reader:#reader read_on:t report:t', lead='what:t! groups:#group* date:d place:t seen_in:t! cited_work:t note:t',
source_remark='source:r! kind:#remark! value:t other_source:r words:t speaker:#speaker reason:t',
search='id:t! question:t! where_searched:t! series:t territory:L period:t! route:t terms:L chosen_by:#chosen_by! unit:t units_total:n units_read:n units_with_findings:n count_note:t status:#search_status! limits:t groups:#group* report:t',
rule_invoked='claim:t event:t source:r! page:t rule:t! rule_event:r rule_source:r given_as:#rule_given! rule_read:#rule_read! words:t our_words:t invoked_by:#speaker! invoked_by_name:t only_known_from_this_side:b note:t',
group_basis='claim:t event:t argument:t source:r! page:t group:#group group_named:t basis:#grounds! words:t! told:#basis_told! use:#basis_use! speaker:#speaker! speaker_name:t sure:n! found_by:n note:t',
group_consequence='key:t claim:t event:t argument:t source:r! page:t group:#group group_named:t domain:#domain direction:#direction! words:t! told:#basis_told! stance:#consequence_stance! even_if:b undoes:t basis_words:t speaker:#speaker! speaker_name:t act_by:t only_known_from_this_side:b sure:n! found_by:n note:t',
group_attribute='claim:t event:t argument:t source:r! page:t group:#group group_named:t what_es:t! what_en:t! words:t! told:#basis_told! stance:#attribute_stance! of_whom:#attribute_of speaker:#speaker! speaker_name:t sure:n! found_by:n note:t',
basis_reading='claim:t event:t argument:t source:r! group:#group group_named:t result:#basis_reading! words_seen:#words_seen! same_words_as:t found_by:n note:t',
place_name='key:t place:t! name:t! language:t kind:#place_name_kind! date:d date_end:d date_kind:#date_kind source:r! page:t words:t note:t',
place_relation='key:t place:t! relation:#place_relation! other_place:t collective:r date:d date_end:d date_kind:#date_kind event:r source:r! page:t words:t our_words:t sure:n! note:t',
institution='collective:r! kind:#institution_kind! unit:#institution_unit! names:L note:t',
institution_relation='key:t institution:r! relation:#institution_relation! other:r place:t matter:t date:d date_end:d date_kind:#date_kind event:r source:r! page:t words:t our_words:t sure:n! note:t',
institution_power='key:t institution:r! power:#power! stance:#power_stance! over:t limits:t date:d date_end:d date_kind:#date_kind rule_event:r source:r! page:t words:t our_words:t sure:n! note:t',
institution_act='key:t claim:t event:t institution:r body_named:t office:t person:r person_named:t role:#institution_role! basis:#act_basis! source:r! page:t words:t our_words:t sure:n! note:t',
source_maker='source:r! institution:r kind:#institution_kind role:#maker_role! basis:#act_basis! words:t sure:n! note:t',
primary_source='claim:t event:t source:r! primary_source:r reference:t page:t url:t stated_by:#speaker! note:t',
correction='about:r! what:t! before:t after:t cause:#correction_cause! reason:t file:t corrected_on:t', novelty='about:r! probability:% scope:t note:t published_in:t', discarded='what:t! reason:t',
objection='about:t! kind:#objection! raised_by:t raised_on:t! text:t! answer:t state:#objection_state!', not_same='ids:L! reason:t!')
S={t:{(k:=x.split(':',1))[0]:(k[1].rstrip('!'),k[1].endswith('!')) for x in s.split()} for t,s in SPEC.items()}
VO_=dict(ENTER,group=V.GROUPS)
MONEY_WORDS=re.compile(r'\d[\d.,]*\s*(?:reales?|rs|maraved[ií]e?s|mrs|ducados?|libras?|sueldos?|florines|pesos|escudos)\b',re.I)
_x=BASE+'audit/excluded_paths.json'; EXCLUDED=read_json(_x) if os.path.exists(_x) else []   # private list
@functools.lru_cache(None)
def _text(p): return norm(re.sub(r'<br ?/?>',' ',open(p,encoding='utf-8',errors='replace').read())).replace(' ','')
def as_list(v): return v if isinstance(v,list) else [v]
def check_life(x):
    """A joined life, as in the decisions same_life"""
    E=[]; M=x['members']; pc=lambda v:isinstance(v,(int,float)) and not isinstance(v,bool)
    if not str(x['main']).startswith('P-') or not ANY_ID.fullmatch(str(x['main'])): E.append('main must be P-…')
    if not pc(x['probability']) or not 80<=x['probability']<95: E.append('a joined life needs a probability from 80 to 94 that ALL its persons are one. From 95, use same_person; below 80, a claim possibly_same')
    if not(isinstance(M,list) and all(isinstance(m,dict) for m in M)): return E+['members must be a list of objects']
    ids=[x['main']]+[m.get('person') for m in M]
    if len(set(ids))<len(ids): E.append('somebody is twice in the life')
    for m in M:
        w=f'member {m.get("person")}: '; E+=[w+f'unknown key "{k}"' for k in m if k not in('person','linked_to','link_probability','probability','arguments')]
        if not ANY_ID.fullmatch(str(m.get('person'))) or str(m['person'])[0]!='P': E.append(w+'person must be P-…')
        if m.get('linked_to') not in ids or m.get('linked_to')==m.get('person'): E.append(w+'linked_to must be another person of the same life')
        for k in('link_probability','probability'):
            if not pc(m.get(k)) or not 80<=m[k]<=100: E.append(w+k+' must be from 80 to 100')
        a=m.get('arguments')
        if not isinstance(a,list) or not any(str(i).startswith('+') for i in a) or not any(str(i).startswith('-') for i in a): E.append(w+'arguments for (+) and against (-) are required')
    for c in x.get('clashes') or []:
        if not isinstance(c,dict) or c.get('kind') not in V.VOCAB['life_clash'] or not c.get('note') or set(c)-{'kind','claims','note'}: E.append('clashes: kind, claims and note')
    return E
def life_from_file(z):
    """One entry of lives.json, as a contribution brings it, turned into the fields of a decision same_life"""
    q=dict(main=z.get('main'),probability=z.get('probability'),reason=z.get('reason'),members=z.get('records'))
    if z.get('clashes'): q['clashes']=z['clashes']
    return q
def check_lives(L):
    """The file lives.json of a contribution: a list of joined lives. -> errors"""
    if not isinstance(L,list): return ['lives.json must be a list']
    E=[]; seen={}
    for n,z in enumerate(L):
        if not isinstance(z,dict): E.append(f'lives[{n}] must be an object'); continue
        E+=[f'lives[{n}]: unknown key "{k}"' for k in z if k not in('main','probability','reason','records','clashes')]
        lack=[k for k in('main','probability','reason','records') if not z.get(k)]
        if lack: E.append(f'lives[{n}]: missing {lack}'); continue
        E+=[f'lives[{n}]: {m}' for m in check_life(life_from_file(z))]
        for i in [z['main']]+[r.get('person') for r in z['records'] if isinstance(r,dict)]:
            if i in seen: E.append(f'lives[{n}]: {i} is also in lives[{seen[i]}]')
            seen.setdefault(i,n)
    return E
def validate(d,path='',known=None,new=False):
    """known: identifiers that exist in the rest of the database; None = not checked here (the build checks them).
    new: the batch is not in the database yet. What we now ask of everybody, and old batches do not have, is an error only here."""
    if not isinstance(d,dict): return ['root: not an object'],[]
    E,A=[],[]; e=lambda w,m:E.append(f'{w}: {m}'); a=lambda w,m:A.append(f'{w}: {m}')
    DD=('sources','persons','collectives','events'); LL={'claims':'claim','corrections':'correction','novelty':'novelty','discarded':'discarded','not_same':'not_same','passages':'passage','links':'link','checks':'check','readings':'reading','source_remarks':'source_remark','primary_sources':'primary_source','leads':'lead','objections':'objection','searches':'search','rules_invoked':'rule_invoked','group_bases':'group_basis','group_consequences':'group_consequence','group_attributes':'group_attribute','basis_readings':'basis_reading','place_names':'place_name','place_relations':'place_relation','institutions':'institution','institution_relations':'institution_relation','institution_powers':'institution_power','institution_acts':'institution_act','source_makers':'source_maker'}
    for k in DD:
        if not isinstance(d.get(k) or {},dict): e(k,'must be an object {key: …}')
        else: [e(f'{k}.{i}','not an object') for i,x in (d.get(k) or {}).items() if not isinstance(x,dict)]
    for k in LL:
        if not isinstance(d.get(k) or [],list) or any(not isinstance(x,dict) for x in d.get(k) or []): e(k,'must be a list of objects')
    if E: return E,A
    def check(o,t,w):
        """Keys, types, codes and required fields of one object. False if it is not worth going on."""
        if not isinstance(o,dict): e(w,'not an object'); return False
        s=S[t]; n0=len(E)
        for k,(ty,req) in s.items():
            if req and o.get(k) in(None,'',[]): e(w,f'missing "{k}"'+(f' (one of: {", ".join(list(VO_[ty.strip("#*")])[:40])})' if ty[0]=='#' else ''))
        for k,v in o.items():
            if k not in s: e(w,f'unknown key "{k}" (allowed: {", ".join(sorted(s))})'); continue
            ty=s[k][0]
            if v is None or ty=='x': continue
            if ty in('t','r','w') and not isinstance(v,str): e(w,f'{k} must be text')
            elif ty in('t','r','w') and not v.strip(): e(w,f'{k} is blank: leave it out')
            elif ty=='n' and (isinstance(v,bool) or not isinstance(v,(int,float))): e(w,f'{k} must be a number')
            elif ty=='b' and not isinstance(v,bool): e(w,f'{k} must be true or false')
            elif ty=='%':
                if isinstance(v,bool) or not isinstance(v,(int,float)) or not 0<=v<=100: e(w,f'{k} must be a number from 0 to 100, or absent')
                elif 0<v<1: a(w,f'{k}={v}: the scale is 0-100, not 0-1')
            elif ty=='d':
                try: parse_date(v)
                except Exception as x: e(w,f'{k}: {x}')
            elif ty=='L' and not(isinstance(v,list) and all(isinstance(x,str) for x in v)): e(w,f'{k} must be a list of texts')
            elif ty[0]=='#':
                L=VO_[ty.strip('#*')]
                for x in (as_list(v) if ty[-1]=='*' else [v]):
                    if not isinstance(x,str) or x not in L: e(w,f'{k}: "{x}" is not in the list ({", ".join(list(L)[:60])}{", …" if len(L)>60 else ""})')
            elif ty[0]=='@':
                if not isinstance(v,list) or not v: e(w,f'{k} must be a list with something in it')
                else: [check(x,ty[1:],f'{w}.{k}[{i}]') for i,x in enumerate(v)]
        return len(E)==n0
    check(d,'root','root')
    if d.get('schema')!=3: e('root','schema must be 3')
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,60}',str(d.get('batch',''))): e('root','batch: lower case, figures and hyphens')
    if path and os.path.basename(path)!=str(d.get('batch'))+'.json': e('root','the file must be called <batch>.json')
    if d.get('created_on') and not re.fullmatch(r'\d{4}-\d\d-\d\d',str(d['created_on'])): e('root','created_on: yyyy-mm-dd')
    if any(x in json.dumps(d,ensure_ascii=False) for x in EXCLUDED): e('root','cites a folder that is excluded from the database')
    F,P,G,X=(d.get(k) or {} for k in DD); allk={}
    for n,D in(('persons',P),('collectives',G),('events',X)):
        for k,o in D.items():
            if k in allk: e(f'{n}.{k}','key repeated in '+allk[k])
            if ANY_ID.fullmatch(k): e(f'{n}.{k}','a key cannot look like an identifier')
            allk[k]=n
            if o.get('id') and not re.fullmatch({'persons':'P','collectives':'C','events':'E'}[n]+r'-[0-9a-f]{12}',str(o['id'])): e(f'{n}.{k}','id: do not write identifiers by hand; leave it out and the program gives one')
    def kind(r):
        if ID.fullmatch(str(r)): return IDS[r[0]] if known is None or r in known else None
        return allk.get(r)
    CK={h.get('key') for h in d.get('claims') or [] if h.get('key')}|{h.get('id') for h in d.get('claims') or [] if h.get('id')}
    R=d.get('reports') if isinstance(d.get('reports'),list) else []; R=[r for r in R if isinstance(r,str)]; has=[r for r in R if os.path.isfile(ROOT+r)]
    [e('root','report does not exist '+r) for r in R if r not in has]
    T='\n'.join(_text(ROOT+r) for r in has)
    F_=d.get('sources') if isinstance(d.get('sources'),dict) else {}; OWN={k:[] for k in F_}   # what is quoted from each source in this batch
    for h in [h for h in (d.get('claims') or [])+list((d.get('events') or {}).values()) if isinstance(h,dict)]:
        if h.get('quote') and h.get('source') in OWN: OWN[h['source']].append(h['quote'])
    ew=e if len(has)==len(R) else lambda w,m:a(w,m+' (a report of this batch is not here: it may be there)')
    def words(o,w,more=(),src=None):   # "words" and "term" are the source's: they must stand between quotation marks in a report
        for k in('words','term'):
            to='"our_words"' if k=='words' else '"term_unconfirmed"'
            if o.get(k) and has and not PS.is_quoted(o[k],has,more): ew(w,f'{k}="{str(o[k])[:50]}" is not between quotation marks in the report: put it in {to}')
            elif o.get(k) and has and src in F_ and not PS.its_words(o[k],src,F_,[ROOT+r for r in has],OWN[src]): ew(w,f'{k}="{str(o[k])[:50]}" is quoted in the report, but as the words of another document. If this one says it too, quote it beside its shelfmark; if not, put it in {to}')
    def quote(c,w,src=None):
        if not c or not has: return
        if src in F_ and PS.is_quoted(c,has) and not PS.its_words(c,src,F_,[ROOT+r for r in has]): a(w,'the report shows these words beside another document, or beside several: are they of this one? A quotation filed under the wrong paper can only be withdrawn: '+c[:50])
        if len(c)>=250: a(w,'quotation of 250 characters or more: '+c[:50])
        for t in re.split(r'\[[^\]]*\]|…|\.\.\.',c):
            t=norm(t).replace(' ','')
            if len(t)>=4 and t not in T: a(w,'QUOTATION not found in the report: '+c[:70]); return
    shelf={}
    for k,o in F.items():
        w='sources.'+k
        if not check(o,'source',w): continue
        if not(o.get('shelfmark') or o.get('title')): e(w,'missing shelfmark or title'); continue
        if re.search(r'\b(ff?|fols?|folios?|imgs?|imagen|p[áa]gs?|pp?)\b\.? ?\d',str(o.get('shelfmark') or ''),re.I): a(w,'folio, page or image inside the shelfmark: they go in "page"')
        if o.get('copy_of') and o['copy_of'] not in F: e(w,'copy_of does not exist')
        for y in o.get('read_in') if isinstance(o.get('read_in'),list) else []:
            if y not in F and not(re.fullmatch(r'F-[0-9a-f]{12}',str(y)) and (known is None or y in known)): e(w,f'read_in: {y} is no source of this batch and no identifier of one')
            elif y==k or y==o.get('id') or y in F and F[y].get('id') and F[y]['id']==o.get('id'): e(w,'read_in is another source: the study where you read of this document')
        if o.get('method')=='study' and not o.get('read_in') and o.get('type') not in('book','article','catalogue','database','own_report'): a(w,'known through a study, and "read_in" does not say which')
        q=shelf.setdefault(source_key(o),(k,o))
        if q[0]!=k and q[1].get('type')!=o.get('type'): a(w,f'the same reference as {q[0]}, with another type')
    if len(P)>60: a('root',f'{len(P)} persons: the maximum is 60 per batch')
    for k,o in P.items():
        w='persons.'+k
        if not check(o,'person',w): continue
        if not(o.get('name') or o.get('descriptor')): e(w,'missing name (or descriptor if there is no name)')
        if o.get('sex')=='mixed': e(w,'sex mixed is only for collectives')
        for i,x in enumerate(o.get('names') or []):
            if x.get('source') and x['source'] not in F: e(f'{w}.names[{i}]','source does not exist')
        if o.get('level')=='main' and not o.get('summary_es'): a(w,'main person without summary_es')
    for k,o in G.items():
        w='collectives.'+k
        if not check(o,'collective',w): continue
        if not o.get('type'): a(w,'collective without type')
        for x in as_list(o.get('groups') or []):
            if x in V.ACT_NAMES: e(w,f'{x} in groups: say who calls them so in a claim group, with its speaker and word; if they were charged with it, use charged_with')
        if not o.get('source'): a(w,'collective without source')
        elif o['source'] not in F: e(w,'source does not exist: '+o['source'])
    for k,o in X.items():
        w='events.'+k
        if not check(o,'event',w): continue
        if o['source'] not in F: e(w,f'source does not exist: "{o["source"]}"')
        elif F[o['source']].get('date') and F[o['source']].get('type') in('case_file','letter','parish_entry','royal_order') and (parse_date(o['date'])[0] or '0')>(parse_date(F[o['source']]['date'])[1] or '9999'): a(w,'it happens after the date of its own source')
        if o['reality'] in('alleged','disputed','absence') and not o.get('speaker'): a(w,f'{o["reality"]} without speaker: who says it?')
        if not o.get('place') and not o.get('places'): a(w,'without place')
        elif not o.get('place_role') and not o.get('place_affected') and not o.get('places_affected'): a(w,'place without place_role: did it happen there, was it decided there, or do you not know? ("unknown" is an answer)')
        if o.get('place_role')=='decided' and o['type'] in('RULE','GRACE','MEASURE','RELIEF','JURISDICTION') and not o.get('place_affected') and not o.get('places_affected'): a(w,'decided in one place, and where did it have its effect? "places_affected":[{"place":"…"}], also when it is the same place. If the document does not say, leave it and say so in the report')
        if o['type']=='FREEDOM' and not o.get('freedom'): e(w,'type FREEDOM needs freedom: in what way do they get out of slavery or captivity? ("not_said" is an answer)')
        elif not o.get('freedom') and re.search(r'(?i)\b(declaran? (por )?libres? a|(da|dan|deja|dejan) (la libertad|libres?) a|queda[n]? libres? (en|por|cuando|al))\b',o['title_es']): a(w,'somebody becomes free here: say in what way in freedom. If nobody was enslaved or captive, leave it')
        if '..' in o['date'] and not o.get('date_kind'): a(w,'range of dates without date_kind ("unknown" is an answer)')
        if o.get('status') in V.NOT_STANDING and not o.get('note'): e(w,'an event that does not stand needs the reason in note')
        if o.get('reality')=='absence' and o.get('groups'): e(w,'absence: the groups go in absent_groups')
        if o.get('date_end') and (parse_date(o['date_end'])[1] or '9')<(parse_date(o['date'])[0] or '0'): e(w,'date_end before date')
        for x in as_list(o.get('groups') or []):
            if x in V.ACT_NAMES: e(w,f'{x} in groups: what the case is about goes in offences; the name goes in a claim group about whoever is called so')
        I_=o.get('impacts') or []
        for i,m in enumerate(I_):
            wi=f'{w}.impacts[{i}]'
            if 'sex' in as_list(m.get('grounds') or []) or m.get('applies_to_sex'):
                if not m.get('speaker') or m['speaker']=='not_recorded' or not m.get('quote'): e(wi,'sex as a reason, or as the one on whom it falls, needs the speaker and the quotation; if it is an argument, use a claim gender_reading')
                elif m['speaker'] in V.MODERN or m['basis']=='inference': e(wi,'sex as a reason must be said by a voice of the period; what we or a scholar conclude is a claim gender_reading')
            if m.get('group_code') in V.ACT_NAMES and not(m['group_code'] in V.NAMED_BY_RULES and o['type'] in('RULE','MEASURE','GRACE')): e(wi,f'{m["group_code"]}: a charge is not a group on which an event falls; use offences on the event')
    used=set(); takes=set(); mothers=collections_dd(set); seen={}
    J=[h for h in d.get('claims') or []]; harmed={(h.get('subject'),h.get('object')) for h in J if h.get('harms')}
    sex=lambda k:(P.get(k) or {}).get('sex')
    for i,h in enumerate(J):
        q=h.get('predicate'); w=f'claims[{i}] ({h.get("subject")} {q} {h.get("object") or str(h.get("value"))[:30]})'; v=h.get('value')
        if not check(h,'claim',w): continue
        ts=kind(h['subject']); o=h.get('object'); to=kind(o) if o else None
        if not ts: e(w,'subject does not exist')
        if o and not to: e(w,'object does not exist')
        if h['source'] not in F: e(w,f'source does not exist: "{h["source"]}"')
        if not ts or o and not to: continue
        if h.get('id') and not re.fullmatch(r'H-[0-9a-f]{12}',h['id']): e(w,'id: do not write identifiers by hand; leave it out')
        used|={h['subject'],o}; st=h.get('status','current'); err=st in V.OUR_ERROR
        z=json.dumps({k:x for k,x in h.items() if k not in('id','key','quote','quote_en','quote_language')},sort_keys=True,ensure_ascii=False)
        if z in seen and not h.get('quote'): a(w,f'the same as claims[{seen[z]}]')
        seen.setdefault(z,i)
        if q in('spouse_of','sibling_of') and o:
            y=('=',*sorted((h['subject'],o)),q,h['source'])
            if y in seen and J[seen[y]]['subject']==o: a(w,f'claims[{seen[y]}] already says it the other way round')
            seen.setdefault(y,i)
        if q in V.ATTRIBUTES:
            if ts=='events' and q not in('property','other','charged_with','gender_reading'): e(w,f'{q} is said of a person or collective, not of an event')
            if v is None and not o and not any(h.get(k) for k in('money','codes','offences','penalties')) and not(q in('birth','baptism','death','burial','marriage') and (h.get('date') or h.get('place'))) and not(q in('occupation','called') and (h.get('term') or h.get('term_unconfirmed'))): e(w,'missing value')
            if q in V.PLACE_ATTRIBUTES and v and h.get('place') and norm(v)!=norm(h['place']): e(w,f'{q}: the place goes in value; "place" says something else')
            if q=='age':
                n=[int(x) for x in re.findall(r'\b\d{1,3}\b',str(v or ''))]
                if v and not n: a(w,'age without figures: it cannot give a birth date')
                if n and max(n)>120: (a if h.get('exclude_from_dates') else e)(w,f'an age of {max(n)}? If the paper does say it, add exclude_from_dates')
            if q=='group':
                if v not in V.GROUPS: e(w,f'value: "{v}" is not in the list of groups')
                if not h.get('speaker'): e(w,'group needs a speaker ("not_recorded" is an answer)')
                if h.get('modality')=='charged': e(w,'a charge is not a name: use charged_with, or offences on takes_part_in')
                if h.get('modality') in('ruled','ordered') and v not in V.RULED_NAMES and st not in V.NOT_STANDING: e(w,'a sentence is not a name: use outcomes and penalties, and offences for the charge. If somebody calls them so, that is alleged; if they are found serving, stays_in')
                if v in V.ACT_NAMES and re.match(V.ACT_WORDS,norm(str(h.get('term') or h.get('term_unconfirmed') or ''))): a(w,'the word is an act and not a name for the person: is it a charge (charged_with)?')
                if v in V.ACT_NAMES and h.get('speaker') in V.MODERN and not(h.get('term') or h.get('term_unconfirmed')): a(w,'a name for an act, given by a modern voice with no word: is it only what the person was tried for?')
                if str(v).startswith(('ORI.','COM.OTHER')) and not(h.get('term') or h.get('term_unconfirmed')): e(w,'ORI.* and COM.OTHER need the word of the source in "term"')
                if h.get('stance')=='denies' and h.get('term') and not h.get('contrast'): a(w,'a denied name: is the term the name denied, or its opposite? The opposite goes in "contrast"')
                if h.get('speaker')=='researcher' and not h.get('grounds'): a(w,'a name that WE give needs grounds')
                if not h.get('stance'): (e if new else a)(w,'group without stance: does the speaker affirm the name, report it from others, doubt it or deny it? Read the words again and say it. The program no longer supplies it for new batches')
            if q=='called' and not(h.get('term') or h.get('term_unconfirmed')): e(w,'called needs the word of the source in "term"')
            if q=='occupation' and not(h.get('term') or h.get('term_unconfirmed')): a(w,'trade without the word of the source in "term"')
            if q=='sex':
                if v not in ENTER['sex']: e(w,'value must be a code of sex')
                if not h.get('speaker') or not(h.get('term') or h.get('term_unconfirmed')): e(w,'sex needs a speaker and the word of the source in "term"')
            if q=='gender_reading' and not(h.get('speaker') and h.get('stance')): e(w,'gender_reading needs speaker and stance')
            if q=='condition' and not h.get('codes'): e(w,'condition needs "codes"')
            if q=='charged_with' and not h.get('offences'): e(w,'charged_with needs "offences"')
            if q=='property' and not h.get('money'): a(w,'property without "money"')
            if q=='other' and not h.get('money') and MONEY_WORDS.search(str(v or '')): a(w,'a sum in "other": use property with "money"')
        elif q in V.TIES:
            if h['subject']==o: e(w,'tie with oneself')
            if not o: e(w,'a tie needs an object')
            elif ts=='events' or to=='events': e(w,'a tie does not join events')
            elif (ts=='collectives' or to=='collectives') and not(q in V.COLLECTIVE_MAY or q=='possibly_same' and ts==to): e(w,f'{q} joins two persons. A collective may only: {", ".join(V.COLLECTIVE_MAY)}')
            if q=='mother_of' and sex(h['subject'])=='male' or q=='father_of' and sex(h['subject'])=='female': e(w,f'{q}: the sex of the person entered says otherwise')
            if q in('mother_of','father_of') and not err and h.get('basis')!='inferred' and h.get('tie_kind') not in('adoptive','foster','step'):
                m=mothers[q,o]; m.add(h['subject'])
                if len(m)>1: a(w,'two documented '+q[:-3]+'s: rival claims, or an adoptive, foster or step parent (tie_kind)?')
            if q in('mother_of','father_of') and v and re.match(r'(?i)no (?:era|es|fue)\b',v): e(w,'the value contradicts the tie')
            if h.get('tie_kind') in V.PARENT_KINDS and q not in('mother_of','father_of') or h.get('tie_kind') and h['tie_kind'] not in V.PARENT_KINDS and q!='tied_to': e(w,'tie_kind: birth, adoptive, foster and step go with father_of and mother_of; the rest with tied_to')
            if h.get('basis')=='inferred' and h.get('probability') is None: e(w,'an inferred tie needs probability')
            if h.get('basis')=='inferred' and h.get('modality') in('recorded','ruled'): e(w,'an inferred tie is not recorded by the source: modality deduced')
            if h.get('basis')=='written' and h.get('modality')=='deduced' and h.get('speaker')=='researcher': e(w,'a tie that we deduce is not written: basis inferred, with probability')
            if q=='possibly_same':
                if h.get('probability') is None and h.get('speaker') in(None,'researcher','not_recorded'): e(w,'possibly_same needs probability when the doubt is ours. When the source doubts it, give the speaker and the stance, and no figure')
                if {sex(h['subject']),sex(o)}=={'male','female'}: e(w,'possibly_same joins a man and a woman')
            if q in('relative_of','tied_to') and not v: a(w,'say in value which kinship or tie')
        elif q=='takes_part_in':
            if to!='events': e(w,'takes_part_in points to an event')
            if v not in VO['role']: e(w,f'value must be a role ({", ".join(VO["role"])})')
            takes.add(o)
            if v=='victim' and (h['subject'],o) not in harmed: e(w,'a victim needs at least one harm ("harm_not_stated" is an answer): without it nobody can tell what was done to them')
            if v=='convicted' and (h.get('speaker')=='rumour' or h.get('modality')=='alleged'): a(w,'convicted, but only alleged or by rumour')
            c={x.get('code') for x in h.get('outcomes') or []}
            if {'convicted','acquitted'}<=c or {'claim_won','claim_lost'}<=c: e(w,'opposite endings in one claim: use two, and superseded if one replaced the other')
        elif q in('member_of','stays_in'):
            if to!='collectives': e(w,q+' points to a collective')
            if q=='stays_in' and v not in VO['stay']: e(w,f'value must be a kind of stay ({", ".join(VO["stay"])})')
        elif q in('part_of','continues'):
            if not o or ts!=to or ts=='persons' or q=='continues' and ts!='collectives': e(w,q+' joins two events or two collectives' if q=='part_of' else 'continues joins two collectives')
        elif q in V.EVENT_LINKS:
            if h.get('basis')=='inferred' and h.get('modality') in('recorded','ruled'): e(w,'a link that we infer is not recorded by the source: modality deduced')
            if ts!='events' or to!='events': e(w,q+' joins two events')
            if q=='cause_of' and not h.get('speaker'): a(w,'cause_of without speaker: who says that one led to the other? If nobody does, use follows')
            if q=='revokes' and v and v not in VO['revocation']: e(w,f'value must be one of {", ".join(VO["revocation"])}')
        elif q in V.ABOUT_THINGS:
            if q=='size':
                if ts=='persons': e(w,'size is said of an event or a collective')
                if not h.get('measures'): e(w,'size needs "measures"')
                if not h.get('speaker'): e(w,'size needs a speaker ("not_recorded" is an answer)')
            elif ts!=('collectives' if q=='nature_is' else 'events'): e(w,f'{q} is said of '+('a collective' if q=='nature_is' else 'an event'))
            L={'nature_is':'collective_type','occurred_at':'place_role','reality_is':'reality','started_by':'starter','law_applied':'law_use'}.get(q)
            if L and v not in ENTER[L]: e(w,f'value must be one of {", ".join(ENTER[L])}')
            if q=='threatens' and not h.get('penalties'): e(w,'threatens needs "penalties", with state threatened')
            if q=='law_applied' and not h.get('speaker'): e(w,'law_applied: who says so?')
            if q=='occurred_at' and not h.get('place'): e(w,'occurred_at needs "place"')
            if q=='occurred_on' and not h.get('date'): e(w,'occurred_on needs "date"')
        if h.get('date') and h.get('date_end') and (parse_date(h['date_end'])[1] or '9')<(parse_date(h['date'])[0] or '0'): e(w,'date_end before date')
        if h.get('date') and '..' in h['date'] and not h['date'].startswith('..') and not h['date'].endswith('..') and not h.get('date_kind') and q not in('birth','death','baptism','burial','marriage'): a(w,'range of dates without date_kind ("unknown" is an answer)')
        if h.get('speaker')=='witness' and not h.get('speaker_id'): a(w,'witness without speaker_id: the name, or "not named in the report"')
        if h.get('speaker')=='inquisition' and not h.get('speaker_id'): a(w,'Inquisition without speaker_id: which tribunal? ("not named in the report" is an answer)')
        if h.get('speaker')=='lawyer' and not h.get('on_behalf_of'): a(w,'lawyer without on_behalf_of: for whom?')
        for k in('speaker_id','on_behalf_of','heard_from','decided_by'):
            x=h.get(k)
            if x and not kind(x) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',x): e(w,f'{k}="{x}" looks like a key and names nobody here')
        if h.get('said_in') and kind(h['said_in'])!='events': e(w,'said_in points to an event')
        if h.get('coercion') and not h.get('speaker'): a(w,'coercion without speaker: who was under duress?')
        if 'sex' in as_list(h.get('grounds') or []) and not(h.get('speaker') and (h.get('quote') or h.get('term'))): e(w,'sex as a reason needs the speaker and the text; if it is an argument, use gender_reading')
        if 'sex' in as_list(h.get('grounds') or []) and h.get('speaker') in V.MODERN and q!='gender_reading': e(w,'sex as a reason must be said by a voice of the period; what we or a scholar conclude is gender_reading')
        if any((c.get('code') if isinstance(c,dict) else c)=='forced_prostitution' for z in('codes','harms') for c in h.get(z) or []) and h.get('speaker') in(None,'not_recorded','researcher'): e(w,'forced_prostitution only when a speaker says it')
        if h.get('stance')=='denies' and h.get('contrast') and h.get('contrast')==h.get('term'): e(w,'term and contrast are the same word')
        if st in V.NOT_STANDING and not(h.get('reason') or '').strip(): e(w,f'{st} needs reason')
        if h.get('modality')!='asked' and h.get('answered_by') and h.get('modality') not in('charged','alleged','ruled','ordered'): e(w,'answered_by goes on a question, a charge or an order, not on what is only recorded')
        if st=='superseded' and not h.get('superseded_by'): a(w,'superseded: say by which claim, in superseded_by')
        for k in('superseded_by','rests_on','rival_of','same_statement','answers','answered_by'):
            for x in h.get(k) or []:
                if x not in CK and not(re.fullmatch(r'[HEPC]-[0-9a-f]{12}',x) and (known is None or x in known)) and not(k=='rests_on' and kind(x)): e(w,f'{k}: there is no claim with the key "{x}"')
        if (h.get('presence') or h.get('journey')) and not(q=='takes_part_in' and h.get('presence') in('present','not_there') and not h.get('journey')) and not(h.get('place') or h.get('places') or q in V.PLACE_ATTRIBUTES or q=='stays_in'): e(w,'presence and journey need a place')
        if h.get('presence') and q in('native_of','vecino_of','birth','baptism','burial','death'): e(w,f'{q} already says what the place is: leave presence out, or use was_in')
        if h.get('journey') and h.get('sequence') is None and not h.get('date'): e(w,'a stop of a journey needs its order (sequence) or its date')
        if h.get('journey') and q not in('was_in','resides_in','stays_in','occurred_at'): e(w,'journey goes with was_in, resides_in, stays_in or, for an event, occurred_at')
        if h.get('presence') in('sent_to','barred_from') and h.get('predicate')=='sentence': a(w,'put the place of a punishment in the penalty (places and place_sense)')
        if h.get('places') and len(h['places'])<2: a(w,'places: rival places are two or more; for one doubtful place use place_confidence')
        m=(); words(h,w,m,h.get('source'))
        if h.get('contrast') and has and not PS.is_quoted(h['contrast'],has,m): a(w,f'contrast="{h["contrast"]}" is not between quotation marks in the report')
        for k,on in(('offences',('charged_with','sentence')),('outcomes',('sentence','charged_with')),('penalties',('sentence','threatens')),('harms',('stays_in',))):
            if h.get(k) and q!='takes_part_in' and q not in on: e(w,f'{k} go with takes_part_in or '+' or '.join(on))
            for j,x in enumerate(h.get(k) or []):
                wi=f'{w}.{k}[{j}]'; words(x,wi,m,h.get('source'))
                if bool(x.get('places'))!=bool(x.get('place_sense')): e(wi,'places and place_sense go together')
                elif x.get('places') and x.get('place_sense') and x['place_sense'] not in('sent_to','barred_from'): e(wi,'place_sense must be sent_to or barred_from')
                if x.get('code',x.get('kind'))=='other' and not(x.get('words') or x.get('our_words')): e(wi,'other needs words or our_words')
                if len(str(x.get('act') or ''))>120: e(wi,'act: 120 characters at most')
                if x.get('amount'):
                    try:
                        u=parse_measure(x['amount'])[2]
                        if u not in VO['penalty_unit']: e(wi,f'unit "{u}" is not in the list ({", ".join(VO["penalty_unit"])})')
                    except ValueError as z: e(wi,str(z))
        if h.get('offences') and q=='takes_part_in' and v not in('accused','convicted'): e(w,'offences go with the role accused or convicted')
        if h.get('offences') and h.get('modality') not in('charged','ruled','alleged','recorded','asked'): a(w,'offences without modality: charged or ruled?')
        if h.get('harms') and not h.get('speaker'): e(w,'harms need a speaker ("not_recorded" is an answer)')
        if h.get('codes') is not None:
            if not isinstance(h['codes'],list) or not h['codes']: e(w,'codes must be a list with something in it')
            else:
                for c in h['codes']:
                    x=c if isinstance(c,dict) else {'code':c}
                    if not check(x,'code',w): continue
                    b,_,n=x['code'].partition(':'); words(x,w,m,h.get('source'))
                    if b not in VO['code'] or bool(n)!=(b=='household.size') or n and not re.fullmatch(r'\d+(\.\d+)?',n): e(w,f'unknown code "{x["code"]}"')
                    if b.startswith('consent.') and b!='consent.not_heard' and (not h.get('speaker') or h['speaker'] in('researcher','not_recorded')): e(w,'consent needs a speaker: somebody of the period or a scholar who says it, never us')
                    if b.startswith('proof') and q!='proof': e(w,'proof codes go with the predicate proof')
        if q=='proof' and not any(str(c.get('code') if isinstance(c,dict) else c).startswith('proof.') for c in h.get('codes') or []): e(w,'proof needs a code proof.*')
        if h.get('measures') and q!='size': e(w,'measures go with the predicate size')
        for j,x in enumerate(h.get('measures') or []):
            wi=f'{w}.measures[{j}]'; words(x,wi,m,h.get('source'))
            for k in('amount','out_of'):
                if not x.get(k): continue
                try: lo,hi,u,_=parse_measure(x[k])
                except ValueError as z: e(wi,f'{k}: {z}'); continue
                if u not in VO['measure_unit']: e(wi,f'unit "{u}" is not in the list ({", ".join(VO["measure_unit"])})')
                elif x.get('aspect') in V.ASPECT_UNITS and u not in V.ASPECT_UNITS[x['aspect']]: e(wi,f'{x["aspect"]} is counted in {", ".join(sorted(V.ASPECT_UNITS[x["aspect"]]))}')
                if u=='thing' and not(x.get('words') or x.get('our_words')): e(wi,'thing needs words or our_words')
            if x.get('origin') in('calculated','estimated') and not x.get('formula'): e(wi,f'{x["origin"]} needs formula: from what?')
            if x.get('aspect')=='population' and ts=='events': e(wi,'population is said of a collective, never of an event')
            if x.get('out_of') and x.get('out_of_id'): e(wi,'out_of (given by the speaker) or out_of_id (chosen by us), not both')
            if x.get('out_of_id') and kind(x['out_of_id'])!='collectives': e(wi,'out_of_id points to a collective')
            if x.get('aspect')=='other' and not(x.get('words') or x.get('our_words')): e(wi,'other needs words or our_words')
            if parse_ok(x.get('amount')) and parse_measure(x['amount'])[:2]==(0,0) and ts=='collectives': e(wi,'a collective of nobody: to say that there were none, use an event with reality absence')
        for j,x in enumerate(h.get('money') or []):
            wi=f'{w}.money[{j}]'; words(x,wi,m,h.get('source'))
            [e(wi,k+' does not exist') for k in('counterpart','collected_by') if x.get(k) and not kind(x[k])]
            if x.get('kind') in V.MONEY_NEEDS_DIRECTION and not x.get('direction'): a(wi,f'{x["kind"]} without direction (in or out): it cannot be told who pays')
            if x.get('kind')=='freedom_price' and not x.get('paid_by'): e(wi,'freedom_price needs paid_by ("not_stated" is an answer)')
            try: r=parse_amount(x['amount'],x.get('system'),V.UNITS)
            except ValueError as z: e(wi,str(z)); continue
            if r[2] in SYSTEM_UNITS and not x.get('system'): a(wi,f'{r[2]} without system: it will not be added up')
    pa={(h['subject'],h['object']) for h in J if h.get('predicate') in('father_of','mother_of') and h.get('object') and h.get('subject') and h.get('status') not in V.OUR_ERROR}
    for x,y in pa:
        if (y,x) in pa and x<y: e('claims',f'{x} and {y} are each a parent of the other')
    for h in J:
        if h.get('predicate')=='spouse_of' and h.get('status') not in V.OUR_ERROR and ((h.get('subject'),h.get('object')) in pa or (h.get('object'),h.get('subject')) in pa): e('claims',f'{h["subject"]} and {h["object"]} are both spouses and parent and child')
    life=collections_dd(dict)
    for h in J:
        if h.get('status') in V.NOT_STANDING or not h.get('date') or not isinstance(h.get('subject'),str): continue
        try: x,y=parse_date(h['date'])
        except Exception: continue
        if h.get('predicate') in('birth','baptism') and x: life[h['subject']]['b']=x
        if h.get('predicate') in('death','burial') and y: life[h['subject']]['d']=min(y,life[h['subject']].get('d','9'))
    for k,z in life.items():
        if z.get('b') and z.get('d') and z['d']<z['b']: e('persons.'+k,'dies before being born')
        if z.get('d'):
            for h in J:
                if h.get('subject')==k and h.get('predicate') in('resides_in','vecino_of','was_in','occupation','age','marriage','stays_in','signature') and h.get('date') and h.get('status') not in V.NOT_STANDING:
                    try:
                        if (parse_date(h['date'])[0] or '0')>z['d']: a('persons.'+k,f'{h["predicate"]} in {h["date"]}, after the death: another person?')
                    except Exception: pass
    try: SE.sense(d,e,a,P,G,X,F)
    except (KeyError,TypeError,AttributeError,ValueError) as x:
        if not E: raise
    for k in P:
        if k not in used: a('persons.'+k,'without any claim')
    for k,o in X.items():
        if k not in takes and not o.get('groups') and not o.get('absent_groups'): a('events.'+k,'without participants or groups')
    for n,t in LL.items():
        if n=='claims': continue
        for i,o in enumerate(d.get(n) or []):
            w=f'{n}[{i}]'
            if not check(o,t,w): continue
            for z in('source','read_in_source','other_source','primary_source','rule_source'):
                if o.get(z) and o[z] not in F and not(t in('primary_source','rule_invoked','group_basis','group_consequence','group_attribute','basis_reading','place_name','place_relation','institution_relation','institution_power','institution_act','source_maker') and re.fullmatch(r'F-[0-9a-f]{12}',o[z]) and (known is None or o[z] in known)): e(w,z+' does not exist: '+o[z])
            if t in('correction','novelty') and not kind(o['about']) and not(t=='correction' and (ANY_ID.fullmatch(o['about']) or ARG_ID.fullmatch(o['about']))): e(w,f'"about" does not exist: {o["about"]}')
            if t=='not_same' and (len(o['ids'])<2 or any(not kind(x) or kind(x)=='events' for x in o['ids'])): e(w,'ids: two or more persons, or two or more collectives, that exist')
            if t=='passage':
                if has and not PS.in_order(o['text'],has): e(w,'PASSAGE not in the report: all its words must stand there, in the same order. It would not enter the database: '+o['text'][:70])
                if not o.get('page'): a(w,'passage without page')
                if re.search(r'\[(?:\.\.\.|…)\]',o['text']) and not any(x.startswith('gap_') for x in o.get('transcription_rules') or []): e(w,'[...] needs a rule: gap_unread, gap_damaged, gap_skipped or gap_not_explained')
                if PS.OURS.search(o['text']): e(w,'the text holds words of ours')
            if t=='check' and o['result']=='differs' and not o.get('differing_words'): e(w,'differs needs differing_words')
            if t=='link' and bool(o.get('claim'))==bool(o.get('event')): e(w,'a link goes to a claim or to an event')
            if t=='source_remark' and o['kind'] in('forged','altered','misdated','authorship') and not o.get('speaker'): e(w,'who says it? speaker')
            if t=='primary_source' and o.get('claim') and o.get('event'): e(w,'it backs a claim or an event: one row for each')
            if t=='place_relation':
                if bool(o.get('other_place'))==bool(o.get('collective')): e(w,'with what? other_place, or collective (a court, a lord, a chapter): one of the two')
                if o.get('collective') and kind(o['collective'])!='collectives': e(w,'collective does not exist: '+o['collective'])
                if o.get('event') and kind(o['event'])!='events': e(w,'event does not exist: '+o['event'])
                if norm(o.get('other_place') or '')==norm(o['place']): e(w,'a place has no relation with itself')
                if not(o.get('words') or o.get('our_words')): e(w,'what does the document say? "words", or "our_words" if they cannot be copied')
                if o['sure'] not in(1,2,3): e(w,'sure is 1, 2 or 3')
                if not o.get('date'): a(w,'without date: when was it so? "1659-11-07.." is from that day on, "1512" says only that it was so in 1512')
            if t in('place_name','place_relation'):
                if o.get('date_end') and not o.get('date'): e(w,'date_end without date')
                words(o,w,src=o.get('source'))
            if t in('institution','institution_relation','institution_power','institution_act','source_maker'):
                for z,k_ in(('collective','collectives'),('institution','collectives'),('other','collectives'),('event','events'),('rule_event','events'),('person','persons')):
                    if o.get(z) and kind(o[z])!=k_: e(w,f'{z} does not exist in {k_}: {o[z]}')
                if 'sure' in S[t] and o['sure'] not in(1,2,3): e(w,'sure is 1, 2 or 3')
                if o.get('date_end') and not o.get('date'): e(w,'date_end without date')
                if t in('institution_relation','institution_power') and not(o.get('words') or o.get('our_words')): e(w,'what does the source say? "words", or "our_words" if they cannot be copied')
                if t!='institution': words(o,w,src=o.get('source'))
            if t=='institution_relation':
                r=o['relation']; need='place' if r in('seat_at','jurisdiction_over') else 'matter' if r=='jurisdiction_in' else 'other'
                if not o.get(need) or sum(bool(o.get(z)) for z in('other','place','matter'))!=1: e(w,f'{r} goes with "{need}", and with nothing else')
                if o.get('other')==o['institution']: e(w,'a body has no relation with itself')
                if not o.get('date'): a(w,'without date: when was it so?')
            if t=='institution_act':
                if bool(o.get('claim'))==bool(o.get('event')): e(w,'what it did: a claim or an event, one of the two')
                if not any(o.get(z) for z in('institution','body_named','person','person_named','office')): e(w,'who? institution, or body_named with the words of the paper, or whoever acted for it')
                if o['basis']=='in_the_words' and not o.get('words'): e(w,'in_the_words: copy them in "words"')
                if o['basis']!='in_the_words' and o['sure']==3: e(w,'sure 3 is only for what the words say')
            if t=='source_maker':
                if bool(o.get('institution'))==bool(o.get('kind')): e(w,'institution, or only its kind if we do not know which one: one of the two')
                if o['basis']=='from_the_shelfmark' and o['sure']==3: e(w,'from_the_shelfmark is a guess: sure is 1 or 2')
            if t=='rule_invoked':
                if o.get('claim') and o.get('event'): e(w,'it is invoked in a claim or in an event: one row for each')
                if o['given_as']=='copied' and not o.get('words'): e(w,'the document copies the rule: put what it orders in "words", as it stands there')
                if o['given_as']=='summarised' and not(o.get('words') or o.get('our_words')): e(w,'the document says what the rule orders: "words", or "our_words"')
                if o['given_as']=='named_only' and(o.get('words') or o.get('our_words')): e(w,'named_only: the document does not say what the rule orders. If it does, it is copied or summarised')
                if o['rule_read']=='read' and not(o.get('rule_source') or o.get('rule_event')): e(w,'you have read the rule: where? rule_source, or rule_event')
                if o['rule_read']=='read' and o.get('only_known_from_this_side'): e(w,'a rule that we have read is not known only through one party')
                if o.get('rule_event') and kind(o['rule_event'])!='events': e(w,'rule_event must be an event')
                words(o,w,src=o.get('source'))
            if t in('group_basis','group_consequence','group_attribute'):
                if sum(bool(o.get(z)) for z in('claim','event','argument'))!=1: e(w,'where is it said? One of: claim, event, argument')
                if o.get('argument') and not ARG_ID.fullmatch(o['argument']): e(w,'argument must be AG-…')
                if not o.get('group') and not o.get('group_named'): e(w,'which group? group, or group_named if our list has no code for it (as for a name of the other side: "castellano")')
                if o['speaker']=='researcher': e(w,'this table holds what speakers say. What we conclude goes in "grounds" of a claim, with speaker researcher')
                if o.get('basis')=='sex' and o['speaker'] in V.MODERN: e(w,'sex as a reason must be said by a voice of the period')
                if o['sure'] not in(1,2,3): e(w,'sure: 1, 2 or 3')
                if o.get('found_by') not in(None,1,2,3): e(w,'found_by: how many independent readers, 1 to 3')
                if o['told']=='inferred' and not o.get('note'): e(w,'inferred: the note says what in the words leads to it')
                if o['told']=='in_the_name' and not o.get('group_named'): e(w,'in_the_name: which name? group_named')
                if o.get('basis')=='other' and not o.get('note'): e(w,'other: the note says what it is')
                if o.get('group_named') and norm(o['group_named']) not in norm(o['words']) and not o.get('note'): a(w,'group_named is not inside the words: is it the name that this speaker uses here?')
                words(o,w,src=o.get('source'))
            if t=='basis_reading':
                about=[o.get(k) for k in('claim','event','argument') if o.get(k)]
                if len(about)!=1: e(w,'a reading for the basis belongs to one claim, one event or one argument')
                if not(o.get('group') or o.get('group_named')): e(w,'which group? group, group_named or both')
                found=[g for g in d.get('group_bases') or [] if about and about[0] in(g.get('claim'),g.get('event'),g.get('argument')) and not(g.get('group') and o.get('group') and g['group']!=o['group'])]
                if o['result']=='said' and not found and not o.get('same_words_as') and not(about and (ANY_ID.fullmatch(about[0]) or ARG_ID.fullmatch(about[0]))): e(w,'result said, and no row of group_bases in this batch for it. Add the row, or name in same_words_as the claim that has it')   # for what is already in the database, the row may be in an earlier batch: build.py looks for it
                if o['result']=='silent' and found: e(w,'result silent, and there is a basis for it. Which of the two?')
                if o.get('same_words_as') and o['same_words_as'] in about: e(w,'same_words_as names another claim, not itself')
                if o['result']=='unclear' and not o.get('note'): e(w,'result unclear: the note says what the doubt is')
            if t=='group_attribute':
                if o['stance']=='denied' and not o.get('of_whom'): e(w,'a trait is denied. Of whom? of_whom: all (none of them is so), not_all (some are), these (only those spoken of)')
                if o['told']=='in_the_name': e(w,'a trait is stated or inferred. If the name itself says what makes them so, it is a basis')
            if t=='group_consequence':
                KK=[x.get('key') for x in d['group_consequences'] if x.get('key')]
                if o.get('key') and KK.count(o['key'])>1: e(w,'key repeated: '+o['key'])
                if (o['stance']=='undone')!=bool(o.get('undoes')) and not o.get('note'): e(w,'undone and undoes go together. If what it takes back has no row, say so in the note')
                if o.get('undoes') and (o['undoes'] not in KK or o['undoes']==o.get('key')): e(w,'undoes: the key of another consequence of this batch')
                if o['told']=='in_the_name': e(w,'a consequence is stated or inferred')
                if o.get('basis_words'): words({'words':o['basis_words']},w,src=o.get('source'))
            if t=='reading':
                if o.get('copied')=='whole' and o.get('not_copied'): e(w,'copied whole, and yet something was not copied: which of the two?')
                if o.get('copied') in('extract','summary') and not o.get('not_copied'): e(w,'not_copied: which part was not copied, and what it holds')
            if t=='search':
                if not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,60}',o['id']): e(w,'id: lower case, figures and hyphens')
                try: parse_date(o['period'])
                except Exception as x: e(w,f'period: {x}')
                if o['chosen_by']=='word' and not o.get('terms'): e(w,'chosen by a word: which words? terms')
                if any(o.get(z) is None for z in('units_total','units_read')) and not o.get('count_note') and o['status']!='not_searched': e(w,'units_total and units_read, or count_note to say that it is not known and why')
                if (o.get('units_total') is not None or o.get('units_read') is not None) and not o.get('unit'): e(w,'unit: what was counted (issues, images, files)')
                Q=[o.get(z) for z in('units_with_findings','units_read','units_total')]; Q=[z for z in Q if isinstance(z,(int,float))]
                if Q!=sorted(Q) or any(z<0 or z!=int(z) for z in Q): e(w,'the counts are whole numbers, and there cannot be more with findings than read, nor more read than there are')
            if t=='primary_source' and not o.get('reference') and not o.get('primary_source'): e(w,'which document? reference, or primary_source')
            if t=='primary_source' and o.get('primary_source')==o['source']: e(w,'a document is not the source of itself')
            if t=='source_remark' and o['kind']=='copy' and not o.get('other_source'): e(w,'copy needs other_source')
    for r in has:   # words in a block quotation without «» are not taken as copied until somebody declares the block
        try: B_=PS.spans(r)[3]
        except Exception: B_=[]
        for i,h in enumerate(J):
            if h.get('quote') and PS.clean(h['quote']) and any(PS.clean(h['quote']) in b for b in B_) and not PS.declared(r,PS.clean(h['quote'])): a(f'claims[{i}]','the quotation stands in an indented block without «»: put the marks in the report, or declare the block in data/passages/declared-blocks.json. Until then it waits as unverified'); break
    for i,h in enumerate(J): quote(h.get('quote'),f'claims[{i}] {h.get("subject")}',h.get('source'))
    for k,o in X.items():
        quote(o.get('quote'),'events.'+k,o.get('source')); [quote(m.get('quote'),f'events.{k}.impacts[{i}]') for i,m in enumerate(o.get('impacts') or []) if isinstance(m,dict)]
    return E,A
def collections_dd(f):
    import collections; return collections.defaultdict(f)
def parse_ok(s):
    try: parse_measure(s); return True
    except Exception: return False
if __name__=='__main__':
    bad=0
    for p in sys.argv[1:]:
        try: d=read_json(p)
        except Exception as x: print(p,'unreadable JSON:',x); bad=1; continue
        E,A=validate(d,p)
        print(f'{p}: {len(E)} errors, {len(A)} warnings | '+', '.join(f'{len(d.get(k) or [])} {k}' for k in('sources','persons','collectives','events','claims')) if isinstance(d,dict) else p)
        for n,L in(('ERROR',E),('warning',A)):
            for x in L[:40]: print('  '+n,x)
            if len(L)>40: print(f'  … and {len(L)-40} more')
        bad|=bool(E)
    sys.exit(bad)
