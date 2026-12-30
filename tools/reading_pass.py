"""One pass over each text: everything that a reader has to consider, so that nobody has to go back to the document to fill a table.

SECTIONS is the only list. docs/READING_PASS.md, the codes pass_section and the check (tools/check_pass.py) come from it. A new table, a new block of a
batch, a new predicate or a new field of a claim has to be put here, or in OUTSIDE or ORDINARY, in the same change: the tests stop if it is not.
Each section has: its code; whether it is asked of a document, of a literary work or of both; the question, in English and Spanish; the tables it fills;
and how the program sees that something was entered:
  c:predicate,…   a claim with one of those predicates      c.field   a claim with that field      e, e.field   an event, or a field of it
  b:block         a row of that block of the batch           A S W     arguments.json, sayings.json and works.json: a block, or block.field
A second-reader section may wait: it needs somebody who has not seen the first judgement. No other may."""
import glob,json,os,re
# code | for | question | in Spanish | tables | how it is seen | second
SECTIONS=[dict(zip(('code','of','en','es','tables','seen','second'),[x.strip() for x in l.split('|')]+[''])) for l in '''
words | both | What does the text say, word for word? What was read, and what was not? | ¿Qué dice el texto, palabra por palabra? ¿Qué se leyó y qué no? | sources readings passages passage_locations passage_links work_editions | b:passages b:readings W:passages
paper | document | Who wrote the document, asked for it, published it or keeps it? | ¿Quién escribió el documento, lo pidió, lo publicó o lo guarda? | source_makers | b:source_makers
about_paper | document | Does anybody say that the document is a copy, forged or misdated? Which documents does it cite or rest on? | ¿Dice alguien que el documento es copia, falso o de otra fecha? ¿Qué documentos cita o en cuáles se apoya? | source_remarks primary_sources | b:source_remarks b:primary_sources
people | document | Who is named or described, also as witness, clerk, neighbour or child, and under which names? | ¿Quién aparece, con nombre o descrito, también testigos, escribanos, vecinos o niños, y con qué nombres? | actors names records entities | c:* c:member_of,part_of
life | document | Birth, baptism, age, marriage, death; where they come from and where they are vecinos? | Nacimiento, bautismo, edad, matrimonio, muerte; ¿de dónde vienen y de dónde son vecinos? | claims | c:birth,baptism,marriage,death,burial,age,native_of,vecino_of
journeys | document | Where did they live, stay, go or pass, in which order, for how long and why? | ¿Dónde vivieron, estuvieron, fueron o pasaron, en qué orden, cuánto tiempo y por qué? | claims | c:resides_in,was_in,stays_in,travels_with c.sequence c.journey c.duration c.why c.presence
kin | document | Who is whose father, mother, spouse, child, godparent or guardian? Who lives with whom? | ¿Quién es padre, madre, cónyuge, hijo, padrino o tutor de quién? ¿Quién vive con quién? | claims | c:father_of,mother_of,spouse_of,partner_of,betrothed_to,sibling_of,relative_of,godparent_of,guardian_of,lives_with c.tie_kind
ties | document | Who owns, employs, teaches, trades with, accuses or is tied to whom? | ¿Quién es amo, patrono, maestro o socio de quién, a quién acusa, con quién se le liga? | claims | c:master_of,employer_of,teacher_of,business_partner_of,accuses,tied_to
work | document | What do they work at? Which other trades are named? | ¿En qué trabajan? ¿Qué otros oficios se nombran? | claims claim_trades | c:occupation
goods | document | Which sums, prices, wages, debts, houses and goods, and who pays? | ¿Qué sumas, precios, jornales, deudas, casas y bienes, y quién paga? | claims money | c:property c.money
body | document | Language, looks, dress, health, custom, housing, hunger, whether they sign or read? | ¿Lengua, aspecto, ropa, salud, costumbres, vivienda, hambre, si firman o leen? | claims claim_codes | c:language,appearance,dress,signature,health,custom,condition,marital_status c.codes
group_names | document | Which name of a group is given to whom, by whom, in which word? Does anybody refuse it? For what reason? | ¿Qué nombre de grupo se da a quién, quién lo da y con qué palabra? ¿Lo rechaza alguien? ¿Con qué motivo? | claims event_groups | c:group,called c.grounds c.contrast e.groups e.absent_groups
group_basis | document | What makes somebody one of them, for whoever speaks? Or does nobody say it? | ¿Qué hace que alguien sea uno de ellos, para quien habla? ¿O nadie lo dice? | group_bases basis_readings | b:group_bases b:basis_readings
group_traits | document | What are those who bear the name said to be or to do? Does anybody deny it? | ¿Qué se dice que son o hacen quienes llevan el nombre? ¿Lo niega alguien? | group_attributes | b:group_attributes
group_follows | document | What must follow, or is ordered, because of the name? | ¿Qué debe seguirse, o se ordena, por llevar el nombre? | group_consequences | b:group_consequences
gender | document | What does the text tie to being a woman or a man? | ¿Qué liga el texto a ser mujer u hombre? | claims event_impacts | c:sex,gender_reading g:sex
events | document | What happened, where and when, who took part and how? Are there two versions? Does anybody get out of slavery or captivity, and in what way? Does anybody die while held? | ¿Qué pasó, dónde y cuándo, quién intervino y cómo? ¿Hay dos versiones? ¿Sale alguien de la esclavitud o del cautiverio, y de qué modo? ¿Muere alguien mientras lo tienen encerrado? | events versions claims | e c:takes_part_in,occurred_on,occurred_at,reality_is,nature_is
effects | document | What did each decision or event change for a group? Did it have its effect somewhere else? | ¿Qué cambió cada decisión o suceso para un grupo? ¿Tuvo efecto en otro lugar? | event_impacts claims | e.impacts e.place_affected e.places_affected
case | document | Who began it and what was at stake? Charge, law applied, proof, threat, decision, ending, punishment, harm? | ¿Quién lo empezó y qué se jugaba? ¿Cargo, ley aplicada, prueba, amenaza, decisión, final, pena, daño? | claims offences outcomes penalties harms | c:charged_with,sentence,started_by,at_stake,proof,threatens,law_applied c.offences c.outcomes c.penalties c.harms c.decided_by e.offences
rules | document | Which laws, privileges or customs does somebody lean on? | ¿En qué leyes, privilegios o costumbres se apoya alguien? | rules_invoked | b:rules_invoked
sizes | document | How many people, houses, places or days? | ¿Cuántas personas, casas, lugares o días? | measures claims | c:size c.measures
institutions | document | Which court, council or parish did what, through which office? What could it do, and whom did it answer to? | ¿Qué juzgado, consejo o parroquia hizo qué, por medio de qué oficio? ¿Qué podía hacer y de quién dependía? | actors names institution_acts institution_powers institution_relations | b:institutions b:institution_acts b:institution_powers b:institution_relations
places | document | What other name does a place have here, how is it written, and what was it part of or subject to? | ¿Qué otro nombre tiene aquí un lugar, cómo está escrito, y de qué era parte o de quién dependía? | place_names place_relations claims | b:place_names b:place_relations c.place_words
time | document | Does the document count days or years otherwise? Was it said long after the fact? | ¿Cuenta el documento los días o los años de otra manera? ¿Se dijo mucho después del hecho? | claims | c.date_as_written c.calendar c.date_said c.date_basis e.date_as_written e.calendar e.date_basis
links | document | Which event or statement follows, answers, revokes, repeats or contradicts another? | ¿Qué suceso o afirmación sigue, responde, revoca, repite o contradice a otro? | claims claim_links | c:continues,cause_of,follows,responds_to,carries_out,revokes,contradicts,cites c.answers c.answered_by c.rests_on c.rival_of c.superseded_by c.same_statement
testimony | document | Who testifies, for whom, from whom did they hear it, in which act, and were they free to speak? | ¿Quién declara, por quién, a quién se lo oyó, en qué acto, y hablaba con libertad? | claims | c:testimony c.on_behalf_of c.heard_from c.said_in c.coercion
arguments | document | Which reasons are given for or against, and who answers them? | ¿Qué razones se dan a favor o en contra, y quién las contesta? | argument_texts arguments argument_links | A:texts
sayings | both | Taken apart: who says what to whom, inside whose words, and do they affirm it, deny it, ask it or order it? | Descompuesto: ¿quién dice qué a quién, dentro de las palabras de quién, y lo afirma, lo niega, lo pregunta o lo ordena? | saying_texts sayings saying_roles statements stances stance_records stance_markers idea_words | S:texts
questions | both | Which questions are asked, and how is each one met? Is there a silence? | ¿Qué preguntas se hacen y cómo se responde a cada una? ¿Hay algún silencio? | question_replies | S:texts.replies
implied | both | What do the words hint at without saying it? What do they leave open? | ¿Qué dan a entender las palabras sin decirlo? ¿Qué dejan abierto? | interpretations unknowns | S:texts.interpretations S:texts.unknowns
voices | both | Who is each voice, in both languages? If it speaks of several groups, on which side is it for each? Their sex, rank and living? | ¿Quién es cada voz, en las dos lenguas? Si habla de varios grupos, ¿de qué lado está en cada uno? ¿Su sexo, rango y medio de vida? | voices voice_sides voice_people profiles | S:voices S:sides S:voice_people S:profiles
judged | both | Does the speaker have power over those spoken of? Do the words favour them? Under which group and idea does each phrase go? | ¿Tiene quien habla poder sobre aquellos de quienes habla? ¿Les favorecen las palabras? ¿Bajo qué grupo e idea va cada frase? | judgements phrase_groups trait_ideas | S:judgements S:placed S:trait_ideas | second
doubts | document | Who may be the same person? Which place, tie or reading is doubtful, and what else could it be? | ¿Quién puede ser la misma persona? ¿Qué lugar, lazo o lectura es dudoso, y qué otra cosa podría ser? | claims place_readings | c:possibly_same c.places c.probability c.alternative_reading c.place_confidence
no_field | document | What does the text tell that has no field? | ¿Qué cuenta el texto que no tiene campo? | claims | c:other
work | work | Which work is it, by whom, of which kind, and does it claim to be true? | ¿Qué obra es, de quién, de qué clase, y dice ser verdad? | works | W:works
characters | work | Who appears, and does the work show them as real? | ¿Quién aparece, y lo presenta la obra como real? | characters | W:characters
episodes | work | What happens, in which order and where? | ¿Qué pasa, en qué orden y dónde? | episodes | W:episodes
portrayals | work | What is said of somebody because of the group, or of the group, and by whom? | ¿Qué se dice de alguien por el grupo, o del grupo, y quién lo dice? | portrayals | W:portrayals
portrayed_traits | work | Which traits are given to the group, and which are denied? | ¿Qué rasgos se dan al grupo y cuáles se niegan? | portrayals | W:portrayals.attributes
portrayed_basis | work | What makes a character one of the group, for whoever speaks? | ¿Qué hace que un personaje sea del grupo, para quien habla? | portrayals | W:portrayals.bases
'''.strip().split('\n')]
for x in SECTIONS:
    if x['code']=='work' and x['of']=='work': x['code']='the_work'   # "work" is also what people work at
BY={x['code']:x for x in SECTIONS}
# Tables that nobody fills from a text, and why
OUTSIDE={**dict.fromkeys('groups vocabulary places place_wordings translations batches meta'.split(),'A list or a file of the project, common to all texts'),
 **dict.fromkeys('page_numbers source_read_in entities records versions event_groups claim_links claim_trades institution_mentions unverified_quotes passage_links lives life_persons life_clashes reading_pass passages_left_out'.split(),'The program makes it from what was entered'),
 **dict.fromkeys('passage_checks argument_readings corrections withdrawn decisions objections novelty discarded hypotheses hypothesis_evidence support_gaps'.split(),'It comes later, from whoever checks, corrects or discusses'),
 **dict.fromkeys('searches leads samples sample_places'.split(),'It belongs to the search, and not to one text')}
# Blocks of a batch, and fields of a claim or an event, that no question asks for: they go with every row, or with the work of entering it
ORDINARY=dict(root='schema batch study created_on created_by model reports notes sources persons collectives events claims corrections novelty discarded not_same links checks leads objections searches'.split(),
 claim='id key subject predicate object value term term_unconfirmed date date_end date_kind place source page method quote quote_language quote_en reading_confidence interpretation_confidence modality speaker speaker_id stance basis arguments status reason exclude_from_dates assumed note'.split(),
 event='id title_es title_en type subtype freedom date date_end date_kind place place_role place_words place_confidence places reality speaker speaker_id level reason description_es description_en translation_status source page method quote quote_language quote_en reading_confidence interpretation_confidence status response assumed note'.split())
# Why a passage is not taken apart: code: (English, Spanish, what it means)
LEFT=dict(no_statement=('nobody says anything','nadie dice nada','A heading, a date, an address, a signature, a page number: words that affirm, deny, ask or order nothing'),
 list=('one line of a list','una línea de una lista','A roll, a census, an inventory: every line says the same of somebody else. The heading and one line are taken apart, and like names that passage'),
 repeated=('the same words again','las mismas palabras otra vez','Another copy or reading, or a formula that comes back, of a passage that was taken apart. like names it'),
 illegible=('cannot be read well enough','no se lee lo bastante','Too damaged or doubtful to know who says what'))
ANSWERS=dict(filled=('filled','rellenado','The text says something about this, and it was entered'),
 nothing=('nothing here','aquí no hay nada','Somebody looked, and the text says nothing about this'),
 not_done=('not done','sin hacer','Somebody read the text and did not look for this. why_en says why'),
 not_asked=('not asked','sin preguntar','Only in the view v_reading_pass: nobody has answered for this text. The question may be newer than the reading'))
FILE=(('schema','batch','created_by','created_on','reports','texts'),('model','notes'))
TEXT=(('read_on','answers'),('sources','works','reader','left_out','note_en'))
DAY=re.compile(r'\d{4}-\d\d-\d\d')
def asked(of): return [x['code'] for x in SECTIONS if x['of'] in(of,'both')]
def hid(*a):
    import lib; return lib.hid(*a)   # here and not above: lib reads the vocabulary, and the vocabulary reads this list
def homes_in(batch=None,arguments=None,sayings=None,works=None,work_of={},of_record={}):
    """What each document or work of a folder has under each section. -> {section: {F-… or WK-…}}. The files as read, or None. work_of: {edition: work}. of_record: {claim, event or argument already in the database: document}"""
    import lib; H={x['code']:set() for x in SECTIONS}; F={}
    def note(k,h):
        if h:
            for x in SECTIONS:
                if k in x['seen'].split(): H[x['code']].add(h)
                elif k[:2]=='c:' and any(k[2:] in s[2:].split(',') or s=='c:*' for s in x['seen'].split() if s[:2]=='c:'): H[x['code']].add(h)
    if batch:
        F={k:s.get('id') or hid('F',lib.source_key(s)) for k,s in (batch.get('sources') or {}).items()}; src=lambda v:F.get(v,v if str(v)[:2]=='F-' else None)
        EV=batch.get('events') or {}; at={k:src(e.get('source')) for k,e in EV.items()}
        for k,e in EV.items():
            note('e',at[k])
            for f,v in e.items():
                if v not in(None,'',[]): note('e.'+f,at[k])
            if any(i.get('applies_to_sex') or 'sex' in (i.get('grounds') or []) for i in e.get('impacts') or []): note('g:sex',at[k])
        keyed={}
        for c in batch.get('claims') or []:
            h=src(c.get('source')) or at.get(c.get('subject')) or at.get(c.get('object'))
            for i in('id','key'):
                if c.get(i): keyed[c[i]]=h
            note('c:'+str(c.get('predicate')),h)
            for f,v in c.items():
                if v not in(None,'',[]): note('c.'+f,h)
            if 'sex' in (c.get('grounds') or []): note('g:sex',h)
        for b,L in batch.items():
            if b in('sources','persons','collectives','events','claims') or not isinstance(L,list): continue
            for r in L:
                if isinstance(r,dict): note('b:'+b,src(r.get('source')) or keyed.get(r.get('claim')) or at.get(r.get('event')) or of_record.get(r.get('claim') or r.get('event') or r.get('argument')))
    for t in (arguments or {}).get('texts') or []: note('A:texts',F.get(t.get('source'),t.get('source')))
    if works:
        b=works.get('batch'); key=lambda z,p,k:k and hid(p,b,z,k); of_edition={x['key']:x.get('work') for x in works.get('editions') or []}
        work_of={**work_of,**{key('editions','WE',e):key('works','WK',w) for e,w in of_edition.items()}}
        for z in('works','passages','characters','episodes','portrayals'):
            for r in works.get(z) or []:
                h=key('works','WK',r.get('key') if z=='works' else of_edition.get(r.get('edition')) if z=='passages' else r.get('work')); note('W:'+z,h)
                for f,v in r.items():
                    if v not in(None,'',[]): note(f'W:{z}.{f}',h)
    return H,work_of,note,F
def sayings_in(sayings,note,home,of_record={}):
    """The same for sayings.json. home: {passage: its document or work}"""
    for t in (sayings or {}).get('texts') or []:
        h=next((home[i] for i in (t.get('passages') or t.get('work_passages') or []) if i in home),None); note('S:texts',h)
        for f,v in t.items():
            if v not in(None,'',[]): note('S:texts.'+f,h)
    for z in('voices','sides','voice_people','profiles','judgements','placed','trait_ideas'):
        for r in (sayings or {}).get(z) or []: note('S:'+z,r.get('source') or r.get('work') or of_record.get(r.get('record') or r.get('character')))
def rows_of(j,home,name='pass'):
    """One file -> ({table: rows}, errors). home: {passage of a document or of a work: its document or work}"""
    E=[]; T=dict(reading_pass=[],passages_left_out=[]); b=j.get('batch') or name
    def shape(x,must,may,w):
        if not isinstance(x,dict): E.append(f'{w}: written {{…}}'); return False
        n=len(E); E.extend(f'{w}: missing "{k}"' for k in must if x.get(k) in(None,'',[])); E.extend(f'{w}: unknown field "{k}"' for k in x if k not in must+may); return n==len(E)
    if not shape(j,*FILE,b): return T,E
    seen=set(); once=set()
    for n,x in enumerate(j['texts'],1):
        w=f'{b}, text {n}'
        if not shape(x,*TEXT,w): continue
        if bool(x.get('sources'))==bool(x.get('works')): E.append(f'{w}: "sources", documents, or "works", literary works: one of the two'); continue
        if not DAY.fullmatch(str(x['read_on'])): E.append(f'{w}: read_on is a day, such as 2026-12-29')
        of='document' if x.get('sources') else 'work'; A=x['answers']; need=asked(of); who=dict(reader=x.get('reader') or j['created_by'],read_on=x['read_on'],batch=b)
        if not isinstance(A,dict): E.append(f'{w}: "answers" is {{section: answer}}'); continue
        E.extend(f'{w}: "{k}" is no section for a {of}' for k in A if k not in need)
        E.extend(f'{w}: not considered: {k}. {BY[k]["en"]}' for k in need if k not in A)
        for k,a in A.items():
            why=a.get('not_done') if isinstance(a,dict) and set(a)=={'not_done'} else None; code='not_done' if why else a
            if code not in('filled','nothing','not_done') or code=='not_done' and not why: E.append(f'{w}: {k} is "filled", "nothing" or {{"not_done": "why"}}'); continue
            for h in x.get('sources') or x['works']:
                if (h,k) in seen: E.append(f'{w}: {h} is answered twice'); break
                seen.add((h,k)); T['reading_pass'].append(dict(id=hid('RP',b,h,k),source_id=h if of=='document' else None,work_id=h if of=='work' else None,section=k,answer=code,why_en=why,**who))
        for z in x.get('left_out') or []:
            if not shape(z,('passages','why'),('like','note_en'),w+', left_out'): continue
            if z['why'] not in LEFT: E.append(f'{w}: left out for "{z["why"]}", which is not one of {", ".join(LEFT)}'); continue
            if z['why'] in('list','repeated') and not z.get('like'): E.append(f'{w}: "{z["why"]}" needs "like": the passage that was taken apart in its place')
            for i in z['passages']+([z['like']] if z.get('like') else []):
                if i not in home: E.append(f'{w}: the passage {i} does not exist')
                elif home[i] not in (x.get('sources') or x['works']) and i in z['passages']: E.append(f'{w}: the passage {i} is of another document')
            for i in z['passages']:
                if i in once: E.append(f'{w}: the passage {i} is left out twice')
                once.add(i); T['passages_left_out'].append(dict(passage_id=i,why=z['why'],like_id=z.get('like'),note_en=z.get('note_en'),**who))
    return T,E
def rows(base,home,known,apart):
    """data/pass/*.json -> (the tables, errors). known: documents and works that exist. apart: passages that were taken apart"""
    T=dict(reading_pass=[],passages_left_out=[]); E=[]; once=set()
    for p in sorted(glob.glob(os.path.join(base,'pass','*.json'))):
        t,e=rows_of(json.load(open(p,encoding='utf-8')),home,os.path.basename(p)[:-5]); E+=['pass, '+m for m in e]; T['reading_pass']+=t['reading_pass']
        for r in t['passages_left_out']:
            if r['passage_id'] in once: E.append(f'pass, {r["batch"]}: the passage {r["passage_id"]} is left out in two files'); continue
            once.add(r['passage_id'])
            if r['like_id'] and r['like_id'] not in apart: E.append(f'pass, {r["batch"]}: {r["like_id"]} was not taken apart, so nothing can be like it')
            T['passages_left_out'].append(r)
    E+=[f'pass, {r["batch"]}: {r["source_id"] or r["work_id"]} does not exist' for r in T['reading_pass'] if (r['source_id'] or r['work_id']) not in known]
    return T,E
def table(lang='en'):
    """The list of questions, as docs/READING_PASS shows it"""
    head={'en':('For a document','For a literary work','| Section | Question | Tables |'),'es':('Para un documento','Para una obra literaria','| Apartado | Pregunta | Tablas |')}[lang]; L=[]
    for t,of in zip(head,('document','work')):
        L+=[f'### {t}','',head[2],'|---|---|---|']+[f'| `{x["code"]}` | {x[lang]} | {", ".join(f"`{y}`" for y in x["tables"].split() if x["code"]!="words" or (y[:5]=="work_")==(of=="work"))} |' for x in SECTIONS if x['of'] in(of,'both')]+['']
    return '\n'.join(L).rstrip()
