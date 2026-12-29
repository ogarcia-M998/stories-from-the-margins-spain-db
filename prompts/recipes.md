# Recipes: one worked case for each kind of thing

*Addressed to the assistant.* Every person and document below is invented. Each block is a piece of a batch, and together they make one that passes the check: a test joins and checks them for each release. Copy the shape, not the facts. The full rules are in the [extraction guide](../docs/EXTRACTION_GUIDE.md) and the [decision rules](../docs/DECISION_RULES.md); the codes, in the [data dictionary](../docs/data-dictionary.md#codes) or with `python3 tools/find.py codes <list>`.

A batch opens like this. Everything else goes inside it.

```json
{"schema":3,"batch":"example-recipes-01","study":"several","created_on":"2026-12-24","created_by":"Your name","model":"The model, if one did the work","reports":["example-recipes-01/report.md"]}
```

## A source

One for each document. `method` says how it was seen: `image`, `htr`, `ocr`, `catalogue`, `index`, `study`, `search`.

```json
{"sources":{
 "juicio":{"shelfmark":"AHN, Inquisición, 0000, Exp.01","type":"case_file","date":"1625","method":"image","url":"https://pares.cultura.gob.es/"},
 "carta":{"shelfmark":"AGS, Cámara de Castilla, Libros de cédulas, 000","type":"royal_order","date":"1626","method":"image"},
 "estudio":{"title":"A. Autora, Un estudio inventado (Madrid, 1990)","type":"book","date":"1990","method":"study"}}}
```

Known only from the catalogue: `"method":"catalogue"`, and do not say how the case ended.

- **Two foliations.** If the leaf has two numbers, say in `note` which one you cite: "106 in ink, 110 in pencil". If the printed reference takes you to another leaf, say that too.
- **A page seen through a tool that summarises it** is not the page. Give the method of the work (`study`), write in `note` that a tool summarised it, copy no words from it between «…», and open the page itself for every figure and name that you use.

## A person

With a name, without a name, and one who only passes through the papers.

```json
{"persons":{
 "lucia":{"name":"Lucía de Muestra","sex":"female","level":"main","spellings":["Luçia de Muestra"],"aliases":["la Prieta"],"summary_es":"Lavandera, nacida en Baza. Fue esclava en Murcia y consiguió la libertad. La Inquisición la procesó en 1625.","life_story_es":"Lucía de Muestra decía haber nacido en Baza hacia 1595. De niña la llevaron a Lorca y después a Murcia, donde sirvió como esclava a Pedro de Ejemplo. Su libertad costó ochenta ducados, que pagaron ella y su marido, Juan de Prueba. Vivía de lavar ropa. En 1625 una vecina la acusó de hechicería y la Inquisición de Murcia abrió una causa. Ella lo negó."},
 "juan":{"name":"Juan de Prueba","sex":"male","level":"connected","summary_es":"Aguador, marido de Lucía de Muestra."},
 "amo":{"name":"Pedro de Ejemplo","sex":"male","level":"connected"},
 "vecina":{"descriptor":"[vecina que declara contra Lucía]","sex":"female","level":"background"},
 "hija":{"descriptor":"[hija de Lucía de Muestra]","sex":"female","level":"connected"}}}
```

## A group of people, or an institution

```json
{"collectives":{
 "tribunal":{"description_es":"Tribunal de la Inquisición de Murcia","type":"institution","place":"Murcia","source":"juicio"},
 "lavanderas":{"description_es":"Lavanderas del río, en Murcia","type":"trade","sex":"female","place":"Murcia","source":"juicio","page":"img 7"}},
"claims":[
 {"subject":"lucia","predicate":"member_of","object":"lavanderas","source":"juicio","page":"img 7"},
 {"subject":"lavanderas","predicate":"size","source":"juicio","page":"img 7","speaker":"witness","speaker_id":"vecina","modality":"alleged","measures":[{"aspect":"present","amount":"20~ person","origin":"stated"}]}]}
```

## An institution, its officers and what it did

```json
{"collectives":{"justicia":{"description_es":"Justicia de Toledo: su corregidor, su alcalde mayor y sus tenientes","type":"office","place":"Toledo","source":"juicio"},
 "audiencia":{"description_es":"Real Audiencia y Chancillería de Valladolid","type":"office","place":"Valladolid","source":"juicio"}},
"institutions":[{"collective":"justicia","kind":"local_justice","unit":"system"},{"collective":"audiencia","kind":"high_court","unit":"one_body","names":["Chancillería de Valladolid"]}],
"institution_relations":[{"institution":"justicia","relation":"appeals_go_to","other":"audiencia","date":"1625","source":"juicio","page":"f. 12r","words":"vino en grado de apelacion de ante el alcalde mayor en la ciudad de Toledo","sure":3}],
"institution_powers":[{"institution":"audiencia","power":"free","stance":"has","over":"Una mujer tenida por esclava","date":"1625","source":"juicio","page":"f. 12r","words":"declaramos por libre a la dicha Catalina","sure":3}],
"institution_acts":[{"event":"causa","institution":"justicia","office":"alcalde mayor","person_named":"el doctor Gago","role":"judged","basis":"in_the_words","source":"juicio","page":"f. 12r","words":"el doctor Gago, alcalde mayor en la ciudad de Toledo","sure":3}],
"source_makers":[{"source":"juicio","institution":"audiencia","role":"made","basis":"from_the_shelfmark","sure":2}]}
```

Look first whether the body is here (`find.py`), and use its `C-…`. The institution is that same collective: do not enter a second one. In a city with several courts, if the paper does not say which, enter `"unit":"unsure"`. The words of the example are invented: copy those of your document.

## An event

One for each act. The place always with its role. `reality` says if it is established or only alleged.

```json
{"events":{
 "causa":{"title_es":"La Inquisición de Murcia procesa a una lavandera por hechicería","type":"PROSECUTION","date":"1625","place":"Murcia","place_role":"decided","reality":"established","level":"main","description_es":"Una vecina la acusa de curar con palabras. No consta el resultado.","offences":["sorcery"],"source":"juicio","page":"img 1-12"},
 "bando":{"title_es":"Bando que prohíbe a los libertos quedarse en la ciudad","type":"RULE","date":"1626-05","place":"Murcia","place_role":"took_effect","reality":"established","level":"main","groups":["LEG.FREED"],"description_es":"Manda salir en veinte días a los libertos sin oficio. No consta que se cumpliera.","source":"carta","page":"img 4",
  "impacts":[{"group_code":"LEG.FREED","domain":"residence","direction":"worsens","mechanism":"relocate","scope_ordered":"locality","basis":"text"}]}},
"claims":[
 {"subject":"bando","predicate":"threatens","source":"carta","page":"img 4","speaker":"administration","penalties":[{"kind":"banishment","state":"threatened"}]}]}
```

- **An accusation that its author withdrew** is a `PROSECUTION`, with the outcome `complaint_withdrawn` on both sides. It does not prove that they consented, nor that it was false.
- **The same act every year, with no names** (alms, a payment so that people go away) is one event, with the first and last year in `date` and `"date_kind":"several_dates"`. The sums of each year go in claims, each with its year.
- **A letter is given in one place and used in another.** The town at the foot of a safe-conduct says where it was signed: `"place_role":"decided"`. It does not prove that the person was there.

### A decision taken in one place that falls on another

`place` with `"place_role":"decided"` is the seat of whoever decided. `places_affected` lists where it fell: the town of the person pardoned, the kingdom from which people are expelled, the valley whose alms a bull forbids. Give all of them. If it fell on the same town where it was decided, say that town again. The map draws both.

```json
{"events":{
 "bula":{"title_es":"El arzobispo prohíbe pedir limosna con licencias falsas en dos obispados","type":"RULE","date":"1626-05-02","place":"Sevilla","place_role":"decided","reality":"established","level":"main","groups":["POV.POOR"],"description_es":"Firma la orden en Sevilla para los obispados de Oviedo y León.","source":"carta","page":"img 4",
  "places_affected":[{"place":"Oviedo (Asturias)"},{"place":"León"}]}}}
```

If the document does not say where it fell and you work it out, add how sure you are and why. It will be shown as our deduction: `{"place":"Castilla","confidence":70,"reason":"La pragmática no nombra el territorio, y el Consejo legislaba para la Corona de Castilla"}`. The home of an accused person is not enough by itself: it goes in the person (`resides_in`, `vecino_of`).

## The part somebody had in an event

`accused` is not `convicted`. The clerk is not the speaker. A victim always needs a harm.

```json
{"claims":[
 {"subject":"lucia","predicate":"takes_part_in","object":"causa","value":"accused","modality":"charged","speaker":"prosecutor","source":"juicio","page":"img 1","offences":[{"code":"sorcery","our_words":"hechicería"}]},
 {"subject":"vecina","predicate":"takes_part_in","object":"causa","value":"witness","source":"juicio","page":"img 2"},
 {"subject":"lucia","predicate":"charged_with","stance":"denies","speaker":"self","modality":"alleged","source":"juicio","page":"img 9","offences":[{"code":"sorcery","our_words":"hechicería"}]}]}
```

A sentence, when there is one: `"value":"convicted"`, `"modality":"ruled"`, `"outcomes":[{"code":"convicted","date":"1626-02"}]`, `"penalties":[{"kind":"banishment","state":"ordered"}]`. Ordered is not carried out.

## A name applied to a person

Three voices, three claims. `term` only for a word that stands between «…» in your report; otherwise `term_unconfirmed`.

```json
{"claims":[
 {"subject":"lucia","predicate":"group","value":"ORI.MULATO","term_unconfirmed":"mulata","speaker":"witness","speaker_id":"vecina","stance":"affirms","modality":"alleged","source":"juicio","page":"img 2"},
 {"subject":"lucia","predicate":"group","value":"LEG.FREED","term_unconfirmed":"libre","speaker":"self","stance":"affirms","modality":"alleged","source":"juicio","page":"img 8"},
 {"subject":"lucia","predicate":"called","term_unconfirmed":"buena cristiana","value":"buena cristiana","speaker":"self","modality":"alleged","source":"juicio","page":"img 8"}]}
```

A name we work out: `"speaker":"researcher","modality":"deduced"`, with the reason in `note`. Never from a surname.

## Places and a journey

Say what each place was. Number the stops only if the source tells their order.

```json
{"claims":[
 {"subject":"lucia","predicate":"native_of","value":"Baza (Granada)","speaker":"self","modality":"alleged","source":"juicio","page":"img 8"},
 {"subject":"lucia","predicate":"was_in","value":"Lorca (Murcia)","presence":"passed_through","journey":"to-murcia","sequence":1,"speaker":"self","modality":"alleged","source":"juicio","page":"img 8"},
 {"subject":"lucia","predicate":"was_in","value":"Murcia","presence":"arrived","journey":"to-murcia","sequence":2,"date":"1605~","speaker":"self","modality":"alleged","source":"juicio","page":"img 8"},
 {"subject":"juan","predicate":"vecino_of","value":"Murcia","source":"juicio","page":"img 8"}]}
```

A presence that the text shows and does not say. He was a herdsman of Baza and was taken "guarding cattle by night"; later the court heard him in Murcia:

```json
{"claims":[
 {"subject":"juan","predicate":"resides_in","value":"Baza (Granada)","date":"..1600~","sequence":1,"speaker":"researcher","modality":"deduced","basis":"inferred","probability":85,"arguments":["+ the paper calls him a herdsman of Baza, taken while he guarded cattle","- it does not say where the cattle were"],"source":"juicio","page":"img 8"}]}
```

and on his part in the hearing, `"presence":"present"`.

The town where a court sits or a letter is signed goes on the event (`decided`), and never as `was_in`. Two possible places: `"places":[{"place":"…"},{"place":"…"}]`. A doubtful one: `"place_confidence":50`.

A place that `find.py place` does not know: write it all the same, and add it to a file `places.json` in your folder, in this shape. Look the coordinates up in a gazetteer and say which:

```text
{"places":[{"id":"L-villar-de-prueba-cuenca","name":"Villar de Prueba","type":"village","province":"Cuenca","region":"Castilla-La Mancha","country":"España","lat":40.00,"lon":-2.00,"radius_km":2,"coordinate_origin":"gazetteer","checked":1,"note":"IGN, Nomenclátor"}],
 "wordings":{"Villar de Prueba (Cuenca)":{"id":"L-villar-de-prueba-cuenca","confidence":95}},
 "not_located":{"El Villar":"Hay muchos y la ficha no da pista"}}
```

If the place has another usual name in English today ("Burdeos", Bordeaux), add `"name_en":"Bordeaux"`. Leave it out if the name is the same. It is never the name in a document: that goes in `place_names`.

### What a place was called, and who ruled it

Two lists of the batch. The date is the one that the document allows: `1625` says that it was so in 1625, `1625..` that it was so from then on. Enter what a document says of a whole territory on the territory, and join each town to it with `part_of`, if a document says that too.

```json
{"place_names":[
 {"place":"Lorca (Murcia)","name":"Lorca","language":"spa","kind":"in_a_document","date":"1625","source":"juicio","page":"img 8"}],
 "place_relations":[
 {"place":"Lorca (Murcia)","relation":"part_of","other_place":"Reino de Murcia","date":"1625","source":"juicio","page":"img 8","our_words":"El papel pone Lorca en el reino de Murcia","sure":3}]}
```

With a court, a lord or a chapter write `"collective":"…"` in place of `other_place`. If a treaty or a sale brought it about, `"event":"…"`. If two documents disagree, enter both.

### A case from outside Spain

It enters in the same way, with no other step. The place goes with its country in brackets, `Dax (Francia)`. The money goes with its system: `TOURNOIS`, `PARISIS` or `FRANC` for France. Words stay in their own language. The program does not compare French words with the claims that rest on them, so a second reader has to do it. If the people are not in the list of groups, do not put them under the nearest Spanish name: enter the word that the document gives them with `called`, and propose the group in your report. It is added in `pipeline/schema/groups.json`.

## Birth, age, marriage, children, death

The subject **is** the predicate of the object: Lucía is the mother of the girl.

```json
{"claims":[
 {"subject":"lucia","predicate":"age","value":"30~","date":"1625","speaker":"self","source":"juicio","page":"img 8"},
 {"subject":"lucia","predicate":"spouse_of","object":"juan","basis":"written","source":"juicio","page":"img 8"},
 {"subject":"lucia","predicate":"mother_of","object":"hija","basis":"written","source":"juicio","page":"img 8"},
 {"subject":"hija","predicate":"baptism","date":"1620-03-02","place":"Murcia","source":"juicio","page":"img 8"},
 {"subject":"juan","predicate":"death","date":"..1626","source":"carta","page":"img 4"}]}
```

Kinship that we propose: `"basis":"inferred","modality":"deduced","probability":70,"arguments":["+ …","- …"]`.

## Slavery, service and work

```json
{"claims":[
 {"subject":"amo","predicate":"master_of","object":"lucia","date":"..1615","speaker":"self","modality":"alleged","source":"juicio","page":"img 8","basis":"written"},
 {"subject":"lucia","predicate":"occupation","value":"lavandera","term_unconfirmed":"lavandera","source":"juicio","page":"img 7"}]}
```

Here "self" is wrong if Lucía is the one who tells it, because the subject is her master. Then write `"speaker":"litigant","speaker_id":"lucia"`, or the kind of speaker she is in that act.

## Money

`in` is received, held or owed to them. `out` is paid or owed by them. Read who pays before writing it.

```json
{"claims":[
 {"subject":"lucia","predicate":"property","value":"Pagó con su marido ochenta ducados por su libertad","date":"1615~","speaker":"self","modality":"alleged","source":"juicio","page":"img 8","money":[{"kind":"freedom_price","amount":"80 ducado","system":"CAS","direction":"out","payment":"paid","paid_by":"self"}]}]}
```

## What somebody was made to suffer

The harm is an event of its own when it has its own day, or its own teller.

```json
{"events":{"tormento":{"title_es":"Lucía de Muestra dice que la interrogaron con tormento","type":"VIOLENCE","date":"1625","place":"Murcia","place_role":"happened","reality":"alleged","level":"main","description_es":"Lo cuenta ella. El acta no lo recoge.","speaker":"self","source":"juicio","page":"img 11"}},
"claims":[
 {"subject":"tormento","predicate":"part_of","object":"causa","source":"juicio","page":"img 11"},
 {"subject":"lucia","predicate":"takes_part_in","object":"tormento","value":"victim","speaker":"self","modality":"alleged","source":"juicio","page":"img 11","harms":[{"code":"torture","our_words":"dice que le dieron tormento"}]}]}
```

## Two people who may be one

```json
{"persons":{"otra":{"name":"Lucía de Muestra","sex":"female","level":"connected","not_to_confuse_with":"la lavandera de Murcia procesada en 1625","summary_es":"Vendía fruta en Cartagena en 1626."}},
"claims":[
 {"subject":"otra","predicate":"was_in","value":"Cartagena (Murcia)","presence":"present","date":"1626","source":"carta","page":"img 6"},
 {"subject":"otra","predicate":"possibly_same","object":"lucia","basis":"inferred","modality":"deduced","speaker":"researcher","probability":35,"arguments":["+ mismo nombre y tierra","- otro oficio, y nadie las une"],"source":"carta"}]}
```

## What a scholar says

```json
{"claims":[
 {"subject":"lucia","predicate":"testimony","value":"Una autora cree que la acusación nació de una deuda","speaker":"scholar","speaker_id":"A. Autora","modality":"alleged","source":"estudio","page":"p. 40"}]}
```

## The document behind a study

The study is what we read; the trial that it cites is what the reader wants to reach. First try to read it. If you cannot:

```json
{"primary_sources":[{"source":"estudio","reference":"AHN, Inquisición, 1999, Exp.9, f. 12","stated_by":"scholar","note":"Sin imágenes en PARES. No lo hemos visto"}]}
```

With `event` or `claim` it backs only that one. If the document is already here, use `primary_source` with its `F-…` in place of `reference`.

## What was read, what was not, and what is only a lead

```json
{"readings":[{"source":"juicio","images_read":"1-12","images_not_read":"13-39","copied":"extract","not_copied":"Las respuestas de los testigos 3 a 9","reader":"ai_model","read_on":"2026-12-24"}],
"discarded":[{"what":"Otra Lucía, de Cádiz","reason":"Solo coincide el nombre"}],
"leads":[{"what":"Pleito de una lavandera liberta en Murcia, 1618","seen_in":"Buscador de PARES, solo el título","date":"1618","place":"Murcia"}]}
```

`copied` says how much of the document you copied: `whole`, `extract`, `summary` or `nothing`. With an extract or a summary, `not_copied` says what is missing.

## A search, and how much was read

```json
{"searches":[{"id":"lavanderas-murcia-1600-1650","question":"Lavanderas libertas ante los jueces de Murcia","where_searched":"Archivo Municipal de Murcia, pleitos","period":"1600..1650","chosen_by":"sequence","unit":"pleito","units_total":412,"units_read":60,"units_with_findings":2,"status":"partial","limits":"Leídos los 60 primeros"}]}
```

If you do not know how many there are, or how many you read, leave the number out and say so in `count_note`. A search that found nothing is entered too. The example is invented.

## On what basis somebody defines a group

```json
{"group_bases":[{"claim":"alegato","source":"juicio","page":"f. 12r","group":"COM.GITANO","group_named":"gitanos","basis":"way_of_life","words":"son gitanos los que andan sin casa","told":"stated","use":"defines","speaker":"litigant","sure":3},
{"claim":"alegato","source":"juicio","page":"f. 12r","group":"COM.GITANO","group_named":"gitanos","basis":"descent","words":"y no por ser hijos de gitanos","told":"stated","use":"rejected","speaker":"litigant","sure":3}]}
```

One row for each basis, always with the exact words. The words of the example are invented. Two people of one lawsuit may define the same group in two ways: that disagreement is what we want to see.

## A rule that somebody invokes

```json
{"rules_invoked":[{"claim":"alegato","source":"juicio","page":"f. 12r","rule":"Privilegio de la villa, de fecha que no se dice","given_as":"summarised","our_words":"Que los vecinos no paguen portazgo","rule_read":"not_read","invoked_by":"litigant","only_known_from_this_side":true}]}
```

The document says that somebody leaned on the rule. It does not show that the rule existed or that it said so. When you have read the rule itself, name its document in `rule_source`.

## One life from several records

When several people of the database are probably one, but it is not sure enough to merge them (95), they can form a **joined life**. Each keeps its identifier, its sources and its words. The website shows one profile and one route, says how sure we are, and draws differently the stretches between two records, because no source tells them. It can be undone, and nothing is lost.

Three conditions: at least 80 that **all** the records are one person, and not only each pair; at least one reason beyond the name and the title (the same companion, the same relative, the same paper, a journey that fits in the days there were); and arguments for and against each link. Below that, only `possibly_same`. If a link is weak, leave that record out and join the rest.

Put it in the file `lives.json` of your folder:

```text
[{"main":"P-0000000000a1","probability":80,
  "reason":"La misma pareja de caldereros vuelve al mismo pueblo dos años después.",
  "records":[{"person":"P-0000000000a2","linked_to":"P-0000000000a1","link_probability":85,"probability":80,
    "arguments":["+ mismo oficio y la misma compañera, Marina","- dos años sin noticias, y el apellido es corriente"]}],
  "clashes":[{"kind":"age","claims":["H-0000000000b1","H-0000000000b2"],"note":"Uno dice treinta años y el otro, cuarenta."}]}]
```

`main` is the one whose name stands for the life. `probability` of a record is the chance that it is the main person. `linked_to` is the record with which the link is argued. `clashes` says what does not fit, with the claims if there are any: both statements stay. Kinds: `place`, `age`, `sex`, `date`, `other`. The arguments are shown to readers, so write them in plain Spanish.

## The reasons that a document gives

A lawsuit or a petition may argue: she was born free, they have no trade, their grandparents already grazed there. Those reasons go in a file of their own, `arguments.json`, in the same folder as the batch, with the exact words, who gives them and which other reason they answer. [docs/ARGUMENTS.md](../docs/ARGUMENTS.md) explains it, and `python3 tools/check_arguments.py contributions/<folder>` checks it. An argument is never a fact and gives nobody a group: what happened and what somebody was called still go in the batch as events and claims.

## A novel, a tale, a play or a song

What a literary work says about a group goes in `works.json`, in a folder with its report, and never in the batch as a person, an event or a claim. The book becomes a document of the database by itself, from its link: do not add it to `sources`, unless it is also the source of facts about real people. It keeps the work, the edition that was opened, the characters, what happens to them and the exact words with who says them. [docs/WORKS.md](../docs/WORKS.md) explains it, and `python3 tools/check_works.py contributions/<folder>` checks it. If the work names a real person of the database, link the character with `real_person` and leave the record of the person as it is.

## Who says what, and whether they say yes

A petition tells what somebody else said, and a judge repeats it. To keep those voices apart, every new text is broken down in `sayings.json`, in the same folder: who speaks inside whose words, what can be said, and whether they affirm it, deny it, put it in an "if" or order it. [docs/SAYINGS.md](../docs/SAYINGS.md) explains it, and `python3 tools/check_sayings.py --show contributions/<folder>` checks it. It never replaces the claims of the batch, and is not added to them.

## Everything was looked at

`pass.json`, in the same folder, answers every question of [the list](../docs/READING_PASS.md#the-questions) for each text: `"filled"`, `"nothing"`, or for the judgements that need a second reader `{"not_done":"why"}`. `python3 tools/check_pass.py --start contributions/<folder>` prints one to finish. [The example](../contributions/example-area/pass.json) is complete.
