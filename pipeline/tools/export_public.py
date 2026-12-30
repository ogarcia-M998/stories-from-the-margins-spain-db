#!/usr/bin/env python3
"""The public copy, made by the program from the finished database and never by hand.
  python3 tools/export_public.py <new folder>
- Every person keeps their name, as the documents give it, victims included (a rule of the project since 24 December 2026). Nothing is covered.
- Only the tables and columns in PUBLIC leave. What stays inside is how we work (batches, reports, leads), not what the documents say. The corrections do leave: a reader must be able to see what a record said before and why it changed, and tools/no_worse.py needs them.
- The text of a modern edition or study is somebody else's: only the reference leaves (`text_state`).
- Identifiers are those of the working database.
The database inside is not touched."""
import sys,os,csv,io,shutil,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import sqlite3,vocabulary as V_,schema_def as D_
PUBLIC=dict(
actors='id kind form label label_en label_status name sex level study groups active_from active_to verification n_sources disputed summary_es summary_en life_story_es life_story_en translation_status not_to_confuse_with birth_from birth_to birth_basis death_from death_to death_basis life_id type place place_id date_text date_from date_to source_id standing institution_kind institution_unit institution_note_es institution_note_en',
lives='id main_person_id name probability reason n_persons decided_on',life_persons='life_id person_id position is_main probability linked_to link_probability arguments',life_clashes='life_id kind person_id other_person_id claim_id other_claim_id note found_by',
redirects='record_id person_id entity_id kind',names='actor_id person_id wording type source_id source_basis speaker date_text doubtful search_key loose_key',
events='id title_es title_en type subtype freedom date_text sort_date date_from date_to date_end_to date_kind date_disputed place place_id place_role place_affected place_affected_id place_disputed reality concerns concerns_because offences speaker level description_es description_en translation_status source_id page method status standing n_versions response',
claims='id subject predicate object value term term_unconfirmed contrast sort_date tie_kind date_text date_from date_to date_kind date_end date_end_to date_said said_from said_to date_as_written calendar date_basis sequence presence journey duration place_words place_text place_id place_confidence source_id page method reading_confidence interpretation_confidence modality speaker speaker_id speaker_name on_behalf_of coercion stance grounds said_in decided_by basis probability arguments status undermined standing evidence reason alternative_reading assumed made_by voice why heard_from',
claim_links='claim_id relation other_id',place_readings='claim_id place_text place_id confidence reason',offences='claim_id code words our_words act degree derived',outcomes='claim_id code date_text words our_words derived',
penalties='claim_id kind amount quantity_min quantity_max unit each joint state condition words our_words derived',harms='claim_id code words our_words',claim_codes='claim_id code figure words',claim_trades='claim_id code basis',unverified_quotes='claim_id event_id source_id page why',support_gaps='claim_id code decided_by report',translations='text_es text_en status kind',
money='id claim_id counterpart collected_by paid_by kind direction amount quantity_min quantity_max unit system system_inferred uncertain per each times for_how_many payment asset part of_sex joint words our_words',
measures='id claim_id aspect amount quantity_min quantity_max unit uncertain origin formula per sex part out_of out_of_min out_of_max out_of_id words our_words',
event_groups='event_id group_code basis named_by',
event_impacts='id event_id group_code applies_to_sex compared_with domain direction mechanism grounds speaker scope_ordered scope_documented basis target agent agent_kind',
sources='id shelfmark title type date date_from date_to url pares_id variants reuse credit found_by role role_from',source_read_in='source_id read_in_source_id',primary_sources='claim_id event_id source_id primary_source_id reference page url stated_by note',passages='id source_id read_in_source_id text languages words_by read_from edition_id file_order',passage_locations='passage_id page folio image_from image_to position hand transcription_rules reader read_on',
passage_links='passage_id claim_id event_id impact relation words words_en page names_person',passage_checks='passage_id second_passage_id blind result differing_words preferred_passage_id checked_on',place_wordings='wording n place_id confidence reason',places='id name name_en type province province_en region region_en country country_en lat lon radius_km checked',cases='measure code amount quantity_min quantity_max unit detail joint derived words our_words who_id who_kind sex event_id event_found_by_us date_from date_to office office_basis papers_of claim_id source_id page status standing modality speaker voice stance',
event_sizes='event_id aspect unit per sex reach lowest highest open_below open_above approximate different_figures speakers sources origins state',
vocabulary='vocabulary code label_en label_es definition_en family',
groups='code name_en name_es definition_en definition_es not_included_en not_included_es who_uses_the_word_en who_uses_the_word_es reviewed',searches='id question where_searched series territory date_from date_to route terms units_total units_read units_with_findings chosen_by unit count_note status limits',
stops='who_id who_kind position order_from meaning was_there stance date_text date_from date_to began_by date_kind date_said sequence duration journey place_words place_text place_id place place_type lat lon radius_km place_confidence is_one_of_rival_places meaning_assumed event_id claim_id source_id page modality status standing speaker_label voice stands',
route_steps='who_id who_kind track from_position to_position from_place to_place from_place_id to_place_id from_lat from_lon to_lat to_lon from_meaning to_meaning from_date to_date to_date_from to_date_to how draw another_stop_may_fall_between weakest_presence lowest_place_confidence meaning_assumed same_record from_claim_id to_claim_id',
life_stops=None,life_route_steps=None,
argument_texts='id batch position source_id images speaker_label speaker_persons composed_by reaches_us kind for_whom to_whom date_text date_from date_to place place_id answers reasons discourse discourse_sure discourse_why_es discourse_why_en asks_es asks_en note_es note_en',
arguments='id batch position text_id source_id image words gist_es gist_en group_named kind side act even_if sure found_by differences note_es',argument_links='id from_id to_id kind basis found_by note_es',
argument_readings='id argument_ids level does_es does_en against_es against_en would_disprove_es would_disprove_en reader read_on state checked_by checked_on',
corrections='about what before after cause reason corrected_on',
readings='source_id images_read images_not_read not_found copied not_copied reader read_on',group_bases='claim_id event_id argument_id source_id page group_code group_named basis words told use speaker speaker_name sure found_by note',group_consequences='id claim_id event_id argument_id source_id page group_code group_named domain direction words told stance even_if undoes_id basis_words speaker speaker_name act_by only_known_from_this_side sure found_by note',basis_readings='claim_id event_id argument_id source_id group_code group_named result words_seen same_words_as found_by note',group_attributes='claim_id event_id argument_id source_id page group_code group_named what_es what_en words told stance of_whom speaker speaker_name sure found_by note',rules_invoked='claim_id event_id source_id page rule rule_event_id rule_source_id given_as rule_read words our_words invoked_by invoked_by_name only_known_from_this_side note',place_names='id place_id place_text name language kind date_text date_from date_to date_kind date_end date_end_to source_id page words note',place_relations='id place_id place_text relation other_place_id other_text collective_id date_text date_from date_to date_kind date_end date_end_to event_id source_id page words our_words sure note',source_remarks='source_id kind value other_source_id words speaker reason',
works='id batch position title part_of author form language written first_printed dates_note_es truth discourse read read_note_es groups summary_es summary_en refers_to',
work_editions='id batch position work_id title place printer year edition_kind url page_images_es opened_on read_from reuse holder note_es source_id',
characters='id batch position work_id name other_names kind sex age groups summary_es summary_en pages turns_out_es turns_out_en real_actor_id real_person_id real_person_basis_es',
episodes='id batch position work_id story_order title_es title_en what_es what_en by_ids to_ids acts place place_kind place_role place_id story_time pages passage_ids',
portrayals='id batch position work_id passage_id words voice_in_work speaker_id speaker_es about_ids groups group_named race_word name_use attributes bases gist_es gist_en sure found_by note_es',
saying_texts='id batch position source_id edition_id passage_ids work_passage_ids readers reader read_on note_en',sayings='id text_id position inside_id words force obtained grammatical_voice answers_id',saying_roles='saying_id role position who who_id who_group',
statements='id scope subject subject_ids subject_group subject_statement_id relation object object_ids object_group object_statement_id kind holds norm amount pieces ideas from_id from_denied to_id to_denied',
stances='id text_id position saying_id statement_id stance words claim_id',stance_records='stance_id record_id how text_id',stance_markers='id text_id words effect stance_id reach',idea_words='text_id statement_id idea word against',trait_ideas='record_id words idea against reader read_on',
interpretations='id text_id position about_id says_en why_en sure rule_en response accepts_how words reader read_on state checked_by checked_on',unknowns='id text_id position about_id what_en mark note_en',question_replies='id text_id position question_id asked_en asker asked asked_who_id answer_id met told_by words reader read_on note_en',voices='id source_id work_id speaker name_es name_en stands year through_es through_en why_en reader read_on',voice_sides='voice_id group_code stands why_en reader read_on',voice_people='voice_id who_id how why_en reader read_on',profiles='id about_id aspect phase value words why_en reader read_on',judgements='id record_id words matter value reading_1 reading_2 covers why_en reader read_on',phrase_groups='id record_id words group_code about why_en reader read_on',reading_pass='id source_id work_id section answer why_en reader read_on',passages_left_out='passage_id why like_id note_en reader read_on',samples='id name_en name_es unit_en population size list_en list_url list_taken_on left_out_en rule_en rule_es seed drawn_on limits_en limits_es',sample_places='id sample_id position how classes drawn_ref drawn_shelfmark drawn_title drawn_dates read_ref read_shelfmark read_title read_dates why_empty_en source_id',   # who says what: apart from the claims. Before them, literary works: their books are among the sources and their words among the passages, and their characters and scenes are apart from persons and events
institution_relations='id institution_id relation other_id place_id place_text matter date_text date_from date_to date_kind date_end date_end_to event_id source_id page words our_words sure note',institution_powers='id institution_id power stance over_whom limits date_text date_from date_to date_kind date_end date_end_to rule_event_id source_id page words our_words sure note',institution_acts='id claim_id event_id institution_id body_named office person_id person_named role basis source_id page words our_words sure note',institution_mentions='institution_id field record_id words',page_numbers='source_id page counts how printed in_file',source_makers='source_id institution_id kind role basis words sure note',   # institutions: what a collective is as a court, a council or a parish
meta='key value')
# every identifier that leads to another. People: all their records, also those joined to nobody. Events, collectives and places: only those that were joined, because the rest are what they always were
REDIRECTS="(SELECT id record_id,person_id,person_id entity_id,'person' kind FROM records UNION ALL SELECT v.id,NULL,v.entity_id,n.kind FROM versions v JOIN entities n ON n.id=v.entity_id WHERE v.id<>v.entity_id"+''.join(f" UNION ALL SELECT '{a}',NULL,id,'place' FROM places WHERE id='{b}'" for a,b in JOINED_PLACES.items())+')'
FROM=dict(claims='(SELECT claims.*,'+D_.voice('claims')+' voice FROM claims)',event_sizes='v_event_size_range',redirects=REDIRECTS,stops='stops',route_steps='route_steps',life_stops='life_stops',life_route_steps='life_route_steps')
PUBLIC['life_stops']=PUBLIC['stops']+' person_id'; PUBLIC['life_route_steps']=PUBLIC['route_steps']+' from_person_id to_person_id rests_on_join'
def make(db):
    """-> ({path: text}, counts)"""
    c=sqlite3.connect('file:'+db+'?mode=ro',uri=True); c.row_factory=sqlite3.Row; q=lambda s:c.execute(s).fetchall(); n=collections.Counter(); rows={}
    barred={r[0] for r in q("SELECT p.id FROM passages p JOIN sources s ON s.id=p.source_id WHERE s.reuse='link_only' OR p.read_from='edition_or_study'")}   # somebody else's edition: only the reference
    shut={r[0] for r in q("SELECT id FROM sources WHERE reuse='link_only'")}
    shut_works={r[0] for r in q("SELECT id FROM work_editions WHERE reuse='link_only'")}; barred|={i for i,e in q('SELECT id,edition_id FROM passages WHERE edition_id IS NOT NULL') if e in shut_works}   # by the edition of each work: in one volume, a closed work closes no other
    shut_texts={i for i,s,e,p in q('SELECT id,source_id,edition_id,passage_ids FROM saying_texts') if s in shut or e in shut_works or barred&set(json.loads(p or '[]'))}   # broken down from somebody else's edition: what is said stays, its words do not
    shut_stances={r[0] for r in q('SELECT id,text_id FROM stances') if r[1] in shut_texts}
    shut_records={i for r in q('SELECT claim_id,event_id,argument_id,source_id FROM group_attributes') if r[3] in shut for i in r[:3] if i}
    closed={r[0] for r in q("SELECT work_id FROM work_editions WHERE reuse='link_only'")}; shut_who={r[0] for r in q('SELECT id,source_id,work_id FROM voices')+q('SELECT id,NULL,work_id FROM characters') if r[1] in shut or r[2] in closed}   # their words come from somebody else's edition
    for t,cols in PUBLIC.items():
        rows[t]=[]
        for r in q(f'SELECT {",".join(chr(34)+x+chr(34) for x in cols.split())} FROM {FROM.get(t,t)}'):
            x={k:v for k,v in dict(r).items() if v not in(None,'')}
            if t=='passages':
                x['text_state']='left_out_belongs_to_somebody_else' if x['id'] in barred else 'as_transcribed'
                if x['id'] in barred: x.pop('text',None); n["passages without their text: the edition is somebody else's"]+=1
            if t in('arguments','source_remarks','rules_invoked','place_names','place_relations','institution_relations','institution_powers','institution_acts','source_makers','group_bases','group_consequences','group_attributes') and x['source_id'] in shut: x.pop('words',None); x.pop('basis_words',None)
            if t=='trait_ideas' and x['record_id'] in shut_records: x.pop('words',None)
            if t=='profiles' and x['about_id'] in shut_who: x.pop('words',None)
            if t in('phrase_groups','judgements') and (x['record_id'] in shut_records or x['record_id'] in shut_stances): x.pop('words',None)
            if t in('sayings','stances','stance_markers','interpretations','idea_words','question_replies') and x['text_id'] in shut_texts: x.pop('words',None); x.pop('word',None)
            if t=='passage_links' and x['passage_id'] in barred: x.pop('words',None); x.pop('words_en',None)
            rows[t].append(x)
    line=lambda x:json.dumps(x,ensure_ascii=False)+'\n'
    F={f'tables/{t}.jsonl':''.join(sorted(map(line,R)) if t not in('stops','route_steps','life_stops','life_route_steps') else [line(x) for x in sorted(R,key=lambda x:(x['who_id'],x.get('track') or '',x.get('position') or x.get('from_position') or 0,line(x)))]) for t,R in rows.items()}
    def sheet(head,R): s=io.StringIO(); w=csv.writer(s,lineterminator='\n'); w.writerow(head); w.writerows(sorted(R,key=repr)); return s.getvalue()
    F['graph/nodes.csv']=sheet(['id','kind','label'],[[x['id'],x['kind'],x['label']] for x in rows['actors']]+[[x['id'],'event',x['title_es']] for x in rows['events']])
    F['graph/edges.csv']=sheet(['source','type','target','value','kind','basis','probability','status','standing','speaker','claim_id','source_id'],[[x['subject'],x['predicate'],x['object'],x.get('value'),x.get('tie_kind'),x.get('basis'),x.get('probability'),x['status'],x['standing'],x.get('speaker'),x['id'],x.get('source_id')] for x in rows['claims'] if x.get('object')])
    n['people']=sum(x['kind']=='person' for x in rows['actors']); n['people with a name']=sum('name' in x for x in rows['actors']); n['collectives']=len(rows['actors'])-n['people']; return F,n
EXTRA=dict(passages=['text_state'])   # said by this program, not by the database
def declared(t,cols):
    """The key of a table and its joins, for the SQLite file: any program that opens it can then see how the tables connect. Only what is published: a key with a hidden column, or a join to a table that stays inside, is not declared."""
    d=D_.TABLES.get(t) or dict(pk=['record_id'] if t=='redirects' else [],columns=[dict(name='person_id',fk=('actors','id'))] if t=='redirects' else [])
    return ([] if not d['pk'] or set(d['pk'])-set(cols) else ['PRIMARY KEY ('+','.join(f'"{k}"' for k in d['pk'])+')'])+[f'FOREIGN KEY ("{x["name"]}") REFERENCES "{x["fk"][0]}"("{x["fk"][1]}")' for x in d['columns'] if x['fk'] and x['name'] in cols and (x['fk'][0]=='entities' or x['fk'][1] in PUBLIC.get(x['fk'][0],'').split())]
def database(path,F):
    """The same rows as the files, in one SQLite file, with every view and example query that still works without the hidden columns, and a dictionary of what is here. Nothing enters that is not already in the files."""
    import queries
    c=sqlite3.connect(path); c.execute('PRAGMA page_size=4096'); T={}
    for f,b in sorted(F.items()):
        if not f.endswith('.jsonl'): continue
        t=f.split('/')[-1][:-6]; R=[json.loads(l) for l in b.splitlines()]; cols=PUBLIC[t].split()+EXTRA.get(t,[]); ty={x['name']:D_.SQLTYPE[x['type']] for x in D_.TABLES.get(t,{}).get('columns',[])}
        c.execute(f'CREATE TABLE "{t}" ('+','.join(f'"{k}" {ty.get(k,"")}'.strip() for k in cols)+''.join(','+x for x in declared(t,cols))+')'); T[t]=cols
        c.executemany(f'INSERT INTO "{t}" VALUES ('+','.join('?'*len(cols))+')',[[json.dumps(x.get(k),ensure_ascii=False) if isinstance(x.get(k),(list,dict)) else x.get(k) for k in cols] for x in R])
    c.execute('CREATE TABLE entities ("id" TEXT,"kind" TEXT,"label" TEXT,PRIMARY KEY ("id"))'); c.execute("INSERT INTO entities SELECT id,kind,label FROM actors UNION ALL SELECT id,'event',title_es FROM events"); T['entities']=['id','kind','label']
    for t,k in [(t,'id') for t in T if 'id' in T[t] and declared(t,T[t])[:1]!=['PRIMARY KEY ("id")']]+[(t,'claim_id') for t in T if 'claim_id' in T[t]]+[('claims','subject'),('claims','object'),('claims','source_id'),('stops','who_id'),('life_stops','who_id'),('life_route_steps','who_id'),('stops','place_id'),('route_steps','who_id'),('names','actor_id'),('names','person_id'),('actors','kind'),('actors','institution_kind'),('passage_locations','passage_id'),('passage_links','passage_id'),('event_groups','group_code'),('cases','who_id'),('claim_trades','code')]: c.execute(f'CREATE INDEX "{t}_{k}" ON "{t}"("{k}")')
    saved={v:t for v,(t,_) in D_.SAVED.items()}; left=[]; V={}
    for v,(d,s) in {**D_.VIEWS,**D_.PUBLIC_VIEWS}.items():
        try:
            s=s.replace("(SELECT MIN(rtrim(rtrim(r.batch,'0123456789'),'-')) FROM records r WHERE r.person_id=p.id)","json_extract(p.study,'$[0]')").replace("(SELECT MIN(rtrim(rtrim(r.batch,'0123456789'),'-')) FROM versions r WHERE r.entity_id=k.id)",'NULL')   # here the area is the study through which the person was reached
            s=re.sub(r'\b([a-z])\.(?:batch|report|words_by_basis)\b(?! )',r'NULL',re.sub(r'\b([a-z])\.(batch|report|words_by_basis)\b(?= FROM)',r'NULL \2',re.sub(r'(?<=,)([a-z])\.(batch|report|words_by_basis)(?=,)',r'NULL \2',s)))   # how we work, not what the documents say
            c.execute(f'CREATE VIEW {v} AS '+(f'SELECT * FROM {saved[v]}' if saved.get(v) in T else s)); c.execute(f'EXPLAIN SELECT * FROM {v}'); V[v]=d
        except sqlite3.OperationalError as x: c.execute(f'DROP VIEW IF EXISTS {v}'); left.append((v,str(x)))
    works=[]
    for part,title,why,s in queries.Q:
        try: c.execute('EXPLAIN '+s,{k:'' for k in re.findall(r':(\w+)',s)}); works.append((part,title,why,s))
        except sqlite3.OperationalError as x: left.append((title,str(x)))
    lost=collections.Counter((r[0],r[2]) for r in c.execute('PRAGMA foreign_key_check'))
    if lost: raise SystemExit(f'the public copy has joins that lead nowhere: {dict(lost)}')
    c.commit(); c.execute('ANALYZE'); c.commit(); c.execute('VACUUM'); c.close()
    joined='one person, event, collective or place' if 'entity_id' in T['redirects'] else 'one person'   # up to 6.0.93 only people were there
    o=['# What is in this public copy','','`marginalia-public.sqlite` holds the same rows as `tables/*.jsonl`, with views and indexes. Every person appears with the names that the documents give. `text_state` says whether the text of a passage is here, or was left out because it belongs to a modern edition or study.','','Two cautions before counting: this is what we have read, not a sample of the past; and a name in `groups` or `v_group_claims` is what somebody called somebody.','',
     '## Identifiers','',f'The same thing has the same identifier in every copy, also when its texts change. When two records are found to be {joined}, the old identifier leads to the new one in `redirects`. What is withdrawn as a mistake disappears.','',
     '## How to search a name in any spelling','','`names.search_key`: small letters, no accents, one space between words. `names.loose_key` puts old spellings together. To compare, do the same to what the reader types: first small letters without accents, with ç read as z; then these replacements, in this order; then double letters become one.','','```']+[f'{a}  ->  {b!r}' for a,b in LOOSE_RULES]+['```','','For example: '+'; '.join(f'"{x}" gives `{loose(x)}`' for x in('Joseph Cortés','Ximénez','Catharina Bonnín','Hernández'))+'. It finds candidates; it proves nothing.','']
    for t,cols in sorted(T.items()):
        full=D_.TABLES.get(t) or {}; ds={x['name']:x['description'] for x in full.get('columns',[])}
        o+=[f'## {t}','',full.get('description') or dict(redirects='Every record identifier with the person it belongs to today.' if 'entity_id' not in cols else 'From every old identifier to the one in use, `entity_id`. For people it has every record, and `person_id` says the same as `entity_id`. For events, collectives and places it has only those that were joined to another, and `person_id` is empty. `kind`: person, event, collective or place.',stops='The places of each person, group and event: the view v_stops, saved.',route_steps='The steps between places: the view v_route_steps, saved.',cases='Charges, endings, punishments and harms in one list: the view v_cases, saved.',event_sizes='How big each event was, by whoever says it: the view v_event_size_range, saved.').get(t,''),'']+[f'- `{k}`'+(f': {ds[k]}' if ds.get(k) else '') for k in cols]+['']
    o+=['## Views','']+[f'- `{v}`: {d}' for v,d in V.items()]+['','## Example queries that run here','']
    for part,title,why,s in works: o+=[f'### {title}','',why,'','```sql',s,'```','']
    o+=['## Not in the public copy','','These need columns about how we work, which only matter to whoever works on the database:','']+[f'- {x}' for x,_ in left]
    return '\n'.join(o)+'\n',len(V),len(works),left
BIG=50_000_000   # GitHub warns at 50 MB and refuses a file over 100
CUT_AT={'tables/translations.jsonl':[f'{{"text_es": "{w}' for w in('En la','Médico','despu')]}
def parts(F,big=BIG):
    """The files as they are written: a table that is too long for one goes in several, tables/claims.1.jsonl, claims.2.jsonl… A row is always in the same part, by the first figure of the identifier it begins with, so a new
    release does not move the rows about. Put one after another, the parts are the table: tools/packed.py reads them so."""
    O={}
    for f,b in F.items():
        size=len(b.encode())
        if not f.endswith('.jsonl') or size<=big: O[f]=b; continue
        if f in CUT_AT:   # its rows begin with a text and not with an identifier: they are in the order of the alphabet, and each part begins at a fixed point of it
            L=[x+'\n' for x in b.split('\n')[:-1]]; P=[[] for _ in range(len(CUT_AT[f])+1)]; [P[sum(l>=c for c in CUT_AT[f])].append(l) for l in L]
            if ''.join(l for q in P for l in q)!=b: raise SystemExit(f'{f}: the parts do not give the table again')
            O.update({f'{f[:-6]}.{i}.jsonl':''.join(q) for i,q in enumerate(P,1)}); continue
        n=4 if size<3*big else 16; P=[[] for _ in range(n)]; L=[(re.match(r'\{"\w+": ?"([A-Z]+)-([0-9a-f])',x),x+'\n') for x in b.split('\n')[:-1]]   # not splitlines: it also cuts at signs that a text may hold
        most=collections.Counter(m[1] for m,_ in L if m).most_common(1)[0][0] if L[0][0] else ''   # stops holds people, events and collectives: people are divided, and the few others go in the part beside them
        for m,l in L:
            if not m: raise SystemExit(f'{f} is too long for one file, and its rows do not begin with an identifier: say in parts() how to divide it')
            P[int(m[2],16)*n//16 if m[1]==most else 0 if m[1]<most else n-1].append(l)
        if ''.join(l for p in P for l in p)!=b: raise SystemExit(f'{f}: the parts do not give the table again')
        O.update({f'{f[:-6]}.{i:0{len(str(n))}d}.jsonl':''.join(p) for i,p in enumerate(P,1)})
    return O
def main(a):
    if not a or a[0].startswith('--'): sys.exit(__doc__)
    out=os.path.abspath(a[0]); db=BASE+'generated/marginalia.sqlite'
    if os.path.exists(out) and os.listdir(out): sys.exit('NOTHING WAS WRITTEN: that folder is not empty. Give a new one, so that nothing old stays behind.')
    want=read_json(BASE+'schema/release.json')['release']; has=sqlite3.connect('file:'+db+'?mode=ro',uri=True).execute("SELECT value FROM meta WHERE key='release'").fetchone()[0]
    if has!=want: sys.exit(f'NOTHING WAS WRITTEN: the database was built as release {has} and schema/release.json says {want}. Run build.py first.')
    F,n=make(db); print(json.dumps(n,indent=1,ensure_ascii=False))
    tmp=out+'.part'; shutil.rmtree(tmp,ignore_errors=True)
    W=parts(F)
    for f,b in W.items(): os.makedirs(os.path.dirname(f'{tmp}/{f}'),exist_ok=True); open(f'{tmp}/{f}','w',encoding='utf-8').write(b)
    text,nv,nq,left=database(tmp+'/marginalia-public.sqlite',F); open(tmp+'/DICTIONARY.md','w',encoding='utf-8').write(text); print(f'SQLite file: {nv} views and {nq} example queries work; left out: '+'; '.join(f'{x} ({y})' for x,y in left))
    if os.path.isdir(out): os.rmdir(out)
    os.replace(tmp,out); print('written',len(W),'files'); return 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
