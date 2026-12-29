#!/usr/bin/env python3
"""What each claim rests on, and how sure the database can be as a whole.
  python3 tools/uncertainty.py show H-…            the evidence profile of one claim
  python3 tools/uncertainty.py show P-… | E-…      what the record of a person or an event rests on, and what was found odd in it
  python3 tools/uncertainty.py                     writes docs/UNCERTAINTY.md, docs/UNCERTAINTY.es.md and releases/<release>/uncertainty.json
  python3 tools/uncertainty.py check               says whether those files are the ones the data gives
  python3 tools/uncertainty.py view                the SQL of the view v_evidence_profile
There is no single score, on purpose: a good reading of a doubtful statement and a doubtful reading of a good one are different things.
Nothing here measures whether the database is right. That takes somebody who compares it with the documents."""
import sys,os,json,re,sqlite3
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE)+'/'; sys.path.insert(0,HERE)
import find as F, anomalies

# One row for each claim. Six questions, each with its own answer. It uses only published columns.
VIEW="""CREATE VIEW v_evidence_profile AS
WITH linked AS (SELECT l.claim_id,MAX(l.relation='supports') AS supports,MAX(l.relation='contradicts') AS contradicts,MAX(EXISTS(SELECT 1 FROM passage_checks c WHERE l.passage_id IN (c.passage_id,c.second_passage_id))) AS compared FROM passage_links l WHERE l.claim_id IS NOT NULL GROUP BY l.claim_id),
joined AS (SELECT person_id,COUNT(*) AS records FROM redirects WHERE person_id IS NOT NULL GROUP BY person_id),
doubted AS (SELECT subject AS person_id FROM claims WHERE predicate='possibly_same' AND standing=1 AND undermined IS NULL UNION SELECT object FROM claims WHERE predicate='possibly_same' AND standing=1 AND undermined IS NULL)
SELECT k.id AS claim_id,k.subject,k.predicate,k.standing,k.made_by,
 CASE WHEN k.method IN ('image','blind_rereading') THEN 'image' WHEN k.method IN ('ocr','htr') THEN 'machine_text' WHEN k.method IS NULL THEN 'not_stated' ELSE k.method END AS source_access,
 CASE WHEN n.compared=1 THEN 'copied_and_compared' WHEN n.claim_id IS NOT NULL THEN 'copied' WHEN k.evidence='quote_unverified' THEN 'quotation_not_confirmed' WHEN k.method='blind_rereading' THEN 'read_twice_not_copied' ELSE 'not_copied' END AS transcription,
 CASE WHEN n.contradicts=1 THEN 'contradicts' WHEN n.supports=1 THEN 'supports' WHEN n.claim_id IS NOT NULL THEN 'not_judged' ELSE 'no_words' END AS relation,
 CASE WHEN k.status='disputed' OR k.stance IN ('denies','doubts','disputes_grounds') THEN 'contested' WHEN k.evidence='inferred' OR k.voice='ours' OR k.basis='inferred' THEN 'our_inference' WHEN k.voice='modern' THEN 'modern_author'
  WHEN k.modality IN ('alleged','charged') OR k.heard_from IS NOT NULL OR k.voice='period_as_reported' THEN 'reported' WHEN instr(COALESCE(k.assumed,''),'"modality"') THEN 'force_not_noted' ELSE 'stated' END AS statement,
 CASE WHEN p.id IS NULL THEN 'not_a_person' WHEN d.person_id IS NOT NULL OR p.life_id IS NOT NULL THEN 'perhaps_also_another_record' WHEN j.records>1 THEN 'joined_by_us' WHEN p.name IS NULL THEN 'without_a_name' ELSE 'one_record' END AS identity,
 CASE WHEN k.place_id IS NULL THEN 'no_place' WHEN l.checked=1 THEN 'gazetteer' ELSE 'estimated' END AS coordinates
FROM claims k LEFT JOIN linked n ON n.claim_id=k.id LEFT JOIN persons p ON p.id=k.subject LEFT JOIN joined j ON j.person_id=p.id LEFT JOIN doubted d ON d.person_id=p.id LEFT JOIN places l ON l.id=k.place_id"""
QUESTIONS=[
 ('source_access','How near the reader came to the document','Hasta dónde llegó quien leyó',[
  ('image','A model looked at the image of the page','Un modelo miró la imagen de la página'),('machine_text','Text that a machine recognised, with its errors','Texto que reconoció una máquina, con sus errores'),
  ('study','A modern study or edition. The database does not tell them apart yet','Un estudio o una edición modernos. La base no los distingue todavía'),('catalogue',"The archive's own description",'La descripción del propio archivo'),('index','An index','Un índice'),('search','What a search engine showed','Lo que mostró un buscador'),('not_stated','Not noted','No consta')]),
 ('transcription','Whether the words are here','Si las palabras están aquí',[
  ('copied_and_compared','Copied, and compared with a second reading','Copiadas y comparadas con otra lectura'),('copied','Copied once','Copiadas una vez'),('read_twice_not_copied','Read twice according to the report, but the words are not here','Leídas dos veces según el informe, pero no están aquí'),('quotation_not_confirmed','A quotation that our report does not show word for word','Una cita que nuestro informe no muestra palabra por palabra'),('not_copied','Not copied: go to the page','Sin copiar: hay que ir a la página')]),
 ('relation','Whether those words say it','Si esas palabras lo dicen',[
  ('supports','Judged to say it, by a model or because the words of the claim stand in them','Se ha juzgado que lo dicen: un modelo, o porque las palabras de la afirmación están en ellas'),('contradicts','They say otherwise','Dicen otra cosa'),('not_judged','Linked, and nobody has judged it','Enlazadas, y nadie lo ha juzgado'),('no_words','There are no words to judge','No hay palabras que juzgar')]),
 ('statement','What kind of statement it is','Qué clase de afirmación es',[
  ('stated','The source, or an authority in it, states, rules or orders it','Lo afirma, lo falla o lo manda la fuente o una autoridad en ella'),('reported','Somebody alleges it, charges it or repeats it','Alguien lo alega, lo imputa o lo repite'),('modern_author','A modern author or cataloguer says it','Lo dice un autor moderno o quien catalogó'),('our_inference','We deduce it','Lo deducimos nosotros'),('contested','It is disputed, doubted or denied','Se disputa, se duda o se niega'),('force_not_noted','Nobody noted with what force it was said: the program took it as recorded','Nadie anotó con qué fuerza se dijo: el programa lo dio por registrado')]),
 ('identity','Whether we know which person it is','Si sabemos de qué persona se trata',[
  ('one_record','One record, under the name the source gives','Una sola ficha, con el nombre que da la fuente'),('without_a_name','Somebody whose name the source does not give','Alguien cuyo nombre no da la fuente'),('joined_by_us','We joined several records into one person','Unimos varias fichas en una persona'),('perhaps_also_another_record','Another record may be the same person, and it is not settled','Otra ficha quizá sea la misma persona, y no está resuelto'),('not_a_person','It is about an event or a collective','Trata de un suceso o de un colectivo')]),
 ('coordinates','Where its place on the map comes from','De dónde sale su lugar en el mapa',[
  ('gazetteer','Compared with a gazetteer','Comparado con un nomenclátor'),('estimated','From the memory of an AI model','De la memoria de un modelo de IA'),('no_place','It has no place','No tiene lugar')])]
CLASS={'conflict':('Both things can hardly be true','Las dos cosas difícilmente son ciertas'),'disagreement':('The sources disagree, which is often history and not a fault','Las fuentes no coinciden, y muchas veces eso es historia y no un fallo'),'overreach':('Something stands on less than it seems to','Algo se apoya en menos de lo que parece')}
RESULT_ES={'explained':'explicado','probably explained':'probablemente explicado','open':'sin resolver','our error, corrected':'error nuestro, corregido','the sources disagree':'las fuentes no coinciden'}

def connect():
    F.db(); path=[r[2] for r in F.db().execute('PRAGMA database_list')][0]; c=sqlite3.connect('file:'+path.replace('?','%3f').replace('#','%23')+'?mode=ro',uri=True); c.row_factory=sqlite3.Row
    c.execute(re.sub('CREATE VIEW','CREATE TEMP TABLE',VIEW,count=1)); c.execute('CREATE INDEX temp.profile_subject ON v_evidence_profile(subject)'); return c
def by(c,column,where): return dict(c.execute(f'SELECT {column},COUNT(*) FROM temp.v_evidence_profile WHERE {where} GROUP BY 1').fetchall())
def figures(c):
    one=lambda s:c.execute(s).fetchone()[0]; read="standing=1 AND made_by='reader'"; D=dict(release=one("SELECT value FROM meta WHERE key='release'"),claims_read=one(f'SELECT COUNT(*) FROM temp.v_evidence_profile WHERE {read}'))
    D['profile']={}
    for q,_,_,codes in QUESTIONS: n=by(c,q,read); D['profile'][q]={k:n.pop(k,0) for k,_,_ in codes}; assert not n,(q,n)
    D['image_and_supported']=one(f"SELECT COUNT(*) FROM temp.v_evidence_profile WHERE {read} AND source_access='image' AND relation='supports'")
    D['names_of_groups']={k:v for k,v in by(c,'statement',"standing=1 AND predicate='group'").items()}
    D['people']=dict(all=one('SELECT COUNT(*) FROM persons'),
      never_read_in_the_document=one(f"SELECT COUNT(*) FROM persons p WHERE EXISTS(SELECT 1 FROM temp.v_evidence_profile v WHERE v.subject=p.id AND {read}) AND NOT EXISTS(SELECT 1 FROM temp.v_evidence_profile v WHERE v.subject=p.id AND {read} AND v.source_access IN ('image','machine_text'))"),
      with_no_words_copied=one(f"SELECT COUNT(*) FROM persons p WHERE EXISTS(SELECT 1 FROM temp.v_evidence_profile v WHERE v.subject=p.id AND {read}) AND NOT EXISTS(SELECT 1 FROM temp.v_evidence_profile v WHERE v.subject=p.id AND {read} AND v.relation='supports')"),
      joined_by_us=one('SELECT COUNT(*) FROM (SELECT person_id FROM redirects WHERE person_id IS NOT NULL GROUP BY person_id HAVING COUNT(*)>1)'),perhaps_also_another_record=one("SELECT COUNT(DISTINCT subject) FROM temp.v_evidence_profile WHERE identity='perhaps_also_another_record'"))
    kin="k.standing=1 AND k.predicate IN ('father_of','mother_of','spouse_of','sibling_of','relative_of','partner_of')"
    D['family_ties']=dict(written=one(f"SELECT COUNT(*) FROM claims k WHERE {kin} AND k.basis='written'"),proposed_by_us=one(f"SELECT COUNT(*) FROM claims k WHERE {kin} AND k.basis='inferred'"),basis_assumed_by_the_program=one(f"SELECT COUNT(*) FROM claims k WHERE {kin} AND instr(COALESCE(k.assumed,''),'\"basis\"')"))
    D['places']=dict(all=one('SELECT COUNT(*) FROM places'),gazetteer=one('SELECT COUNT(*) FROM places WHERE checked=1'))
    D['event_dates']=dict(c.execute("""SELECT CASE WHEN date_from IS NULL AND date_to IS NULL THEN 'no_date' WHEN date_from IS NULL OR date_to IS NULL THEN 'only_before_or_after' WHEN date_from=date_to THEN 'exact_day' WHEN substr(date_from,1,4)=substr(date_to,1,4) THEN 'within_a_year' WHEN CAST(substr(date_to,1,4) AS INTEGER)-CAST(substr(date_from,1,4) AS INTEGER)<=10 THEN 'within_ten_years' ELSE 'wider' END,COUNT(*) FROM events WHERE standing=1 GROUP BY 1""").fetchall())
    D['steps_of_routes']={f'{a}|{b}':n for a,b,n in c.execute('SELECT how,draw,COUNT(*) FROM route_steps GROUP BY 1,2').fetchall()}
    with open(os.path.join(HERE,'comparisons.json'),encoding='utf-8') as f: D['second_readings']=json.load(f)
    D['passages_compared']=dict(c.execute('SELECT result,COUNT(*) FROM passage_checks GROUP BY 1').fetchall())
    D['anomalies']=anomalies.find(c); return D

STEPS=[('recorded_journey','A source tells the journey','Una fuente cuenta el viaje'),('told_order','The speaker gives the order of the places','Quien habla da el orden de los lugares'),('from_origin','We join the birthplace or home to the next stop','Unimos el lugar de origen con la parada siguiente'),('date_order','We join two stops because one date is earlier','Unimos dos paradas porque una fecha es anterior'),('maybe_not_first','Joined to a place that may not come first','Unida a un lugar que quizá no va antes'),('order_unknown','The order is not known','No se sabe el orden')]
DATES=[('exact_day','To the day','Al día'),('within_a_year','Within one year','Dentro de un año'),('within_ten_years','Within ten years','Dentro de diez años'),('wider','Wider than ten years','Más de diez años'),('only_before_or_after','Only before or after a date','Solo antes o después de una fecha'),('no_date','No date','Sin fecha')]
def text(D,es):
    f=(lambda n:str(n) if abs(n)<10000 else f'{n:,}'.replace(',','\u00a0')) if es else (lambda n:f'{n:,}'); L=2 if es else 1; T=lambda en,sp:sp if es else en
    def pc(n,t): return ('0' if not n else T('under 1','menos del 1') if 100*n/t<1 else T('over 99','más del 99') if n<t and 100*n/t>99 else f'{100*n/t:.0f}')+T('%',' %')
    def table(h,R): return ['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(map(str,x))+' |' for x in R]+['']
    P,N=D['profile'],D['claims_read']; a=P['source_access']; near=a['image']+a['machine_text']; A=D['anomalies']; total=lambda k:sum(len(x['cases']) for x in A if x['class']==k); looked=sum('looked_at' in y for x in A for y in x['cases'])
    o=[T(f'# How sure this is: release {D["release"]}',f'# Hasta dónde es seguro: versión {D["release"]}'),'',T('*Made by `python3 tools/uncertainty.py` from the public database. Do not edit by hand. The same figures, and every case found, are in `releases/<release>/uncertainty.json`. [En español](UNCERTAINTY.es.md).*','*Lo hace `python3 tools/uncertainty.py` a partir de la base pública. No se edita a mano. Las mismas cifras, y todos los casos encontrados, están en `releases/<versión>/uncertainty.json`. [In English](UNCERTAINTY.md).*'),'',
     T('**These figures describe the work, not the truth of the past.** A program can see that a claim has no words behind it, or that two dates clash. It cannot see that a page was misread. Only somebody who opens the document can.','**Estas cifras describen el trabajo, no la verdad del pasado.** Un programa ve que una afirmación no tiene palabras detrás, o que dos fechas chocan. No ve que una página se leyó mal. Eso solo lo ve quien abre el documento.'),'',
     T('## Four things that can be assured, and which ones are','## Cuatro cosas que se pueden asegurar, y cuáles lo están'),'']
    o+=table((T('What','Qué'),T('Where it stands','Cómo está')),[
     (T('The data is well formed and holds together','Los datos están bien formados y encajan'),T('**Checked** by programs at each release (`releases/<release>/tests.json`)','**Comprobado** por programas en cada versión (`releases/<versión>/tests.json`)')),
     (T('A claim can be followed to its source and its words','Una afirmación se puede seguir hasta su fuente y sus palabras'),T(f'**In part.** All have a source or say that they are ours. {pc(P["relation"]["supports"],N)} have words judged to say it',f'**En parte.** Todas tienen fuente o dicen que son nuestras. El {pc(P["relation"]["supports"],N)} tiene palabras que, según se ha juzgado, lo dicen')),
     (T('Like evidence is treated alike','A pruebas iguales, trato igual'),T('**In part.** Rules refuse or warn. Two AI coders agreed on only 26% to 68% of the codes, before the guide was mended','**En parte.** Hay reglas que rechazan o avisan. Dos codificadores de IA solo coincidieron en entre el 26 % y el 68 % de los códigos, antes de arreglar la guía')),
     (T('The record says what the document says','La ficha dice lo que dice el documento'),T('**Not verified.** No person has compared it with the documents. What AI models found on reading again is below','**Sin verificar.** Ninguna persona lo ha comparado con los documentos. Más abajo está lo que encontraron modelos de IA al volver a leer'))])
    o+=[T('## What the claims rest on','## En qué se apoyan las afirmaciones'),'',T(f'The {f(N)} claims that stand and were entered from a reading. {pc(near,N)} were read in the document itself, on its image or in machine text. {pc(D["image_and_supported"],N)} were read on the image and also have words judged to say it. Each claim has one answer to each of six questions. There is no single score, because a good reading of a doubtful statement and a doubtful reading of a good one are different things.',f'Las {f(N)} afirmaciones en pie que se introdujeron desde una lectura. El {pc(near,N)} se leyó en el propio documento, en su imagen o en texto de máquina. El {pc(D["image_and_supported"],N)} se leyó en la imagen y tiene además palabras que, según se ha juzgado, lo dicen. Cada afirmación tiene una respuesta para cada una de seis preguntas. No hay una nota única, porque leer bien algo dudoso y leer con dudas algo claro son cosas distintas.'),'',T('For one claim, person or event: `python3 tools/uncertainty.py show H-…`.','Para una afirmación, una persona o un suceso: `python3 tools/uncertainty.py show H-…`.'),'']
    for q,en,sp,codes in QUESTIONS: o+=[f'### {T(en,sp)} (`{q}`)','']+table((T('Answer','Respuesta'),T('Code','Código'),T('Claims','Afirmaciones'),T('Share','Parte')),[(x[L],f'`{x[0]}`',f(P[q][x[0]]),pc(P[q][x[0]],N)) for x in codes])
    p=D['people']; k=D['family_ties']; g=D['names_of_groups']; w=sum(g.values()); d=D['event_dates']; dn=sum(d.values()); s=D['steps_of_routes']
    o+=[T('## People, families, places and dates','## Personas, familias, lugares y fechas'),'',
     T(f'- **People:** {f(p["all"])}. For {f(p["never_read_in_the_document"])} nobody here has read the document: only a catalogue, an index or a study. {f(p["with_no_words_copied"])} have no claim with words judged to support it. {f(p["joined_by_us"])} are several records that we joined, and {f(p["perhaps_also_another_record"])} may be the same as another record.',f'- **Personas:** {f(p["all"])}. De {f(p["never_read_in_the_document"])} nadie ha leído aquí el documento: solo un catálogo, un índice o un estudio. {f(p["with_no_words_copied"])} no tienen ninguna afirmación con palabras que, según se ha juzgado, la apoyen. {f(p["joined_by_us"])} son varias fichas que unimos, y {f(p["perhaps_also_another_record"])} quizá sean la misma persona que otra ficha.'),
     T(f'- **Names of groups:** of {f(w)} times that somebody is given one, {f(g.get("our_inference",0))} are our deduction, {f(g.get("modern_author",0))} come from a modern author or cataloguer and {f(g.get("contested",0))} are contested.',f'- **Nombres de grupo:** de {f(w)} veces que alguien recibe uno, {f(g.get("our_inference",0))} son deducción nuestra, {f(g.get("modern_author",0))} vienen de un autor moderno o de quien catalogó y {f(g.get("contested",0))} se discuten.'),
     T(f'- **Family ties:** {f(k["written"])} entered as written in a source and {f(k["proposed_by_us"])} proposed by us. For {f(k["basis_assumed_by_the_program"])} the reader did not say which, and the program took them as written. The percentages on proposed ties are estimates that nobody has tested. They serve to order and to choose, and are not probabilities to calculate with.',f'- **Lazos de familia:** {f(k["written"])} constan como escritos en una fuente y {f(k["proposed_by_us"])} los proponemos nosotros. En {f(k["basis_assumed_by_the_program"])} quien leyó no dijo cuál de las dos cosas, y el programa los dio por escritos. Los porcentajes de los lazos propuestos son estimaciones que nadie ha puesto a prueba. Sirven para ordenar y elegir, y no son probabilidades con las que calcular.'),
     T(f'- **Places:** {f(D["places"]["gazetteer"])} of {f(D["places"]["all"])} were compared with a gazetteer. The rest are where an AI model remembers them.',f'- **Lugares:** {f(D["places"]["gazetteer"])} de {f(D["places"]["all"])} se compararon con un nomenclátor. Los demás están donde los recuerda un modelo de IA.'),'',
     T('How exact the dates of the events are:','Qué exactitud tienen las fechas de los sucesos:'),'']+table((T('Date','Fecha'),T('Events','Sucesos'),T('Share','Parte')),[(x[L],f(d.get(x[0],0)),pc(d.get(x[0],0),dn)) for x in DATES])
    o+=[T('Why one stop of a life is joined to the next. No line is the road that somebody took:','Por qué se une una parada de una vida con la siguiente. Ninguna línea es el camino que alguien siguió:'),'']+table((T('Reason','Razón'),T('Drawn on the map','Se dibuja en el mapa'),T('Not drawn','No se dibuja')),[(x[L],f(s.get(x[0]+'|1',0)),f(s.get(x[0]+'|0',0))) for x in STEPS])
    o+=[T('## Two readings compared','## Dos lecturas comparadas'),'',T('A second reading by an AI model finds mistakes. It does not prove that the rest is right, because two models can fail in the same way. Each row holds only for what it says, and not for the whole database.','Una segunda lectura por un modelo de IA encuentra errores. No prueba que lo demás esté bien, porque dos modelos pueden fallar igual. Cada fila vale solo para lo que dice, y no para toda la base.'),'']
    R=[]
    for x in D['second_readings']: R.append((f'[{x["es" if es else "en"]}](../{x["report"]})'.replace('(../docs/','('),x['on'],T('yes','sí') if x['blind'] else 'no',T('the image','la imagen') if x['against']=='image' else T('our own report','nuestro informe'),f(x['drawn_n']),f(x['read']),f(x['same']),f(x['less_exact']),f(x['different'])))
    o+=table((T('What was compared','Qué se comparó'),T('Date','Fecha'),T('Without seeing the first','Sin ver la primera'),T('Against','Con qué'),T('Drawn','Sorteadas'),T('Read','Leídas'),T('Same','Igual'),T('Less exact','Menos exacta'),T('Different','Distinta')),R)
    z=D['passages_compared']; o+=[T(f'Besides, {sum(z.values())} copied passages were read a second time: {z.get("agrees",0)} agree and {z.get("differs",0)} differ. To draw a new sample: `python3 tools/blind_sample.py`.',f'Además, se leyeron por segunda vez {sum(z.values())} pasajes copiados: {z.get("agrees",0)} coinciden y {z.get("differs",0)} difieren. Para sortear otra muestra: `python3 tools/blind_sample.py`.'),'',
     T('## Contradictions, and claims that say more than their evidence allows','## Contradicciones, y afirmaciones que dicen más de lo que permiten sus pruebas'),'',T(f'A program goes over the whole database looking for them. **A case here is not an error: it is a reason to be careful.** {f(looked)} have been looked at one by one. To see the cases: `python3 tools/anomalies.py list <kind>`.',f'Un programa recorre toda la base buscándolas. **Un caso no es un error: es una razón para ir con cuidado.** Se han mirado uno a uno {f(looked)}. Para ver los casos: `python3 tools/anomalies.py list <clase>`.'),'']
    for c,(en,sp) in CLASS.items():
        o+=[f'### {T(en,sp)}: {f(total(c))}','']+table((T('What was looked for','Qué se buscó'),T('Kind','Clase'),T('Cases','Casos'),T('Looked at','Mirados')),[(x['es' if es else 'en'],f'`{x["kind"]}`',f(len(x['cases'])),f(sum('looked_at' in y for y in x['cases']))) for x in A if x['class']==c])
    o+=[T('What came of the cases looked at:','Qué resultó de los casos mirados:'),'']; res={}
    for x in A:
        for y in x['cases']:
            if 'looked_at' in y: res[y['looked_at']['result']]=res.get(y['looked_at']['result'],0)+1
    o+=table((T('Result','Resultado'),T('Cases','Casos')),[(RESULT_ES[r] if es else r,n) for r,n in sorted(res.items(),key=lambda x:(-x[1],x[0]))])
    o+=[T('Not looked for, and why:','Lo que no se busca, y por qué:'),'']+[f'- **{x[1] if es else x[0]}.** {x[3] if es else x[2]}' for x in anomalies.NOT_LOOKED_FOR]+['',
     T('## How to use it in research','## Cómo usarla en una investigación'),'',
     T('- Take each claim as a lead to its document, with the shelfmark in hand. Quote the document, not the database.','- Tome cada afirmación como una pista hacia su documento, con la signatura en la mano. Cite el documento, no la base.'),
     T('- Beside any count, say what it rests on. `python3 tools/uncertainty.py view` prints a view, `v_evidence_profile`, that lets you count again with only what was read on the image, or only what a source states.','- Junto a cualquier recuento, diga en qué se apoya. `python3 tools/uncertainty.py view` escribe una vista, `v_evidence_profile`, con la que se puede volver a contar solo con lo leído en la imagen, o solo con lo que afirma una fuente.'),
     T('- If a conclusion changes when our deductions are left out, it is our deduction and not a finding.','- Si una conclusión cambia al quitar nuestras deducciones, es una deducción nuestra y no un hallazgo.'),
     T('- It is not a sample of any population. See [where the data comes from](PROVENANCE.md) and [what is missing](BLANK_SPACES.md).','- No es una muestra de ninguna población. Ver [de dónde vienen los datos](PROVENANCE.es.md) y [qué falta](BLANK_SPACES.es.md).'),'']
    return '\n'.join(o)
def files(c):
    D=figures(c); return {'docs/UNCERTAINTY.md':text(D,False),'docs/UNCERTAINTY.es.md':text(D,True),f'releases/{D["release"]}/uncertainty.json':json.dumps(D,ensure_ascii=False,indent=1)+'\n'}
def show(c,i):
    mean={(q,x[0]):x[1] for q,_,_,codes in QUESTIONS for x in codes}
    if i.startswith('H-'):
        r=c.execute('SELECT * FROM temp.v_evidence_profile WHERE claim_id=?',(i,)).fetchone()
        if not r: sys.exit('No claim with that identifier')
        if not r['standing']: print('This claim no longer stands: see its status and corrections.')
        for q,en,_,_ in QUESTIONS: print(f'{en}: {mean[q,r[q]]} ({r[q]})')
        return
    n=c.execute('SELECT COUNT(*) FROM temp.v_evidence_profile WHERE subject=? AND standing=1',(i,)).fetchone()[0]
    if not n: sys.exit('No claim that stands is about that identifier')
    print(f'{n} claims stand.')
    for q,en,_,_ in QUESTIONS:
        print(en); [print(f'  {m:5}  {mean[q,k]}') for k,m in c.execute(f'SELECT {q},COUNT(*) FROM temp.v_evidence_profile WHERE subject=? AND standing=1 GROUP BY 1 ORDER BY 2 DESC',(i,))]
    odd=[anomalies.line(x['kind'],y) for x in anomalies.find(c) for y in x['cases'] if i in (y['id'],y['other'])]; print('Be careful with:' if odd else 'The search for contradictions found nothing on it. That does not mean that it is right.'); [print('  '+x) for x in odd]
def main(a):
    if a==['view']: return print(VIEW+';')
    if a[:1]==['show'] and len(a)==2: return show(connect(),a[1])
    if a not in ([],['check']): sys.exit(__doc__)
    bad=0
    for p,t in files(connect()).items():
        old=open(BASE+p,encoding='utf-8').read() if os.path.exists(BASE+p) else None
        if a: ok=old==t; bad+=not ok; print('ok   ' if ok else 'FAILS',p,'' if ok else 'is not what the data gives: run python3 tools/uncertainty.py')
        else:
            os.makedirs(os.path.dirname(BASE+p),exist_ok=True); open(BASE+p,'w',encoding='utf-8').write(t); print('written' if old!=t else 'the same',p)
    sys.exit(bool(bad))
if __name__=='__main__': main(sys.argv[1:])
