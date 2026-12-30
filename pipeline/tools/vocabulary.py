"""Controlled vocabularies, version 3. VOCAB[list][code] = (label_en, label_es, definition_en or None).
Line: code|label in Spanish|definition in English. The English label is the code without underscores, unless a fourth part gives another.
A code may be added, with a definition. Renaming one needs a migration. Groups live in schema/groups.json."""
import json,os
GROUPS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../schema/groups.json'),encoding='utf-8'))['groups']
def _v(t):
    o={}
    for l in t.strip().split('\n'):
        c,es,d,*en=(x.strip() for x in l.split('|')); o[c]=(en[0] if en else c.replace('_',' ').lower(),es,d or None)
    return o
LIFE="""birth|nacimiento|
baptism|bautismo|
marriage|matrimonio|
death|defunción|
burial|entierro|
age|edad|A figure in value
native_of|natural de|Where the person is said to come from. It does not place them there on that day: the day it was said goes in date_said
vecino_of|vecino de|Holds the legal status of vecino (recognised householder) of a place
resides_in|reside en|
was_in|estuvo en|The source places the person there
occupation|oficio|Trade or post. value: in our words; term: the word of the source, required
marital_status|estado civil|
group|grupo|Somebody applies to the person one of the names in the list of groups. A charge is not a name: it goes in offences
called|llamado|Any other word that classes a person, also the unmarked ones: cristiano viejo, de sano juicio, natural del reino. term required, contrast and grounds if given
charged_with|acusado de|A charge with no known case: detail in offences. If the case is an event, use takes_part_in
language|lengua|
appearance|aspecto|
dress|traje|
signature|firma|Signs, or what the source says about signing
property|bienes|Money, goods or work of the person; detail in money
health|salud|
sentence|condena|A punishment, when the case itself is not an event; detail in penalties
testimony|declara|
custom|costumbre|
condition|situación|Household, housing, tax status, literacy or hunger; detail in codes
sex|sexo|On a person, only when a source discusses, disputes or changes it. On a collective, its make-up: male, female or mixed
gender_reading|lectura de género|Somebody (a party, a scholar or we) argues that being a woman or a man shaped what happened. Speaker and stance required; value gives the argument
other|otro|Free text; only if nothing else fits"""
ABOUT="""size|tamaño|A figure somebody gives about an event or a collective; detail in measures. Speaker required
nature_is|es de tipo|What kind of collective it is, by whom; value is a code of collective_type
occurred_on|ocurrió en fecha|When an event happened, according to one source
occurred_at|ocurrió en lugar|A place of an event, according to one source; value says what the place is (place_role)
reality_is|realidad|Whether an event happened, was ordered, alleged…, according to one source; value is a code of reality
started_by|iniciado por|Who set a case or measure going; value is a code of starter, object the person or office if known
threatens|amenaza con|The punishment a law, an order or an edict announces for whoever breaks it; detail in penalties, with state threatened. On an event
law_applied|ley aplicada|Whether the ordinary law was applied, set aside or dispensed with, according to a speaker; value is a code of law_use
at_stake|en juego|What the parties stood to win or lose, in plain words
proof|prueba|Something examined as proof in a case. value: what it was, codes: its kind and its result, object: the person examined, speaker: who brought it"""
TIE="""father_of|padre de|tie_kind says birth, adoptive, foster or step
mother_of|madre de|tie_kind says birth, adoptive, foster or step
spouse_of|cónyuge de|
partner_of|pareja de|
betrothed_to|prometido de|
sibling_of|hermano de|
relative_of|pariente de|value says which kinship: the subject is the value of the object
godparent_of|padrino de|
guardian_of|tutor de|
master_of|amo de|Owner of an enslaved person, or master of a servant. The owner can be a collective: a convent, an order
employer_of|patrón de|Pays the other for work. Can be a collective
teacher_of|maestro de|
business_partner_of|socio de|
travels_with|viaja con|
lives_with|convive con|The source says that they lived together
accuses|acusa a|Either side can be a collective
tied_to|vinculado a|Any other tie; value says which, tie_kind its kind. Either side can be a collective
possibly_same|quizá el mismo|Two records, or two collectives, may be one; probability required"""
LINK="""takes_part_in|participa en|value is the role. An office takes part as judge or enforcer through its collective
member_of|miembro de|Person in a collective. value: the role inside it, if any (captain, prior, secretary); term: the word of the source
stays_in|permanece en|Stay in an institution or a place of confinement
part_of|parte de|An event inside a larger one, or a collective inside another. Those in the part are already counted in the whole
continues|continúa|A collective that carries on another"""
EVLINK="""cause_of|causa de|Somebody says that one led to the other. The next step of a case is follows
follows|sigue a|Comes after it in the same matter; nobody says that it was caused by it
responds_to|responde a|
carries_out|ejecuta|
revokes|revoca|value: whole, part, reduced, suspended or pardoned
contradicts|contradice|
cites|cita|"""
codes=lambda t:[l.split('|')[0] for l in t.split('\n')]
ATTRIBUTES=codes(LIFE); ABOUT_THINGS=codes(ABOUT); TIES=codes(TIE); LINKS=['takes_part_in','member_of','stays_in']; EVENT_LINKS=['part_of']+codes(EVLINK); COLLECTIVE_LINKS=['part_of','continues','possibly_same']
COLLECTIVE_MAY=['master_of','employer_of','accuses','tied_to','business_partner_of','teacher_of','guardian_of']
PLACE_ATTRIBUTES=['native_of','vecino_of','resides_in','was_in']
SYMMETRIC=['spouse_of','partner_of','betrothed_to','sibling_of','relative_of','business_partner_of','travels_with','lives_with','tied_to','possibly_same']
MORE_VOCAB=dict(   # codes that the program works out for the public tables; nobody enters them
voice=_v("""period|de la época|Somebody of the time says it, in the document itself
period_as_reported|de la época, según otro|Somebody of the time says it, but we have it through a catalogue, an index or a study
modern|moderna|A scholar or a cataloguer says it
ours|nuestra|It is our own reading
not_recorded|no consta|Nobody has noted who says it"""),
named_by=_v("""period|de la época|Somebody of the time gives the name, in the documents of this event
period_as_reported|de la época, según otro|The same, but we have it through a catalogue, an index or a study
in_the_passage|en el pasaje copiado|A passage copied from the document of this event has the word. Nobody has noted who says it, nor of whom: read the passage
only_in_another_paper|solo en otro documento|Somebody of the time calls one of them so, but not in the documents of this event
modern|moderna|A scholar or a cataloguer gives it
not_recorded|no consta|Nobody has noted who gives it
ours|nuestra|Nobody recorded in this event gives it, and no passage copied from its document has the word: it is where we file it"""),
case_measure=_v("""offence|cargo|What the person is charged with
denied_offence|cargo negado|Somebody says that they did not do it
outcome|final|How the case ended
denied_outcome|final negado|Somebody says that it did not end so
penalty|castigo|A punishment asked for, ordered or carried out: read detail
denied_penalty|castigo negado|Somebody says that it did not happen
threatened_penalty|castigo con que se amenaza|What a law or an order threatens: it fell on nobody
conditional_penalty|castigo bajo condición|Ordered against somebody only if something happens, such as breaking the banishment. Whether it was ever carried out is not said: never count it as a punishment. The condition is in penalties
harm|daño|What the person suffered
denied_harm|daño negado|Somebody says that they did not suffer it"""),
event_size_state=_v("""one_figure|una cifra|Everybody who gives a figure gives the same
range|entre dos cifras|From the lowest to the highest that one speaker allows
rival_figures|cifras rivales|The sources give different figures: show them all
words_only|solo palabras|"Many", "some": no number
parts_only|solo partes|There are figures for a part of them, not for the whole
size_of_a_group_in_it|tamaño de un grupo que participó|The recorded size of a group that took part, not of the event
no_figure|sin cifra anotada|Nobody has entered one. The text of the event may give a number"""),
office_basis=_v("""stated|lo dice la fuente|The source says who decided
judge_in_the_case|juez del caso|Whoever judged the event to which the sentence belongs
judge_of_the_case_we_matched|juez del caso que emparejamos|The sentence names no event: we took the only case of that person in that document whose dates allow it
seat_only|solo la sede|We know only the town of the court"""),
birth_basis=_v("""documented|documentada|A source gives the date of birth
baptism|por el bautismo|The date of the baptism: born then or a few days before
before_baptism|antes del bautismo|Born some time before a baptism that was not that of a newborn child
computed|calculada por la edad|Worked out from an age that somebody gives: one or several years wide
computed_ages_disagree|calculada por edades que no concuerdan|Worked out from ages that do not agree with one another: read them"""),
composed_by=_v("""party|la persona interesada|The person concerned chose the words, also through a notary
lawyer|un letrado o procurador|
authority|una autoridad|
not_stated|no consta|"""),
reaches_us=_v("""copied|copiado|The text itself is there
retold|contado por otro|Somebody else reports it: "he said that…"
not_stated|no consta|"""),
discourse=_v("""legal|legal|Courts, and the making of general rules: laws, petitions to the Cortes, ordinances. A document copied into a lawsuit too
administrative|administrativo|The crown and its officers dealing with one case
religious|religioso|Sermons, catechisms, letters and writings of the Church
scholarly|erudito|Studies and treatises
press|prensa y debate público|Press and public debate, pamphlets too
literary|literario|Novels, tales, plays, poems, sketches
oral|oral|Songs, sayings and tales passed on by word of mouth
private|privado|Letters and documents not meant for others"""),
argument_text_kind=_v("""petition|petición|
claim|demanda|
answer|contestación|
reply|réplica|
appeal|recurso|
ruling|sentencia|
order|orden|
letter|carta|
report|informe|
statement|declaración|
deed|escritura|
testament|testamento|
power_of_attorney|poder|"""),
reasons_given=_v("""given|las da|The decision gives its reasons
none_given|no da ninguna|The decision was read whole and gives no reason
left_out_by_edition|la edición la quita|What we read is an edition or a summary that leaves the reasons out. The document may give them: say in the note which edition it is"""),
argument_kind=_v("""origin|origen|Birth, descent, homeland
character|carácter o costumbres|Habits, language, way of living
offence|delito o condena|An offence charged to the person, or a punishment already received: theft, flight, rebellion, galleys, banishment broken. Also when it is denied. The damage or danger itself is harm
comparison|comparación|
harm|daño o peligro|Danger or damage, to them or by them
status|condición|Free, enslaved, resident, a body or not
right|derecho|Custom, possession, title, proof, law
worth|valía|Honour, religion as merit
measure|medida|What should be done
motive|motivo|Why somebody does it"""),
work_form=_v("""novel|novela|A long story in prose
short_novel|novela corta|A short novel, as those of Cervantes
tale|cuento o leyenda|A short story or legend
play|teatro|Written to be performed
poem|poema|In verse, to be read
song|canción|In verse, to be sung
sketch|cuadro de costumbres|A picture of customs
essay|ensayo|An essay with literary aim
other|otra|Another form: say which in the note"""),
work_truth=_v("""fiction|ficción|The work is presented as invented
presented_as_true|dice que ocurrió|The work says that it happened
mixed|mezcla|Invented things mixed with things presented as true"""),
work_read=_v("""whole|entera|Read whole
part|en parte|Read in part: the note says which
not_opened|sin abrir|Not opened"""),
work_read_from=_v("""image|imagen|Read on the image of the page
ocr|texto de máquina|Read in a text made by a machine, and nobody has looked at the image yet"""),
edition_kind=_v("""first|primera|First edition
later|posterior|A later edition of its time
collected|obras reunidas|In collected works
facsimile|facsímil|A facsimile
modern|moderna|A modern edition
unknown|no se sabe|Not known"""),
character_kind=_v("""fictional|inventado|Invented by the work
real_person_in_fiction|persona real en una ficción|Somebody who existed, as the work imagines them
presented_as_real|la obra dice que existe|The work tells of them as somebody who exists or existed. It is what the work claims, and nobody has checked it: a real person whom we have found goes in real_actor_id
unclear|no está claro|The work does not let us know"""),
character_sex=_v("""male|hombre|A man
female|mujer|A woman
unknown|no se dice|Not said
group|grupo|Several people together"""),
work_place_kind=_v("""real|real|The place exists
invented|inventado|The place is invented
not_located|sin localizar|We do not know which place it is"""),
work_place_role=_v("""set_there|ocurre allí|The scene happens there
told_of|se cuenta|Somebody tells of it"""),
voice_in_work=_v("""author|autor|The author, in their own name
narrator|narrador|The voice that tells the story
character|personaje|A character. It is not what the author thought
stage_direction|acotación|A stage direction
lyric|voz lírica|The voice of a poem or song
quoted_text|texto citado|A text quoted inside the work"""),
name_use=_v("""applied|aplicado a otros|The speaker puts others under the name, or in the group without saying the name
claimed|asumido|The speaker takes it for themselves, or speaks as one of the group
denied|negado|The speaker denies the name itself, and not something tied to it
given_up|abandonado|The speaker gives it up
mocked|burlado|The speaker mocks the name itself, and not something tied to it
replaced|cambiado por otro|The speaker puts another word in the place of the name
forbidden|prohibido|Somebody forbids the use of the name
untouched|sin tocar|The words do nothing with the name"""),
attribute_stance=_v("""affirmed|afirmado|The speaker ties it to the name
denied|negado|The speaker says that it is false. The name can stand
mocked|burlado|The speaker mocks it, or those who believe it
reported|contado|The speaker tells that others say it, without taking it up"""),
attribute_of=_v("""all|de todo el grupo|Of every one of the group. If denied: none of them is so
not_all|no de todos|Denied of every one, and so granted of some
these|solo de estas personas|Only of those spoken of"""),
argument_side=_v("""for|a favor|Of those to whom the name is applied
against|en contra|Against those to whom the name is applied
neither|ni a favor ni en contra|
unclear|no está claro|"""),
argument_act=_v("""states|afirma o niega|It says that something is so, or that it is not
doubts|duda|
asks|pide|
orders|manda|"""),
argument_link_kind=_v("""answers|contesta|It replies on the same point
decides_on|decide sobre|A ruling or an order settles it
takes_up|retoma|It gives the same reason again, or relies on it"""),
argument_link_basis=_v("""stated|lo dice el documento|The document itself says that one replies to the other
inferred|lo deduce un lector|A reader saw it"""),
reading_level=_v("""document_tells|lo cuenta el documento|The document tells what was done with the word
words_show|lo muestran las palabras|The words themselves show it
cannot_tell|no se puede saber|What we have read does not tell"""),
reading_state=_v("""proposal|propuesta|Nobody has accepted it yet
accepted|aceptada|A person has accepted it
rejected|rechazada|A person has rejected it"""),
text_state=_v("""as_transcribed|tal como se transcribió|The whole passage
left_out_belongs_to_somebody_else|es de otra edición|The words come from somebody else's edition: only the reference is here"""),
)
VOCAB=dict(
predicate=_v('\n'.join([LIFE,ABOUT,TIE,LINK,EVLINK])),
method=_v("""image|imagen|Read in the image of the document
blind_rereading|relectura ciega|The report says that it was read twice, the second time without seeing the first. What the comparison gave is in passage_checks, if anybody recorded it
htr|HTR|Automatic reading of handwriting
ocr|OCR|Automatic reading of print
catalogue|catálogo|Known only from an archive catalogue entry
index|índice|Known only from an index
study|estudio|Taken from a modern study
search|búsqueda|Search result, not opened"""),
source_type=_v("""case_file|expediente|
register|libro registro|
letter|carta|
royal_order|cédula|
parish_entry|partida|
gazette|gaceta|
press|prensa|
early_print|impreso antiguo|
book|libro|
article|artículo|
catalogue|catálogo|
database|base de datos|
novel|novela|The book carries a novel, or several
short_novel|novela corta|
tale|cuento o leyenda|
play|teatro|
poem|poema|
song|canción|
sketch|cuadro de costumbres|
essay|ensayo|
own_report|informe nuestro|A working report of this project. Not a source: the document behind it has not been identified
other|otro|"""),
source_role=_v("""of_the_time|documento de la época|Made when things happened, by those who took part or by those who told them then: courts, parishes, offices, letters, newspapers
literature|literatura|It carries a novel, a play, a song or the like. What it tells may be invented
study|estudio moderno|Somebody later studies the past, or edits old documents
finding_aid|instrumento de búsqueda|A catalogue, an index or a database that leads to documents
ours|nuestro|A working report of this project"""),
level=_v("""main|principal|A main subject of the record: we follow this life or this event
connected|relacionado|Kin, neighbours and others we follow in part
background|contexto|Judges, officials, owners and others needed to understand the rest"""),
modality=_v("""recorded|consta|The source states it as a fact
alleged|alegado|A party says so
charged|imputado|An accusation
ruled|declarado|A judge or authority ruled it
ordered|ordenado|Ordered; it may not have happened
deduced|deducido|Deduced by us or by a scholar
asked|preguntado|A question put to a witness or a party. Nobody states it, so it is never counted"""),
status=_v("""current|vigente|Stands
disputed|en disputa|Rival versions stand
provisional|provisional|Needs another check
superseded|sustituido|It was so, and something later took its place: a sentence changed on appeal. Not an error. claim_links says by what
overruled|dicho y luego negado|It was truly said, and later withdrawn by whoever said it or declared false by an authority. The words are real; what they say is not sustained
corrected|corregido|OUR error: replaced by a better reading
refuted|refutado|OUR error: shown to be wrong. Kept so that it does not come back"""),
undermined=_v("""rests_on_refuted|se apoya en algo refutado|It cites a claim that has since been corrected, refuted or withdrawn
event_refuted|evento refutado|The event it belongs to has been refuted
source_contested|fuente cuestionada|Somebody says that the document is forged, altered or misdated
joined_since|unidos después|It was a doubt whether two records are one. They have been joined since, so there is no doubt left to count"""),
made_by=_v("""reader|lector|Written by whoever read the document
builder|programa|Taken by the builder from the block of an event or a collective
decision|decisión|Entered by a decision"""),
speaker=_v("""self|la propia persona|The subject of the claim speaks. On an event, whoever tells it
family|familia|
neighbour|vecino|
rumour|rumor|
complainant|denunciante|
litigant|parte|Say on whose side in on_behalf_of
witness|testigo|Name required, or not_named
prosecutor|fiscal|
judge|juez|
inquisition|Inquisición|Say which tribunal in speaker_id
administration|administración|
clergy|clero|
physician|médico|
master|amo|
lawyer|letrado|Say for whom in on_behalf_of
clerk|escribano|The clerk in their own words, not somebody else's statement
press|prensa|
scholar|estudioso|
cataloguer|catalogador|
researcher|nosotros|This project
not_recorded|no consta|The report does not say who speaks"""),
coercion=_v("""prisoner|preso|
threat_of_torture|amenaza de tormento|
torture|tormento|
other|otra|"""),
stance=_v("""affirms|afirma|The speaker applies the name
denies|niega|The speaker rejects that the name applies. The opposite word, if given, goes in contrast. To reject only a trait tied to the name, or what should follow from it, is not this
doubts|duda|
disputes_grounds|impugna el motivo|Does not discuss the name, or the charge, but rejects the reason given for it
reports|refiere|Repeats what others say
ironic|ironiza|Uses the name in mockery or irony, without applying it
compares|compara|Says that they live or look like others so called, not that they are"""),
basis=_v("""written|escrito|The source writes the tie
inferred|inferido|We infer it; probability required
not_given|sin decir|The reader did not say which"""),
impact_basis=_v("""text|texto|
documented_consequence|consecuencia documentada|
inference|inferencia|"""),
role=_v("""affected|afectado|
victim|víctima|A coded harm, or harm_not_stated, is required
petitioner|solicitante|
accused|acusado|
convicted|condenado|
complainant|denunciante|
claimant|demandante|Sues or claims in a civil suit
defendant|demandado|Is sued in a civil suit
witness|testigo|
summoned|citado|Called by a court or an authority, and the document does not say in what capacity: «para la práctica de cierta diligencia». They may be a witness, a party, a relative or under suspicion, and nobody has said which
judge|juez|A person or an office
enforcer|ejecutor|
protector|protector|
beneficiary|beneficiario|
author|autor|
signatory|firmante|Party to a contract
clerk|escribano|Writes the statement down. The words are those of whoever speaks
countersigner|refrendador|Signs an order of the king, or of another authority, after them and because of their office (refrendar), so that it holds. Not the clerk who writes it down, and not a party to a contract
mentioned|mencionado|"""),
event_type=_v("""RULE|norma|Pragmatic, general order, ordinance, statute
MEASURE|medida|Expulsion, levy, distribution, confiscation, registration
PROSECUTION|causa|Inquisitorial or criminal case, wanted notice, auto de fe
LAWSUIT|pleito|Suit over freedom, descent, goods, vecindad or honour
GRACE|gracia|Licence, safe-conduct, pardon, privilege: the legal form of the act. Whether it helped is in the impacts. Not a freedom: that is FREEDOM|favour or pardon
FREEDOM|libertad|Somebody stops being enslaved or captive, or is said to: a court or a government declares them free, the owner frees them, or a ransom is paid. In what way is in the field freedom. The suit itself stays LAWSUIT, and a licence to beg for a ransom stays GRACE|freedom
JURISDICTION|competencia|Clash between jurisdictions
OWN_ACTION|acción propia|What people do for themselves, together or alone, that is not a lawsuit: flight, plea, concealment, revolt. Whether it was resistance is for whoever reads to argue
VIOLENCE|violencia|Assault, robbery, rape, abduction, lynching
TRAFFICKING|trata|Capture, sale, bequest and transfer of people. Ransom and manumission are FREEDOM
CATASTROPHE|catástrofe|Epidemic, earthquake, plague, famine, shipwreck: what falls on a place or on many at once
DEATH_IN_CUSTODY|muerte bajo custodia|One person or many die while an authority or an institution holds them or has them in its charge: prison, galleys, fortress, torture, workhouse, foundling home. It does not say whose fault it was: that is a claim, with its source. An execution stays PROSECUTION and a killing stays VIOLENCE|death in custody
DEATH|muerte|Somebody dies outside custody, of illness, accident, hunger or by their own hand, and the death is what is told. A disaster for a whole place is CATASTROPHE|death
RELIEF|asistencia|Hospital, alms
ASSOCIATION|asociación|Confraternity, guild, company
EXPEDITION|expedición|Voyage, conquest, exploration
EVERYDAY|cotidiano|Work, trade, food, rite, business"""),
freedom=_v("""recognised|reconocida|A court, a government or another authority declares that somebody is free. It states a right, and is not a favour. In a lawsuit, how it ends as far as we know
denied|negada|A court or an owner refuses it. In a lawsuit, how it ends as far as we know
some_not|a unos sí y a otros no|The same decision frees some and not others, or says nothing of them|some freed and others not
given|dada por quien los tenía|A letter, a will or the word of whoever held them|given by whoever held them
on_condition|con condición o para más tarde|After so many years of service, when somebody dies, or if a sum is paid. Nobody says here that the day came|with a condition, or for later
paid_for|pagada|A price or a ransom is paid, by themselves, their kin, alms or anybody else|paid for
by_law|por ley|A rule frees everybody of a class|by law
not_said|no se dice cómo|They come out free, and the source does not say how|not said how"""),
reality=_v("""established|constatado|
alleged|alegado|
ordered|ordenado|Ordered; it may not have been done
attempted|intentado|
disputed|disputado|
absence|ausencia|The source says that this was NOT there or did not happen ("there are no gitanos here"). Left out of counts and maps
versions_differ|las versiones difieren|Only in the summary of an event: its sources disagree. Read the claims reality_is"""),
place_role=_v("""happened|ocurrió allí|
decided|se decidió allí|Seat of the authority that decided or issued it. It does not place the people there
took_effect|tuvo efecto allí|
published|se publicó allí|
lived_there|vivía allí|Home of the person concerned
unknown|sin saber|The report gives the place without saying what it is"""),
presence=_v("""lived|vivió allí|
present|estuvo allí|The source places them there and says nothing about arriving or leaving
arrived|llegó allí|
left|salió de allí|
passed_through|pasó por allí|
bound_for|iba hacia allí|Nobody says that they arrived
sent_to|enviado allí|By an order. Nobody says that they arrived
sought_in|buscado allí|An authority looked for them there. It does not place them there
barred_from|desterrado de allí|Forbidden to be there: the place of a banishment
not_there|no estaba allí|The source says that they were NOT there"""),
date_kind=_v("""within|en algún momento entre|At some point between the two dates
duration|de principio a fin|It lasted from the first to the last
several_dates|varias fechas|It happened more than once in that time
scope_only|solo el ámbito|The years a report covers. It dates nothing
published|publicación|Date of the document that gives the news, not of the fact
unknown|sin saber|A range whose meaning nobody recorded"""),
calendar=_v("""julian|juliano|Old calendar in a place or at a date where the new one was already used elsewhere
year_from_christmas|año de la Natividad|The year begins on 25 December
year_from_incarnation|año de la Encarnación|The year begins on 25 March
year_from_easter|año desde Pascua|The year begins at Easter, as in most of France until the 1560s
gregorian|gregoriano|The new calendar, said where it is not to be expected: "new style"
spanish_era|era hispánica|Counted from 38 BC: the year of the document is ours plus 38
islamic|calendario islámico|Years of the Hegira
hebrew|calendario hebreo|Years from the Creation
republican|calendario republicano francés|France, 1793 to 1805
other|otro|See date_as_written"""),
date_basis=_v("""stated|la dice el documento|The document gives the date of the fact
from_the_paper|es la del documento|The document tells the fact without a date, and we took the date of the document
from_an_age|sale de una edad|Worked out from an age or a number of years
from_other_facts|sale de otros hechos|Placed before or after something else that has a date
from_a_study|la da un estudio|A modern study gives it, and we have not seen on what grounds"""),
time_of=_v("""historical|del hecho|When the thing happened or was so
documentary|del documento|When it was said or written down
research|de la investigación|When we read it or corrected it"""),
time_what=_v("""happened|ocurrió|An event
was_so|era así|Something said of a person, a collective or an event
born|nació|Birth or baptism
died|murió|Death or burial
name_used|se usaba el nombre|The name of a place
held|estuvo en vigor|A tie of a place with a territory, a power, a court or a bishopric
said|se dijo|
written|se escribió|A document, or a text inside it
printed|se imprimió|The edition of a work
read|se leyó|We, a document
corrected|se corrigió|We, an error of ours"""),
time_precision=_v("""day|día|
month|mes|
year|año|
range|entre dos fechas|
open|solo un límite|Before a date, or from a date on
none|sin fecha|"""),
place_name_kind=_v("""in_a_document|como la escribe un documento|
official|nombre oficial|The one that the authority used at that date
local|como la llaman allí|In the language of the place
other_language|en otra lengua|
former|nombre antiguo|No longer in use"""),
place_relation=_v("""part_of|es parte de|Lies inside a larger territory: a village in a county, a county in a kingdom
ruled_by|bajo el dominio de|The crown, state or lord that ruled there
court_district_of|distrito de|The court whose district it was in
diocese_of|diócesis de|The bishopric it belonged to
continues|continúa a|The same community, on another site or under another name
split_from|se separó de|
same_as|quizá el mismo que|Two entries of ours that may be one place"""),
holds_at=_v("""yes|sí|The date of the fact falls whole inside the time of the relation
since|desde entonces|It began before the fact, and nothing here says when it ended
perhaps|quizá|They overlap only in part, or one of the two has no sure limits"""),
starter=_v("""self|la propia persona|
kin|parientes|
neighbour|vecinos|
rival|rival|
officer|oficial|
higher_order|orden superior|
routine|rutina|visit, census, levy
unknown|sin saber|"""),
domain=_v("""liberty|libertad|
life_body|vida y cuerpo||life and body
property|bienes|
residence|residencia|
occupation|oficio|
worship|culto|
family|familia|
honour|honor|
institutional_access|acceso a instituciones|
customs|modo de vida|How they may dress, speak, call themselves or live: an order to leave the dress of the egipcianos|way of life"""),
direction=_v("""worsens|agrava|
eases|alivia|
maintains|mantiene|
mixed|mixta|
undetermined|indeterminada|"""),
mechanism=_v("""prohibit|prohibir|Forbids an act, a trade, a dress, a place
punish|castigar|A penalty laid down in a rule or a sentence. Violence without a sentence is attack; arrest before the sentence is confine, and torture to make somebody speak is attack
separate|separar|Keeps people of a group apart from the others who remain in the SAME place: quarter, seat, burial, fountain. Breaking up a family is remove_children or harm; an order to leave is relocate
relocate|trasladar|Makes them leave: expulsion, banishment, removal
confine|encerrar|Holds them inside: arrest, prison, hospital, house of refuge, quarantine
settle|asentar|Obliges them to live fixed in a place under the eye of an authority, or forbids them to leave it
register|registrar|Lists, counts or marks down people as a measure in itself: census, roll, list, inspection of papers
tax|gravar|Charges them a tribute, a duty or a contribution because of who they are. A fine is punish; goods seized are dispossess; money taken by threats is dispossess
mark|señalar|A visible sign imposed: badge, dress, sambenito, brand
insult|injuriar|Words that dishonour: an insult, a bad name, an argument about their kind. No measure behind them
accuse|acusar|Denounces, investigates or prosecutes: what falls on them is the suspicion, before any sentence
attack|agredir|Violence with no sentence behind it: blows, wounds, rape, killing. Also torture during a trial, whoever orders it: the harm torture on the claim of the person says so
enslave|esclavizar|Captures, sells, gives or keeps somebody as a slave
dispossess|despojar|Takes or keeps their goods, pay or house: seizure, embargo, extortion, robbery, unpaid wages. A fine or a confiscation ordered in a sentence is punish
refuse|denegar|Refuses or delays what was asked: a hearing, a licence, payment, freedom
disaster|catástrofe|Plague, drought, flood or fire: nobody decided it
demand_proof|exigir prueba|Must prove descent, freedom, trade, good conduct
force_labour|forzar trabajo|Makes them work without a free contract: galleys, mines, public works, service as a penalty or a levy
remove_children|quitar los hijos|Takes children from their parents: by order, by a sale, to be brought up by others
split_family|romper una familia|Parts a couple or a family by sale, captivity, prison or expulsion, when it is not only the children who are taken
protect|proteger|Forbids or stops a harm against them: safe-conduct, order not to molest them, punishment of whoever attacked them
exempt|eximir|Frees somebody from a rule, a tax, a charge or a punishment that would have fallen on them: licence, pardon, acquittal, commutation
recognise|reconocer|An authority declares that they have a right, a status or a neighbourhood, or that a name does not apply to them
assist|asistir|Gives help: food, shelter, money, care, ransom, legal help
admit|admitir|Lets them in where they were or could be kept out: a town, a guild, a brotherhood, an office, a convent"""),
grounds=_v("""descent|ascendencia|Parents, forebears, lineage
blood|sangre|Blood that is clean, stained or mixed, or that passes something on
race|raza o casta|The speaker says raza or casta, or tells of kinds of people told apart by nature. The word has meant different things: read it in the quotation, and never put today's meaning into it
nation|nación o país|The people or country that they are said to come from, also long ago, or being foreign
birthplace|nacimiento|The place where the person was born
religion|religión|Faith, baptism, rites
culture|cultura o costumbres|Customs, ceremonies, food, music, marriages: what they do in common
language|lengua|
dress|traje|
way_of_life|modo de vida|How they live: moving about, without a fixed home, without a master
residence|residencia|Where they live or are allowed to live
occupation|oficio|The trade, or having none
conduct|conducta|Things that they are said to do
character|carácter|A nature, vice or virtue that is laid to all of them
colour|color|
body|cuerpo|
illness|enfermedad|
sex|sexo|A speaker gives being a woman or a man as the reason, in words of the text
age|edad|
poverty|pobreza|
widowhood_or_marriage|viudez o matrimonio|
legal_status|condición legal|Enslaved, freed, free, resident, subject
allegiance|lealtad|Being loyal or a rebel, an enemy or a subject; taken in a just war or not
company|compañía|Whom they live or travel with
endogamy|matrimonio entre ellos|They marry or mix only among themselves, or are kept apart from the rest
upbringing|crianza|Who brought them up, whatever their birth
contact|contacto|Touching or being near one of the group is said to make somebody one
divine_curse|maldición divina|God is said to have cursed or marked them
reputation|fama|What people say or hold them to be
document|documento|
honour|honra|
capture|captura|Taken in war, at sea or in a raid: "de buena guerra". What makes somebody a slave or a captive for this speaker
sale|compra, venta o herencia|Bought, sold, given or inherited. What makes somebody a slave for this speaker
other|otra cosa|None of these. The note says what"""),
basis_reading=_v("""said|dicho|The words say, carry in the name or let a reader see on what basis. Its rows are in group_bases
silent|callado|The words were read for this, and they use the name without a word of why. It is an answer, not a gap
unclear|dudoso|Something in the words may be a basis, and it cannot be told. The note says what"""),
words_seen=_v("""all_we_hold|todo lo que tenemos|Every word that the database holds of that passage. The document itself may say more
around_the_name|alrededor del nombre|Only the lines around the name. The rest of the passage may say it
whole_document|todo el documento|The whole document was read for this"""),
basis_told=_v("""stated|dicho|The words say that this is what makes them so, or how they are known
in_the_name|en el nombre|The name itself says it: "cristiano nuevo", "de color negro". "Gitano" or "morisco" does not say one
inferred|deducido|A reader sees it in what the words tell. The words do not say it"""),
consequence_stance=_v("""asserted|afirmada|The speaker says that it follows, or orders it because of the name
contested|discutida|The speaker says that it does not follow, or must not
undone|deshecha|A later act takes it back. undoes says which"""),
basis_use=_v("""defines|define|This makes somebody one of the group
sign|señal|By this they are recognised
proof|prueba|Brought to show that somebody is one of them
against|en contra|Brought to show that somebody is NOT one of them: born in these kingdoms, so not a gitano
supposed|solo supuesto|Granted only for the sake of argument: "even if he were one". Never an admission
rejected|rechazado|The speaker says that this does NOT make somebody one of the group"""),
response=_v("""granted|concedida|
denied|denegada|
partial|parcial|
referred|remitida|
no_known_answer|sin respuesta conocida|"""),
revocation=_v("""whole|entera|
part|en parte|
reduced|rebajada|
suspended|suspendida|
pardoned|perdonada|"""),
scope=_v("""person|persona|
family|familia|
locality|localidad|
region|región|
kingdom|reino|
monarchy|monarquía|"""),
correction_cause=_v("""misreading|error de lectura|
wrong_inference|error de inferencia|
omitted_context|contexto omitido|
already_published|ya publicado|
identity|identidad|
catalogue|catálogo|
entry|error al introducir|A slip in entering what the report says
better_code|clase más exacta|The old value was the nearest that the list had. The list has a more exact one now"""),
sex=_v("""male|hombre|
female|mujer|
hermaphrodite|hermafrodita|The word of the source
other_stated|otro, dicho|Anything else a source says; term required
mixed|mixto|Only on collectives
disputed|en disputa|Only in the summary of a person: sources disagree or say that it changed. Read the claims with predicate sex"""),
money_kind=_v("""wage|salario|pay for work, by time or by task
ration|ración|food or upkeep supplied
rent|arriendo|rent of a house, land or right
annuity|pensión o rédito|what a censo, censal, pension or royal grant yields; use per: year
annuity_capital|capital de un censo|the principal of a censo or censal
loan|préstamo o deuda|any other debt or credit
dowry|dote|dowry or arras brought, received or claimed
inheritance|herencia|
alms|limosna|charity, gift or legacy
price|precio|a thing bought (out) or sold (in)
tax|impuesto|quota or levy, paid or assessed
fine|multa|money penalty
costs|costas|of a case or of prison
settlement|indemnización|damages, compensation or support, claimed, agreed or ordered
seizure|confiscación|confiscated or embargoed
trade|comercio|goods imported, bought or sold in bulk, with quantity or value
loss|pérdida|stolen, burnt or destroyed
estate|patrimonio|total worth, as valued or declared
holding|posesión|one thing, house, herd or plot held
expense|gasto|other spending
price_of_person|precio de la persona|price or valuation of an enslaved subject; never their wealth
freedom_price|precio de la libertad|manumission, ransom, or a payment to be released. paid_by says who paid
other|otro|"""),
payer=_v("""self|la propia persona|
kin|parientes|
owner|amo|
crown|Corona|
institution|institución|
other|otro|
not_stated|no consta|"""),
money_direction=_v("""in|recibe|the subject receives, holds or is owed
out|paga|the subject pays, owes or loses"""),
money_system=_v("""CAS|Castilla|Castile, money of account in maravedís
CAS.PLATA|Castilla, plata|Castilian silver
CAS.VELLON|Castilla, vellón|Castilian vellón
MALL|Mallorca|
BCN|Barcelona|
VAL|Valencia|
JAQ|Aragón (jaquesa)|
NAP|Nápoles|
SIC|Sicilia|
SAR|Cerdeña|
NAV|Navarra|
POR|Portugal|
PESO|Indias (pesos)|
TOURNOIS|Francia, tornesa|France, livres tournois: 1 livre = 20 sous = 240 deniers
PARISIS|Francia, parisina|France, livres parisis: 1 livre = 20 sous = 240 deniers
FRANC|Francia, francos|France since 1795: 1 franc = 100 centimes"""),
per=_v("""day|día|
week|semana|
month|mes|
year|año|
life|vida|
unit|unidad|
not_stated|no consta|The words speak of a rate and the report does not say which"""),
payment=_v("""claimed|reclamado|asked for, not agreed or ordered
threatened|con amenaza de|due only if an order is disobeyed
ordered|ordenado|a judge or authority ordered it
promised|prometido|
owed|debido|
part_paid|pagado en parte|
paid|pagado|
forgiven|perdonado|"""),
asset=_v("""annuities|censos|
houses|casas|
land|tierras|
credits|créditos|
goods|mercancías|
cash_jewels|dinero y joyas|
clothing_household|ropa y ajuar|
tools|herramientas|
livestock|ganado|
enslaved_person|persona esclavizada|
other|otros|"""),
aspect=_v("""population|población|how many belong to a group or place at that date. Only on a collective, never on an event
affected|afectados|touched by it, and the speaker does not say how. Use a more exact code when you can
present|presentes|took part, attended, worked or travelled together: crew, band, public
tried|procesados|
convicted|condenados|
sentenced_to_death|condenados a muerte|handed over to be executed, in person or in effigy
executed|ejecutados|killed by sentence
effigy|quemados en estatua|absent or dead when burnt
reconciled|reconciliados|
died|muertos|deaths other than by sentence, or not specified
injured|heridos|
expelled|expulsados|made to leave
imprisoned|presos|
captured|cautivados|
enslaved|esclavizados|
sold|vendidos|
fined|multados|
dispossessed|despojados|lost goods or home
fled|huidos|
evaded|eludieron|the measure should have reached them and did not
returned|volvieron|
exempted|exceptuados|
helped|socorridos|
destroyed|destruido|buildings, goods or places lost
territory|territorio|how many places, or how far
duration|duración|how long
repetition|repetición|how many times it happened, as said by somebody; never our count of records
other|otro|words required"""),
measure_unit=_v("""person|persona|
household|casa o vecino|vecino, fuego, hogar: people under one roof or one tax entry. Never converted to persons
family|familia|as the source says; not the same as a household
house|edificio|a building
case|causa|a file or trial; one person can have several
group|grupo|gang, confraternity, community
place|lugar|town, village, jurisdiction
authority|autoridad|court or official who receives an order
animal|animal|
league|legua|
day|día|
week|semana|
month|mes|
year|año|
occurrence|vez|
thing|cosa|anything else counted; words required"""),
figure_origin=_v("""stated|dicho|the speaker gives the figure, true or not
calculated|calculado|obtained by adding or dividing other figures or a full list; formula required
estimated|estimado|a judgement by a scholar or by us; formula says on what"""),
code=_v("""household.head|cabeza de casa|
household.dependant|dependiente de la casa|for example hija de familia
household.in_masters_house|en casa del amo|
household.alone|vive sola o solo|
household.institution|en una institución|
household.size|tamaño de la casa|with a figure: household.size:4
housing.owned|casa propia|
housing.rented|casa alquilada|
housing.lent|casa cedida|
housing.seized|casa confiscada|
housing.precarious|vivienda precaria|cave, hut, outdoors
housing.none|sin domicilio fijo|
status.taxpayer|contribuyente|
status.exempt|exento|
status.pechero|pechero|
status.vecino|vecino|
status.not_vecino|sin vecindad|
status.declared_poor|declarado pobre|
literacy.reads|lee|
literacy.cannot_read|no sabe leer|
literacy.writes|escribe|
literacy.cannot_write|no sabe escribir|also when the document says "no firma por no saber"
literacy.signs|firma|
literacy.does_not_sign|no firma|does not mean cannot write
living.hunger|pasa hambre|said to go hungry
consent.against_will|contra su voluntad|a speaker says so
consent.deceived|con engaño|promise or deceit
consent.consents|consiente|a speaker says so
consent.withdraws|retira su consentimiento|
consent.not_heard|no fue oída|asked for, or absent, in the file
proof.witnesses|testigos|
proof.paper|papel o título|
proof.parish_entry|partida parroquial|
proof.questioning|interrogatorio|how the person answered
proof.confession|confesión|
proof.torture|tormento|
proof.physician|médico|
proof.body|examen del cuerpo|
proof.reputation|fama pública|
proof.objects|objetos|
proof.none|sin prueba|the document says that none was brought
proof_result.accepted|prueba admitida|
proof_result.rejected|prueba rechazada|
proof_result.divided|prueba dividida|
proof_result.not_known|resultado sin saber|"""),
offence=_v("""theft|hurto|taking goods
robbery|robo|the source says robo, or describes force or threat; keep its word in words
highway_robbery|salteamiento|on the road or in open country
smuggling|contrabando|
fraud_forgery|estafa o falsedad|coin, papers, identity, deceit over goods
unlicensed_practice|ejercicio sin licencia|trade, healing or begging without licence
vagrancy|vagancia|as an offence
escape|fuga|escape, or broken banishment
harbouring|encubrimiento|hiding people or goods
disobedience|desacato|resisting authority
rebellion|rebelión|
desertion|deserción|includes evading the levy
abuse_of_office|abuso de autoridad|by a judge, constable, official or priest
negligent_custody|negligencia en la custodia|a gaoler or guard who lets somebody go
weapons_gambling|armas o juego|
homicide|homicidio|
wounding|heridas|
insult_threat|injuria o amenaza|
ill_treatment|malos tratos|of spouse, child, servant or enslaved person
abduction|rapto|
sexual_force|fuerza sexual|sexual act or attempt said to be by force
sexual_touching|tocamientos|touching short of a sexual act; whether it was wanted is in consent codes
estupro|estupro|the word of the source; it did not always mean force
abortion|aborto|
infanticide|infanticidio|
sodomy|pecado nefando|the word covered several acts
bigamy|bigamia|
concubinage|amancebamiento|
adultery|adulterio|
procuring|alcahuetería|
prostitution|prostitución|only when itself prosecuted
cross_dressing|traje del otro sexo|only when itself prosecuted
solicitation|solicitación|by a confessor
sorcery|hechicería|doing something by magic; includes superstitious cures
witchcraft|brujería|the source says bruja or brujería, or describes gatherings of witches. A pact alone is sorcery
false_sanctity|santidad puesta en duda|visions or holiness that the court calls feigned or deluded: ilusas, alumbrados
judaizing|judaizar|
secret_islam|islam oculto|
protestantism|protestantismo|
propositions|proposiciones|
blasphemy|blasfemia|
heresy_other|otra herejía|
other|otro|words required
not_stated|no dicho|the document gives none"""),
degree=_v("""author|autor|
accomplice|cómplice|
harbourer|encubridor|
attempt|tentativa|"""),
outcome=_v("""convicted|condenado|
acquitted|absuelto|Fully: absuelto y dado por libre
acquitted_of_instance|absuelto de la instancia|Released for now for lack of proof: the case can be opened again. It is not a full acquittal
dismissed|sobreseído|the case is dropped or closed without judgement
suspended|suspendido|
warned|apercibido|
reconciled|reconciliado|
not_final|no firme|awaits confirmation, consultation or appeal
pardoned|perdonado|
commuted|conmutado|
revoked|revocado|
judged_absent|en rebeldía|judged or sought while absent
escaped|fugado|
died_during_case|muere durante la causa|
bailed|en libertad con fianza|
pardon_offered|perdón ofrecido|offered, not known to be granted
sentence_not_seen|sentencia no vista|a sentence is mentioned but we have not read it
claim_won|gana la reclamación|for the party who sued or asked
claim_lost|pierde la reclamación|for the party who sued or asked
won_as_defendant|gana como demandado|
lost_as_defendant|pierde como demandado|a civil suit; it is not a conviction
settled|concierto|settlement or bond between the parties
complaint_withdrawn|apartamiento de la querella|does not prove consent, nor that nothing happened
no_known_end|sin final conocido|the reader reached the end of the file and found none"""),
penalty=_v("""death|muerte|in person
effigy|estatua o huesos|burnt or handed over in effigy, or the bones: the person was absent or already dead
flogging|azotes|amount: 200 lash
galleys|galeras|
forced_labour|presidio, minas u obras|
military_service|servicio de armas|
banishment|destierro|amount: 4 year; words say from where
expulsion|expulsión del reino|
prison|cárcel|
reclusion|reclusión en convento, hospital o casa|
house_arrest|la casa o el lugar por cárcel|
irons|grillos o cadenas|
public_shame|vergüenza pública|gag, stocks, parade
sambenito|sambenito o hábito|
abjuration|abjuración|
spiritual_penance|penitencia espiritual|prayers, fasts, instruction
fine|multa|amount in money: 2000 maravedi
costs|costas|
confiscation|confiscación de bienes|
loss_of_office|pérdida de oficio|office, trade or licence
sale_as_slave|venta como esclavo|
separation|separación de la pareja|
reprimand|reprensión|
other|otra|words required
not_stated|no dicha|the document mentions a punishment without saying which"""),
penalty_unit=_v("""lash|azote|
day|día|
month|mes|
year|año|
life|de por vida|
league|legua|
maravedi|maravedí|
ducado|ducado|
real|real|
libra|libra|
sueldo|sueldo|
escudo|escudo|
peso|peso|
peseta|peseta|"""),
penalty_state=_v("""ordered|dictada|the sentence says so; nothing more is known
conditional|condicional|ordered only if something is so, or happens: the condition goes in "condition"
threatened|amenazada|what a law, an order or an edict announces for whoever breaks it. Nobody has been punished
confirmed|confirmada|
changed|cambiada|raised, lowered or replaced later: the later one is another claim
carried_out|ejecutada|
not_carried_out|no ejecutada|
unknown|sin saber|"""),
harm=_v("""sexual_force|fuerza sexual|
sexual_attempt|intento de fuerza|
sexual_deceit|engaño o promesa|
forced_prostitution|prostitución forzada|only when a speaker says that somebody was made to sell sex
sexual_other|otro daño sexual|touching, inspection
ill_treatment|malos tratos|by spouse, kin or master
blows|golpes o heridas|
killing|muerte|
confinement|encierro|
abduction|rapto|
insult|injuria|insult or dishonour
threat|amenaza|
dispossession|despojo|
family_separation|separación de la familia|
exclusion|exclusión|refused entry, burial, office or company
enslavement|esclavización|captured, sold, given or kept as a slave
forced_labour|trabajo forzado|made to work without a free contract: galleys, mines, a levy
expulsion|expulsión|made to leave a house, a town or a land
torture|tormento|by a court or by anyone, to make somebody speak
poisoning|envenenamiento|
failed_cure|mala cura|death or injury that a speaker blames on a cure
calamity|calamidad|death or loss that nobody decided: plague, hunger, illness, flood, earthquake, shipwreck
harm_not_stated|daño no dicho|the document calls the person a victim without saying of what
harm_not_coded|daño sin codificar|OUR gap: the document says what the harm was, or may say it, and nobody has coded it yet"""),
tie_kind=_v("""friendship|amistad|
kin|parentesco|only between a person and a group of relatives who are not entered one by one: "their seven children"
love|amor|affection or sex outside partner_of
complicity|complicidad|acting together, as alleged
enmity|enemistad|
credit|crédito|
defence|defensa|lawyer, surety, protector
confinement|encierro|only if the source describes dealings between the two
work|trabajo|
care|cuidado|
neighbourhood|vecindad|
other|otro|
birth|por nacimiento|father_of, mother_of: only when the source leaves no doubt
adoptive|adoptivo|father_of, mother_of
foster|de crianza|father_of, mother_of
step|padrastro o madrastra|father_of, mother_of"""),
stay=_v("""professed|profesa|
vowed|con voto|beata, emparedada
sheltered|recogido|
sent_there|enviado por otro|confined there by someone else
deposited|en depósito|placed by a judge in a house while a matter is settled
prisoner|preso|
patient|enfermo|
forced|forzado|galley or forced labour
works_there|trabaja allí|
lives_there|vive allí|"""),
actor_kind=_v('''person|persona|One human being
collective|colectivo|More than one, or a body: form says which'''),
actor_form=_v('''person|persona|One human being
people_together|personas nombradas juntas|People whom a document names, counts or only mentions together, with their names or without them. No body, and no name of its own
lasting_group|grupo que dura|People with something in common that lasts: a community, a family, a household with its servants, slaves and lodgers, a trade, a crew, a gang. It has nothing to do with the names in groups
site|sitio con su gente|A place, with whoever was kept, lived or worked there: a galley, a brothel, an enclosure, a private house. Without officers of its own: with them it is an institution. When only the building is meant, it is a place and no collective
institution|institución|A body with offices or rules that outlives its members: a court, a council, a convent, a hospital, a prison, a confraternity
not_sorted|sin clasificar|A collective whose type is "other", or not said'''),
collective_type=_v("""confraternity|cofradía|
town_council|concejo|
trade|oficio|
institution|institución|
office|autoridad u oficina|a tribunal, court, council or magistrate's office that decides
leper_house|leprosería|
religious_order|orden religiosa|
board|junta|
brotherhood|hermandad|
family|familia|
convent|convento|
aljama|aljama|
brothel|mancebía|
enclosure|emparedamiento|
refuge|recogimiento|house for women sheltered or confined
hospital|hospital|
prison|cárcel|
galley|galera|a ship; the women's prison called Galera is a prison
private_place|casa o posada como encierro|an inn, a house, a locked room
gang|cuadrilla|only if the source says cuadrilla, gavilla or banda
work_crew|cuadrilla de trabajo|
household|casa|
community|comunidad|people of one place or name, as the source groups them
people_named_together|personas contadas o nombradas juntas|several people whom the document counts or names together, and whom nothing more joins
other|otro|"""),
evidence=_v("""transcribed|transcrito|Words of the document are in passages, and they say this
described|descrito por otros|Rests on words of a cataloguer or scholar, not of the document itself
passage_not_judged|hay texto, sin comprobar|Words of the document stand beside the claim, but nobody has checked that they say it
quote_unverified|cita sin confirmar|A quotation was offered but could not be confirmed
no_transcription_yet|sin transcripción aún|Read, but the report only paraphrases it
inferred|inferido|No document says it: we deduce it"""),
sample_how=_v("""drawn|la sacó el sorteo|The file that the lot took is the one that is read
stand_in|la sustituye otro igual|The file drawn cannot be read. The next one of the same classes that can stands in for it
stand_in_near|la sustituye otro parecido|There was none of the same classes, so the nearest was taken, by the rule of the sample
empty|sin leer|Nothing can stand in for it. The place is counted all the same, and what it holds is not known"""),
chosen_by=_v("""word|por palabras|What the searched words brought up. It finds only what we name
sequence|por orden|One after another, whatever they hold: the images of a box, the issues of a year
random|al azar|Drawn by lot. The only kind that can say how common something was
reference|por una cita|Because another document, a study or a catalogue pointed there
not_known|no se sabe|Nobody noted how they were chosen"""),
extent_copied=_v("""whole|entero|The whole document was copied
extract|extracto|Some passages were copied, word for word. not_copied says what is missing
summary|resumen|Nothing was copied word for word: what we keep is in our own words. not_copied says what was left out
nothing|nada|It was read, and nothing of it was kept"""),
rule_given=_v("""copied|copiada|The document that invokes it copies it, whole or in part
summarised|resumida|It says in its own words what the rule orders
named_only|solo nombrada|It names the rule and does not say what it orders"""),
rule_read=_v("""read|leída|We have read the rule itself, in another document or in an edition
not_read|no leída|We know it only through whoever invokes it
not_found|buscada y no hallada|We looked for the rule itself and did not find it"""),
search_status=_v("""searched_found|buscado y hallado|
searched_not_found|buscado y no hallado|
partial|parcial|Only part of what exists was searched
not_searched|sin buscar|
inaccessible|inaccesible|
lost|perdido|The documents no longer exist
not_recordable|no registrable|Sources of this kind could not have recorded it"""),
access=_v("""image|imagen|We read the image of at least part of it
text|texto|We read an automatic transcription or OCR
through_study|a través de un estudio|We know it from an edition or study
catalogue_only|solo por catálogo|We know only its entry in a catalogue or index"""),
reuse=_v("""free|libre|
with_credit|con mención|the credit line goes with it
link_only|solo enlace|cite and link, do not copy the words
unknown|sin saber|nobody has checked. The public copy keeps the words we read ourselves in the old document and leaves out those taken from an edition or a study"""),
words_by=_v("""document|documento|
archive_staff|personal del archivo|The entry of the catalogue or index, not the document
scholar|estudioso|
unclear|sin aclarar|Read in a study that may be quoting a document or speaking for itself"""),
decided_how=_v("""rule|regla|A program worked it out from the way of reading and the kind of source
reader|lector|A reader looked and decided"""),
read_from=_v("""image|imagen|
ocr|OCR|Automatic reading of print
htr|HTR|Automatic reading of handwriting
edition_or_study|edición o estudio|
catalogue|catálogo|
index|índice|
search_result|resultado de búsqueda|"""),
reader=_v("""ai_model|modelo de IA|A Claude model looking at the image
person|persona|
ocr_software|programa de OCR|
archive_software|programa del archivo|
archive_staff|personal del archivo|"""),
transcription_rule=_v("""as_written|tal como está escrito|
normalised|normalizado|accents, punctuation or abbreviations changed without a mark; if marked, it is as_written
ocr_raw|OCR sin corregir|
ocr_corrected|OCR corregido|
gap_unread|hueco sin leer|[...] stands for words we could not read
gap_damaged|hueco por daño|[...] stands for a hole or a stain
gap_skipped|hueco omitido|[...] stands for legible words left out
gap_not_explained|hueco sin explicar|[...] is there and the reader did not say why
not_stated|no consta|The reader did not say how the words were copied"""),
position=_v("""body|cuerpo|
margin|margen|
between_lines|entre líneas|
crossed_out|tachado|
heading|encabezamiento|
cover|cubierta|
table_row|fila de tabla|"""),
check_result=_v("""agrees|coincide|
differs|difiere|differing_words required"""),
relation=_v("""supports|apoya|The words say what the claim says: a reader judged it, or the words of the claim stand in them
not_judged|sin comprobar|The words come from the same place in the document. Nobody has checked that they say what the claim says
contradicts|contradice|"""),
support_gap=_v("""own_deduction|deducción nuestra|No document says it. We deduce it: it is our reasoning
no_copy|sin copia a mano|We have no link to a copy, or the site does not let our programs open it. Nobody could check it here
words_fall_short|las palabras no bastan|We hold words of the source, and they do not say it, or not all of it. The rest of the document may say it
page_says_otherwise|la página dice otra cosa|The page says something else. The statement may be wrong
not_checked|sin comprobar|A copy or some words can be reached, and nobody has compared the statement with them again. It is still to be checked: it is not a failed search"""),
names_person=_v("""in_words|en las palabras|The quoted words name the person
in_passage|en el pasaje|The quoted words do not name the person, but the rest of the copied passage does
not_named|sin nombrar|Neither the words nor the passage name the person. Who it is comes from elsewhere in the document, or only from our report"""),
claim_relation=_v("""superseded_by|sustituido por|the first was so until the second took its place
rests_on|se apoya en|the first is deduced from the second
rival_of|rival de|two versions of the same thing
same_statement|misma declaración|one statement written down twice, by two clerks or in two copies
answers|responde a|the first is what somebody answers to the second: a question, a charge or an order"""),
unverified=_v("""not_shown_as_quotation|no aparece como cita|The words are in the report, but not marked as somebody else's
in_the_row_of_another_source|en la fila de otra fuente|The words are quoted in the report, but under the reference of another document
not_literal|no es literal|The report does not have these exact words
block_not_declared|bloque sin declarar|They stand in an indented block without quotation marks, and no reader has said that the whole block is the document
has_our_words|lleva palabras nuestras|The marked stretch holds a note, a reference or a label of ours"""),
withdrawal=_v("""our_words|palabras nuestras|Holds words that are not in the document
several_documents|varios documentos|Joined words of more than one document
several_quotations|varias citas unidas|Joined separate quotations with nothing to show it
wrong_document|otro documento|The words are in another document
not_in_quotation_marks|sin comillas|Whole block taken without a reader saying that all of it is the document
misread|mal leído|A second look at the document reads other words, and the first reading changed the meaning. The new reading is another passage"""),
remark=_v("""forged|falsificado|
altered|alterado|
misdated|mal fechado|
authorship|autoría|
copy|copia|other_source_id says of what
note|nota|
other|otro|"""),
objection=_v("""wrong|es erróneo|
harmful|causa daño|
wording|la forma de decirlo|
remove|pide retirarlo|"""),
objection_state=_v("""open|abierta|nobody has answered it yet
accepted|aceptada|
partly_accepted|aceptada en parte|
declined|no aceptada|the answer says why"""),
law_use=_v("""applied|aplicada|
set_aside|apartada|The usual procedure or right was not followed for them
dispensed|dispensada|Somebody with authority made an exception in their favour
disputed|discutida|The parties argue about which law applies"""),
trade=_v("""hardware_seller|vendedor de quincalla|seller of small hardware, needles, ribbons
street_seller|vendedor ambulante|sells from place to place
shopkeeper|tendero|
merchant|mercader|
livestock_dealer|tratante de ganado|
metal_worker|oficio del metal|tinker, tinsmith, coppersmith, blacksmith, locksmith
goldsmith|platero|
basket_and_sieve_maker|cestero, cedacero y afines|baskets, sieves, umbrellas, rope sandals, hats, saddles
textile_worker|oficio del textil|
leather_worker|oficio del cuero|
wood_and_building|madera y construcción|
food_trade|alimentación y hospedaje|
soap_wax_and_other_goods|jabón, cera, libros y otros géneros|
farmer|labrador|
herder|pastor o vaquero|
labourer|jornalero|
servant|criado|
wet_nurse|ama de cría|
midwife|partera|
healer_without_licence|curandero o saludador|heals with no title that we know of
physician_or_surgeon|médico, cirujano o boticario|
sailor|gente de mar|
soldier|soldado|
galley_rower|remero|
carrier|arriero|
clergy|clero secular|
religious|fraile, monja, beata o ermitaño|
rabbi_or_alfaqui|rabino o alfaquí|
inquisition_office|oficio de la Inquisición|
judge_or_official|juez u oficio público|
lawyer_or_notary|abogado, escribano o procurador|
teacher_or_scholar|maestro, estudiante o intérprete|
player_or_musician|comediante o músico|
executioner_or_crier|verdugo o pregonero|
beggar|mendigo|entered as a trade
sex_seller|mujer que vende sexo|entered as a trade by whoever writes
hunter|cazador|
no_trade|sin oficio|the source says so"""),
trade_basis=_v("""rule|regla|by the rules of tools/trades.py, from the wording entered
reader|lector|a reader decided it"""),
translation_kind=_v("""ours|nuestro|A text that we wrote, in Spanish
quotation|cita|Words of a document or of a work, in the language in which they stand there"""),
text_status=_v("""machine|máquina|translated by an AI model and not reviewed
reviewed|revisada|a person has read it beside the original"""),
stop_meaning=_v("""origin|de donde se dice que es|
born|nació|
baptised|bautizado|
married|se casó|
died|murió|
buried|enterrado|
legal_residence|vecino legal de|A domicile in law, not a presence
lived|vivió|
present|estuvo|
arrived|llegó|
left|salió|
passed_through|pasó por|
bound_for|iba hacia|Nobody says they got there
sent_to|enviado a|An order
sought_in|buscado en|
barred_from|desterrado de|
not_there|no estaba|
stayed_in_institution|estancia en una institución|
took_part_in_event|participó en un hecho ocurrido allí|
happened|ocurrió|
event_alleged|hecho alegado|
event_disputed|hecho discutido|
event_ordered|hecho ordenado|
event_absence|ausencia dicha|
event_versions_differ|las versiones difieren|
wanted_by_the_court_seated_there|buscado por el tribunal de allí|
named_in_a_notice_of_the_court_seated_there|nombrado en un aviso del tribunal de allí|Victim, witness or somebody only mentioned: not wanted
tried_by_an_authority_seated_there|juzgado por una autoridad con sede allí|
decided_there|se decidió allí|
decided|sede de quien decide|
published|publicado|
news_printed_there|noticia impresa allí|
order_applied_there|la orden se aplicó allí|
took_effect|tuvo efecto|
home_of_the_person_concerned|casa de la persona afectada|
lived_there|vivían allí|
event_place_unexplained|no se sabe qué es el lugar|
unknown|sin saber|"""),
stop_presence=_v("""stated|dicho por la fuente|
implied|se deduce de participar|
origin|origen|
legal|domicilio legal|
after_death|después de morir|
unknown|no se sabe si estuvo|
no|no estuvo por esto|"""),
step_how=_v("""recorded_journey|viaje contado por la fuente|
told_order|orden contado|
from_origin|desde el origen|
date_order|unido por nosotros según las fechas|
maybe_not_first|quizá no fue la primera parada|From the birthplace to a stop that may not be the first: no line is drawn
order_unknown|orden desconocido|"""),
stop_order=_v("""start_of_life|principio de la vida|
date|por la fecha|
told_order|orden contado|
unknown|sin orden|"""),
name_basis=_v("""stated|lo dice la lectura|
found_in_passage|la forma está en un texto copiado de ese documento|
only_source|único documento de esa ficha|
not_recorded|no consta|Nobody noted which document writes it so"""),
concerns=_v("""marginalisation|marginación|A group name, a measure against a group, or a charge for what people believed, were or how they lived (17 codes) stands behind the event. Worked out by the program, never entered
life|vida|None of those is recorded. There may be another charge, such as theft or killing"""),
concerns_because=_v("""charge|un cargo|One of the 17 charges for what people believed, were or how they lived
measure|una medida|An effect aimed at a group
name_in_source|un nombre que da una fuente|A document, a scholar or a catalogue gives a group name to somebody the event is about, or the words copied from its document have it
name_our_reading|un nombre que ponemos nosotros|The group name is there only by our own reading"""),
institution_kind=_v("""inquisition_council|Consejo de la Inquisición|The Suprema, above the tribunals
inquisition_tribunal|tribunal de la Inquisición|One of its district courts
royal_council|consejo real|A council that advised, judged or governed for the king: of Castile, of Aragon, of the Indies, of War
high_court|chancillería o audiencia|A court of appeal
trial_court|juzgado|The court of a town or district that tried a case first
local_justice|justicia local|A corregidor, alcalde, veguer, baile or other officer who judged in a town
military_court|tribunal militar|
church_court|tribunal eclesiástico|The court of a bishop or his vicar
bishopric|obispado|The bishop, his chapter and his offices, when not judging
parish|parroquia|
religious_house|convento u orden|
town_council|concejo o ayuntamiento|
provincial_body|autoridad provincial|
estates|Cortes o juntas|An assembly of estates, valleys or provinces, and its standing committee
chancery|cancillería o registro|The office that wrote, sealed or registered the king's letters
treasury|hacienda|Whoever counted or collected for the crown, a town or a tribunal
house_of_trade|casa de contratación|
government|Gobierno|
police|policía o Guardia Civil|
prison|cárcel|
hospital|hospital|
school|colegio o seminario|
guild|gremio|
confraternity|cofradía|
notary|escribano o notario|
lordship|señorío|A lord and his officers
press|prensa|
company|empresa|An employer, a mine, a theatre
association|asociación|
other|otra|"""),
institution_unit=_v("""one_body|una sola|One body that can be pointed to: the tribunal of Toledo, the council of Rentería
system|un conjunto|Several bodies that acted as one, when the document does not say which: the Inquisition as a whole
unsure|sin saber|"""),
institution_relation=_v("""answers_to|responde ante|The body above it, which could order it or ask it for accounts
appeals_go_to|se apela ante|Whoever hears the appeals against it
section_of|es parte de|A chamber, office or prison of a larger body
seat_at|tiene su sede en|The town where it sat. A relation, because a court moves, and because its own documents often do not say where it sits
jurisdiction_over|tiene jurisdicción sobre|The territory it could act in
jurisdiction_in|entiende de|The matters or persons it could act on: matters of faith, thefts, the clergy
continues|continúa a|The same office under another name or after a reform
split_from|se separó de|
works_with|actúa con|Two bodies that do a thing together, neither above the other"""),
power=_v("""summon|citar|
search_and_arrest|buscar y prender|
hold_in_prison|tener preso|
question|interrogar|
torture|dar tormento|
judge|juzgar|
hear_appeals|ver apelaciones|
sentence_to_death|condenar a muerte|
sentence_to_galleys_or_labour|condenar a galeras o trabajos|
flog_or_shame|azotar o avergonzar en público|
banish|desterrar|
fine|multar|
confiscate|confiscar bienes|
tax|cobrar impuestos|
register_people|hacer listas de personas|
inspect|visitar e inspeccionar|
make_rules|dictar normas|
forbid_a_way_of_life|prohibir un modo de vida|Dress, language, trade, roaming, living together
admit_or_exclude|admitir o excluir|From a town, office, trade, church or brotherhood
license|dar licencia|
declare_who_somebody_is|declarar qué es alguien|Its word made somebody an Old Christian, a neighbour, a gitano or a slave before the law
free|dejar libre|From prison or slavery
pardon|perdonar|
absolve|absolver|Of a charge, or of a sin
relieve|socorrer|
take_children|quitar los hijos|
other|otro|"""),
power_stance=_v("""has|lo tiene|The source gives it this power, or shows it being used without dispute
claims|lo pretende|The body says that it may, and nobody else says so here
denied|se lo niegan|A party, a rule or a higher body says that it may not
taken_away|se lo quitan|It had it until then"""),
institution_role=_v("""summoned|citó|Called or looked for somebody
charged|acusó|
investigated|investigó|
judged|juzgó|Tried the case. It says nothing of the end
decided|decidió|Gave the sentence, order or ruling
confirmed|confirmó|A higher body that upheld it
overturned|revocó|
ordered|ordenó|
carried_out|ejecutó|
granted|concedió|
refused|denegó|
asked|pidió|The body is the one that asks, complains or goes to law
was_asked|recibió la petición|
protected|protegió|
spoke|habló|The words of the claim are its own
wrote_down|lo puso por escrito|
other|otro|"""),
act_basis=_v("""in_the_words|está en las palabras|The words of the source name the body or its officer
from_the_case|por la causa|The source does not say it there: it is the body that was dealing with the case
from_the_seat|por la sede|We know only the town where it was decided
from_the_shelfmark|por la signatura|A guess from the series that keeps the document, without the document saying so"""),
maker_role=_v("""made|hizo el documento|The body whose office wrote it
made_for|se hizo para|The body that asked for it or received it
published|lo publicó|
keeps|lo guarda|The archive that has it today"""),
mention_field=_v("""speaker|quien habla|
decided_by|quien decide|
effect_agent|quien causa el efecto|"""),
agent_kind=_v("""crown|corona|
court|tribunal|
inquisition|Inquisición|
church|Iglesia|
town_council|concejo o ayuntamiento|
army_or_police|ejército o policía|
guild_or_confraternity|gremio o cofradía|
neighbours|vecinos|
kin|parientes|
owner_or_employer|dueño o patrón|
other|otro|
not_stated|la fuente no lo dice|The reader looked and the source does not say. Empty means that nobody has entered it"""),
study=_v("""agotes|agotes|
xuetas|chuetas|
conversos_lepers|conversos, cofradías y leproserías|
moriscos|moriscos|
enslaved|esclavitud|
gitanos_quincalleros|gitanos y quincalleros|
quinquis|quinquis y mercheros|
vaqueiros|vaqueiros de alzada|
itinerants|oficios itinerantes|
work_and_lawsuits|trabajo, conventos y pleitos|What was being read: documents of courts, convents and employers. It never says what a person was
inquisition|Inquisición|
medicine|medicina y hospitales|
wars|guerras y bandolerismo|
local_economy|economía local|
climate|clima y desastres|
indies|Indias|
outside_lineage|marginalidades fuera del linaje|
offices|autoridades|
several|varios|"""),
name_type=_v("""main|principal|
in_our_records|en nuestras fichas|How our records write the name of an institution. Not the spelling of a document
spelling|grafía|
alias|alias|
before_baptism|antes del bautismo|
nickname|apodo|
false_name|nombre falso|
married_name|nombre de casada|"""),
life_clash=_v("""place|lugar|Two places on one day
age|edad|Ages or dates of birth that cannot both hold
sex|sexo|The documents class them differently
date|fecha|One is dead or not yet born when the other acts
other|otro|"""),
hypothesis_side=_v("""for|a favor|
against|en contra|"""),
decision_type=_v("""same_person|misma persona|ids, probability 95 or more
not_same|no es la misma|ids
same_life|vida unida|main, members, probability from 80 to 94 that all are one person. They stay apart as persons
same_event|mismo evento|ids, probability 95 or more
not_same_event|no es el mismo evento|ids
same_collective|mismo colectivo|ids, probability 95 or more
not_same_collective|no es el mismo colectivo|ids
refute|refuta|targets: claims, events or collectives that were our error. Not for what somebody said and later denied: that is change_status, overruled
change_status|cambia el estado|targets and status; by if something took its place
tie|vínculo|subject, predicate, object, probability, arguments
text|texto|person and the new text
reassign|reasigna|targets (claims), from and to: moves claims after a joining is undone
withdraw|retira|batch or targets: takes out something entered by mistake. The file stays
cancel|anula|cancels: the decision that no longer holds"""),
group_axis=_v("""COM|Comunidad o linaje señalado|Community or lineage marked out
REL|Religión u origen religioso|Religion or religious origin
LEG|Estatuto jurídico|Legal status
ORI|Origen o color dicho|Origin or colour as stated
OCC|Oficio|Occupation
MOV|Movilidad|Mobility
HEA|Enfermedad y cuerpo|Illness and body
GEN|Sexualidad, matrimonio y nacimiento|Sexuality, marriage and birth
DIS|Disidencia perseguida|Persecuted dissent
POV|Pobreza|Poverty"""),
place_type=_v("""village|pueblo|
town|villa|
city|ciudad|
hamlet|aldea|
region|región|
district|comarca|
island|isla|
country|país|
neighbourhood|barrio|
other|otro|
port|puerto|
kingdom|reino|
province|provincia|
sea|mar|
building|edificio|
mountain|monte|
river|río|
county|condado|
duchy|ducado|
lordship|señorío|
parish|parroquia|
department|departamento|
diocese|diócesis|
empire|imperio|
colony|colonia|"""))
MONEY_OUT={'tax','fine','seizure','loss','expense','costs'}; MONEY_NEEDS_DIRECTION={'rent','annuity','annuity_capital','loan','price','settlement'}; MONEY_NO_DIRECTION={'other','trade','price_of_person','freedom_price'}
WAY_OF_LIFE={'vagrancy','sodomy','bigamy','concubinage','adultery','procuring','prostitution','cross_dressing','sorcery','witchcraft','false_sanctity','judaizing','secret_islam','protestantism','propositions','blasphemy','heresy_other'}   # charges for what people believed, were or how they lived, not for harm to somebody
SEXUAL={'sexual_force','sexual_attempt','sexual_deceit','sexual_other','forced_prostitution'}
OUR_ERROR={'refuted','corrected'}; NOT_STANDING=OUR_ERROR|{'superseded','overruled'}
ACT_NAMES={'REL.JUDAIZER','REL.SECRET_MUSLIM','REL.PROTESTANT','DIS.SORCERY','DIS.PROPOSITIONS','DIS.BLASPHEMY','GEN.SODOMY','GEN.BIGAMY','GEN.CONCUBINAGE','GEN.PROCURESS','DIS.BANDIT','DIS.REBEL','MOV.VAGRANT','DIS.ALUMBRADO','REL.HERETIC'}&set(GROUPS)|{x for x in GROUPS if x.split('.')[0]=='DIS'}-{'DIS.AGERMANADO','DIS.COMUNERO'}   # names that are also charges: only in a claim, with its speaker
ACT_TOO={'OCC.SEX_SELLER':{'prostitution'},'REL.RENEGADE':{'secret_islam','heresy_other','other','not_stated'}}   # a trade or a condition, and also a charge: on a prosecution for exactly that, the charge is enough
NAMED_BY_RULES={'MOV.VAGRANT','DIS.BANDIT','DIS.REBEL'}   # rules are written against people so named
RULED_NAMES={'LEG.ENSLAVED','LEG.FREED','REL.PENANCED','REL.DESCENDANT_OF_PENANCED','COM.AGOTE'}   # a condition that a ruling itself makes or declares
CHARGE_LABEL=r'\b(?:ladr[oó]n(?:es|a|as)?|salteador(?:es|a|as)?|vagabund[oa]s?|vag[oa]s?|bandoler[oa]s?|bandidos?|prostitutas?|rameras?|alcahuet[ea]s?|hechicer[oa]s?|bruj[oa]s?|judaizantes?|herej[e]s?|sodomitas?|b[ií]gam[oa]s?|delincuentes?|criminal(?:es)?|asesin[oa]s?)\b'
GROUP_WORDS={'COM.GITANO':r'\b(?:[gjx]itan[oa]s?|[gx]itanes|egip(?:t|c)i?an[oa]s?|egipçian[oa]s?|egician[oa]s?|cingar[oa]s?)\b','COM.XUETA':r'\b(?:ch|x)uet[ae]s?\b','COM.AGOTE':r'\bagot[ea]s?\b','COM.VAQUEIRO':r'\bvaqu?ei?r[oa]s? de al[cz]ada\b','OCC.QUINCALLERO':r'\bquinqu?[ia]ll?er[oa]s?\b|\bquinquill?er[oa]s?\b|\bquincall?er[oa]s?\b','OCC.PEDLAR':r'\bbuh?oner[oa]s?\b|\bbohoner[oa]s?\b','LEG.ENSLAVED':r'\besclau?v?[oa]s?\b|\besclaus?\b|\bcaptius?\b','REL.MORISCO':r'\bmorisc[oa]s?\b','REL.CONVERSO':r'\bconvers[oa]s?\b|\bcristian[oa]s? nuev[oa]s?\b|\bconfess[oa]s?\b','REL.JEW':r'\bjudi[oa]s?\b|\bjueus?\b|\bjuheus?\b','MOV.VAGRANT':r'\bvagabund[oa]s?\b|\bvagamund[oa]s?\b|\bbagamund[oa]s?\b'}   # tested on norm()
WOMEN_ANY=r'\b(?:m[uo][gjx]?[eg]?er(?:es)?|mugeres|muger|mujeres|mujer|hembras?|fembras?|femenino|femenina|femenil|mugeril|mujeril|mulleres?|muller|dones|donas|dueñas|duenas|women|woman|female|sexo (?:flaco|debil|fragil|bello|devoto))\b'   # words for women in general, tested on norm()
FOR_BEING_A_WOMAN=r'(?i)\b(?:por (?:el hecho de )?ser (?:una? )?(?:mujer|mujeres|hembra|hembras)|por (?:su|la) condici[oó]n (?:de mujer|femenina)|por su sexo|por raz[oó]n de(?:l)? sexo|(?:for|because of) being (?:a )?wom[ae]n|because (?:she|they) (?:was|were) (?:a )?wom[ae]n)\b'
WOMEN_WORD=r'(?:las )?(?:mujeres|mugeres|mujer|muger|hembras?|women|woman)$'
CHARGE_LABEL_PLUS=CHARGE_LABEL[:-3]+r'|contrabandistas?|renegad[oa]s?)\b'
ACT_WORDS=r'(?:hechiceria|brujeria|curaciones?|amancebamiento|bigamia|sodomia|judaismo|mahometismo|herejia|blasfemia|proposiciones|vagancia|rebelion|bandolerismo|condenad|procesad|penitenciad)'
MODERN={'cataloguer','scholar','researcher'}   # not voices of the period
FORM_OF={**dict.fromkeys('family household community trade work_crew gang'.split(),'lasting_group'),**dict.fromkeys('galley brothel enclosure private_place'.split(),'site'),**dict.fromkeys('confraternity town_council institution office leper_house religious_order board brotherhood convent aljama refuge hospital prison'.split(),'institution'),'people_named_together':'people_together'}   # from the type of a collective to its form; the rest are not_sorted
def form(kind,type_=None,institution=None): return 'person' if kind=='person' else 'institution' if institution else FORM_OF.get(type_,'not_sorted')
TIME_UNITS={'day','week','month','year'}; ASPECT_UNITS={'duration':TIME_UNITS,'repetition':{'occurrence'},'territory':{'place','league','authority'}}
PARENT_KINDS={'birth','adoptive','foster','step'}
VOCAB.update(MORE_VOCAB)
VOCAB.update(   # sayings, statements and stances: docs/SAYINGS.md
saying_force=_v("""tells|cuenta|Says how things are, were or will be. Answers and accusations too
asks|pregunta|Wants to know
orders|ordena|Has or claims the power to be obeyed
requests|pide|Asks for something without that power
promises|promete|Binds itself to something
threatens|amenaza|Announces a harm if something is done or not done
exclaims|exclama|A cry, a curse, an insult"""),
saying_role=_v("""speaker|quien habla|Whose voice it is
composer|quien compone|Made the words, for a voice that may be another's
writer|quien escribe|Wrote them down
for_whom|en nombre de quién|On whose behalf or in whose favour they are said
addressee|a quién se dirige|To whom they are said"""),
obtained=_v("""inquiry|averiguación|Witnesses, informers, visits
examination|examen|Conduct measured against a norm
confession|confesión|The person is made to speak of themself
unasked|por iniciativa propia|A petition, plea or letter of their own
not_stated|no consta|The words do not show it"""),
grammatical_voice=_v("""yo|yo|First person singular
we_group|nosotros, un grupo|The we of a group of people
we_office|nosotros, un cargo|The we of a king, a bishop or a court
nobody|nadie|No first person in the words"""),
statement_kind=_v("""called|se le llama|IS. The words say what name somebody has, uses or is given: calls herself, is known as, «se dizen»
classed|es de una clase|IS. Somebody is put in a kind of people: a people, a faith, an estate, a colour. Whoever says it puts them there
becomes|pasa a ser|DOES. Turns into, starts or stops being or doing something
undergoes|le ocurre|DOES. Something happens to the subject
acts|hace|DOES. The subject does, says or behaves
tied|está ligado|IS. A tie or a situation: son of, owes to, lives in, holds an office, is a member of a confraternity or a company
like|es así|IS. A quality, a condition, a state of mind
link|enlace|Joins two statements
unclear|no está claro|None fits, or two fit equally"""),
holds=_v("""once|una vez|HOW OFTEN. One deed or one occasion
often|a menudo|HOW OFTEN. A habit, or something repeated. Never by itself a trait of birth
for_now|por ahora|HOW LONG. Has begun and can end
lasting|duradero|HOW LONG. Presented as stable, with no end in view
by_nature|por naturaleza|WHY IT HOLDS. The words present it as born, inseparable or destined. It goes before the others
not_said|no se dice|The words do not show it, or it would have to be argued"""),
norm=_v("""none|ninguna|No rule, permission, power or capacity is told
must|debe|A duty that the text tells. Denied: need not
may|está permitido|A permission that the text tells. Denied: it is not allowed, and the words do not say whether a ban exists
banned|está prohibido|An express ban that the text tells: prohibited, vedado, that nobody dare. Denied: there is no such ban
power|tiene facultad|The legal power to do something so that it holds. Denied: it has no effect, which is not the same as forbidden
can|es capaz|A capacity. Denied: is unable"""),
statement_amount=_v("""none|no se dice|The words give no amount of the subject
all|todos|Every one. Denied: not all
some|algunos|At least one. Denied: nobody
one|uno|One
several|varios|More than one, many too"""),
statement_stance=_v("""affirms|afirma|Says that it is so
denies|niega|Says that it is not so
conditional|en condicional|Stands inside an "if". The speaker says neither that it is so nor that it is not. Never a suspicion or an admission
questions|pregunta|Asks whether, who or why
leaves_open|deja abierto|Tells it without saying whether it is so
calls_for|pide que sea|DIRECTS. Orders, asks for or wants it done. Says nothing about whether it is so
forbids|prohíbe|DIRECTS. Orders or asks that it is not done. A ban that somebody only tells is norm = banned"""),
stance_record_how=_v("""same|lo mismo|The other record rests on the same words: one thing, kept twice
tells|cuenta|This voice tells that event"""),
statement_link=_v("""reason_for|es razón de|The first is given as the reason of the second
even_if|aunque|The second holds although the first does
instead_of|en lugar de|The first is put in the place of the second
follows|viene después|The first comes after the second in time
contradicts|contradice|They cannot both be so
explains|explica|The first makes the second clear
example_of|es ejemplo de|The first is one case of the second
more_exact_than|es más exacto que|The first says the second with more detail
compares|compara|The one is set beside the other as alike
condition_for|es condición de|If the first, then the second. Whoever affirms it affirms the tie, and neither end
purpose_of|es el fin de|The first is what the second is done for
contrasts|contrasta|But: the one is set against the other
fulfils|cumple|The first is done in fulfilment of the second"""),
marker_effect=_v("""weakens|debilita|It seems, perhaps, hardly
strengthens|refuerza|In truth, a hundred times
hearsay|de oídas|Told by others, or a name only repeated
contrary_to_fact|contrario al hecho|Said of a case that the speaker holds to be false"""),
marker_reach=_v("""stated|seguro|It surely covers that stance
open|abierto|The words allow that it does and that it does not"""),
unknown_mark=_v("""not_stated|no consta|The document does not say it
illegible|ilegible|It is there and cannot be read
undecided|sin decidir|The words allow more than one answer
not_read|no leído|It is in a part that was not read or copied"""),
rule_response=_v("""accepts|la acepta|Leaves the rule standing: obeys it, says that it does not reach them, or begs for milder treatment. accepts_how says which. Ibáñez: conversa
honours_not_applied|la honra y no la aplica|Says that the order is respected or obeyed, and that it is not to be carried out here, for whatever reason. Neither obeying nor refusing. No name of Ibáñez is put on it
refuses|la rechaza|Does not comply, or turns its values round, without honouring it. Ibáñez in 1994: perversa. In 1979 that word means a game that needs the rule
questions_ground|cuestiona su fundamento|Attacks its reason, or the right to make it. Ibáñez: subversiva
shows_impossible|muestra que no se puede cumplir|Shows that nobody can obey it, or that obeying leaves one guilty anyway. Ibáñez: reversiva
cannot_tell|no se puede saber|There is an answer to a rule, and it is not clear which"""),
rule_accepts=_v("""carries_out|la cumple|Does what the rule orders, or helps to
asks_mercy|pide clemencia|Asks for mercy, permission or an exception, or makes the fault small
outside_it|dice que no le alcanza|Says that the rule does not reach this person or this deed
other|de otro modo|Leaves the rule standing in none of these ways"""),
question_met=_v("""answered|respondida|What was asked is given, also if whoever asks does not believe it, or if more is added
beside|respuesta que no viene al caso|Something is said, and what was asked is still not given
cannot_say|no sabe o no puede|They say, or the text says, that they do not know or are not able
wont_say|no quiere responder|They say, or the text says, that they do not want to answer
silent|calla|The text says that they said nothing, and speaks neither of will nor of ability
not_told|no se cuenta|The text gives no reply, and does not say that they stayed quiet. It is no silence of theirs"""),
phrase_about=_v("""group|del grupo|Of the group: of all or some of those who bear the name, or of something tied to them, such as their goods or what is done to them
these|de estas personas|Of several people, and not of the group
person|de una persona|Of one person, and not of the group"""),
profile_aspect=_v("""sex|sexo|Whether a man, a woman or several people speak
rank|condición|The standing that the text gives, in the order of its time
living|de qué vive|What they live from, in the text"""),
profile_phase=_v("""all_through|siempre|The same from beginning to end
at_first|al aparecer|How they first appear
at_end|al final|How they end, or who they turn out to be when the truth comes out"""),
profile_sex=_v("""male|hombre|A man. Also an office that only men could hold then: king, judge, soldier, priest
female|mujer|A woman
group|varias personas|Several people, or a body such as a city or a court
not_stated|no se dice|The text does not show it
no_sex|no tiene|Nobody in particular speaks: a text, an animal, the voice of a narrator"""),
profile_rank=_v("""enslaved|en esclavitud|Held as a slave at that moment
freed|liberto|Was a slave and is free now
ruler|soberano|King, queen, prince of a ruling house, sultan
clergy|clero|Priest, friar, nun, bishop, lay brother
noble|nobleza|Title, knight, gentleman, or a noble line told in the text. "Don" alone is not enough
commoner|pueblo llano|None of the above, and the text shows them living by trade, service, work, arms or begging, in a lesser office, or rich without nobility. Theft alone gives no rank
mixed|varias|A group whose members have different ranks
not_stated|no se dice|A person or a group, and the text shows none of these
no_rank|no tiene|Not a person: a city, a court, the voice of a narrator or a song, God, an animal, a text"""),
profile_living=_v("""office|cargo|Rules, judges, governs, or is paid by the crown or a town. Also whoever accuses for it
arms|armas|Soldier, captain, guard
church|Iglesia|Lives from the Church
learning|letras|Writer, poet, doctor, notary, advocate for a client, scholar
trade|comercio|Buys and sells, keeps a shop or an inn, smuggles, lends
carrying|transporte|Boat, mules, carts, messages
craft|oficio manual|Makes or repairs things
land|campo|Field or herd
service|servicio|Serves in a house or for a master. Also a foreman
show|espectáculo|Dances, sings, tells fortunes
sex_trade|vender sexo o mediar en ello|Lives from selling sex or from arranging it: whoever sells it on their own account, the go-between, whoever lives off somebody else who does. The text shows the money, the goods or the trade: to be called whore or bawd is not enough. Whoever is sold by others and gets nothing is not here: not_stated, or slave_work if enslaved, and what is done to them goes in the statements
healing|curar y asistir partos sin título|Midwife, saludadora, whoever cures with herbs, words or hands and has no title. A doctor or surgeon with a title is learning
property|rentas|Rents, an estate, inherited money
begging|limosna|Begs
taking|robo|Robbery, theft, piracy
slave_work|trabajo en esclavitud|Enslaved, and the text shows no other work
kept|en casa de los suyos|The text shows them living in the house of family or husband. To be named as a wife or mother is not enough
mixed|varias cosas|A group that lives from different things, none above the others
not_stated|no se dice|A person or a group, and the text does not show it
no_living|no tiene|Not a person, as in no_rank"""),
judgement_matter=_v("""power|poder|What the speaker is to those spoken of, in the act of saying these words
favour|a favor o en contra|How the speaker shows those spoken of, by these words in this place
treated|trato en la obra|How the work as a whole treats this character"""),
judgement_power=_v("""self|de sí mismo|Speaks of themselves, or of a group to which they belong
owner|amo|Owns them, or is their master or employer
decides|decide|Can order, judge, punish, arrest or free them, or makes law about them
asks_power|pide al poder|Accuses, reports, petitions or pleads about them before somebody who decides, for or against
under|depende|Serves them, is held by them or depends on them
beside|al lado|Lives, works, deals, loves, travels or fights beside or against them, with no power given by office
tells|cuenta|Only tells or studies: narrator, author, scholar, collector
not_stated|no se dice|The text does not show it"""),
judgement_favour=_v("""good|a favor|Praises, defends, pities as wronged, denies a charge, asks for something for them, or claims the name with pride
bad|en contra|Blames, insults, mocks, suspects, belittles, or gives a harmful trait or a ban as deserved
mixed|las dos cosas|Both, each in its own words, and neither only a step to the other
neither|ni lo uno ni lo otro|Names, describes or tells without praising or blaming
cannot_tell|no se puede saber|Praise and blame are both possible, and the text does not settle it"""),
judgement_treated=_v("""well|bien|Shown as admirable, wronged or in the right
badly|mal|Shown as harmful, ridiculous or in the wrong
mixed|las dos cosas|Clearly both
neither|ni lo uno ni lo otro|Only passes by, or has a function and no judgement
cannot_tell|no se puede saber|There are signs both ways that do not settle it"""),
judgement_covers=_v("""whole|la obra entera|The whole work was read
part|una parte|Only a part of the work was read, and the judgement is about that part"""),
voice_person=_v("""is|es|The voice is this person, this body or this character
one_of|es una de ellas|Several speak together, or a body does, and this is one of them
through|lleva la voz|Carries the words of the voice because it is their task, such as an attorney who signs the petition
for|habla por|The voice speaks in the name of this person, who does not speak here"""),
page_counts=_v("""printed|impresa|The number printed on the paper
file|del archivo|The order of the page inside the file that we link to, counting from 1. The number printed on the paper is another
issue|del número|The order of the page inside that issue of the newspaper, which may be longer than the file
image|imagen|An image of the archive
leaf|folio|A leaf of the document
entry|ficha|No page: the entry of the catalogue
page|página|A page, and nobody said whether it is the printed number or the order in the file
other|otra cosa|Something else: a number of a list, a chapter, words that are no number"""),
page_how=_v("""words|lo dice la página|The page says so: "p. 12 del PDF", "img 3"
file_name|por el nombre del archivo|The name of the file gives the printed pages that it holds, and the number fits only as one of the two. We did not open the file to see it"""),
voice_stands=_v("""own|voz propia|One of those whom that document or work sets apart speaks, or their husband, wife or child. It says who speaks and puts nobody in a group: whoever answers "we are no gitanos" is an own voice too
for_them|en su favor|Somebody else speaks for them because it is their task: an attorney, a protector
other|voz ajena|Somebody else speaks of them
unclear|no está claro|The document or the work does not say enough"""),
met_told_by=_v("""text|el texto|The clerk, a witness, the judge or the person's own reported words say how it was met
reader|quien lee|Only we see it, by setting the reply beside the question"""),
idea_family=_v("""crime|Delito y peligro|What the idea is about: harm done or feared, and being cleared of it. Not whether it praises or blames|Crime and danger
character|Carácter|What the idea is about: how somebody behaves towards others. Not whether it praises or blames|Character
honour|Honra y desprecio|What the idea is about: rank, blood, esteem and contempt. Not whether it praises or blames|Honour and contempt
goods|Bienes y trabajo|What the idea is about: what somebody has and works at. Not whether it praises or blames|Wealth and work
faith|Fe y magia|What the idea is about: belief, devotion, curses and magic. Not whether it praises or blames|Faith and magic
freedom|Libertad y lugar|What the idea is about: being free or not, and belonging to a place or not. Not whether it praises or blames|Freedom and place
body|Cuerpo y talento|What the idea is about: looks, wits and skill. Not whether it praises or blames|Body and talent
suffering|Sufrimiento|What the idea is about: what somebody bears or fears. Not whether it praises or blames|Suffering"""),
idea=_v("""thief|ladrón|Steals, or is said to live by it
liar|embustero|Deceives, pretends to be what they are not
beggar|mendigo|Begs
idle|ocioso|Does not work
bad|malo|Morally bad, with no more said
trustworthy|de fiar|Keeps secrets, tells the truth
clever|listo|Sharp, cunning, ahead of their years
dull|torpe|Foolish, slow
fanatic|fanático|Blind in belief
free|libre|Nobody's slave, or not bound
enslaved|esclavo|Held as a slave
poor|pobre|Lacks what is needed to live
rich|rico|Has plenty
wretched|desdichado|Unhappy, wretched, unlucky
unprotected|desamparado|Without refuge or defence
outcast|paria|Shut out, set apart
noble|hidalgo|Of noble condition
low_born|de baja condición|Of low or humble birth or condition, said as a reproach or as plain fact. Not a low deed, nor the stain of descent, nor being poor|of low birth
clean_blood|limpio de sangre|Without the descent that the speaker counts as a stain
unworthy|indigno|Does not deserve something
despised|tenido en poco|Held in contempt by others
rustic|rústico|Coarse, of the country
vagrant|vagabundo|Goes from place to place with no home
criminal|delincuente|Commits crimes, with no more said
bandit|bandolero|Robs on the roads, or is outside the law
harmful|dañino|Hurts others or the kingdom
rebel|rebelde|Does not obey, defies the law
infamous|infame|Without honour
tainted|contagiado|Spoken of as a disease, an infection or a stain that passes on
sorcerer|hechicero|Works magic or tells the future
honest|honrado|Lives decently and keeps the law
innocent|inocente|Has done nothing to be punished for
able|capaz|Fit for something, such as work
worker|trabajador|Lives by their own work
armed|armado|Carries weapons
ill|enfermo|Spoken of as sick
cursed|maldito|Under a curse, damned
persecuted|perseguido|Hunted or oppressed
christian|buen cristiano|A good Christian|good Christian
fearful|temeroso|Lives in fear
artist|artista|Sings, plays or creates
outsider|forastero|From elsewhere, or with no homeland
loyal|leal|Faithful, grateful or true to their own
devilish|endiablado|Of the devil
apart|vive aparte|Keeps to their own, or is kept apart|lives apart
murderer|asesino|Kills, or is said to
generous|generoso|Gives freely
greedy|codicioso|Wants too much
useful|útil|Brings profit to others or to the land
dirty|sucio|Dirty
suspect|sospechoso|Not trusted
drunk|bebedor|Drinks too much|drunkard
fugitive|fugitivo|Has run away|runaway
impious|impío|Against God or the Church
godkiller|deicida|Killed Christ|killer of Christ
vengeful|vengativo|Bears grudges
good|bueno|Morally good, with no more said
at_risk|en peligro|Lives in danger, or with their life at stake
beast_or_thing|animal o cosa|Called a dog, another animal or a thing, or likened to one|beast or thing
property|tratado como propiedad|Sold, given, returned, priced, shared out or listed as goods, with no figure of speech. Words that both sell somebody and liken them to an animal take both ideas|treated as property
equal|igual|As much a person as anybody, or of the same worth
beautiful|hermoso|Fair of body or face
brave|valiente|Has courage
admired|admirado|Held up for admiration or envy"""),
)
# the wider heading under which a list shows each code. FAMILY[<list>][<code>] is a code of the list <list>_family. A family tells what an idea is about, not whether it praises or blames
FAMILY=dict(idea={i:f for f,t in dict(crime='thief criminal murderer bandit harmful suspect armed rebel innocent',
 character='honest liar good bad loyal trustworthy greedy generous brave drunk vengeful',
 honour='infamous despised noble low_born clean_blood tainted unworthy beast_or_thing outcast equal rustic admired',
 goods='rich poor beggar worker idle useful',
 faith='christian impious godkiller cursed devilish sorcerer fanatic',
 freedom='enslaved property free fugitive vagrant apart outsider',
 body='clever dull able beautiful dirty artist',
 suffering='wretched persecuted ill unprotected at_risk fearful').items() for i in t.split()})
_M=VOCAB['stop_meaning']   # meanings that are put together from other codes
for k,(en,es,d) in list(VOCAB['role'].items()): _M.setdefault('took_part_in_event_as_'+k,(f'took part in an event there, as {en}',f'intervino allí en un suceso, como {es}','Whether they were there in person is not known'))
for k,(en,es,d) in list(VOCAB['reality'].items()): _M.setdefault('event_'+k,(f'place of an event that is {en}',f'lugar de un suceso {es}','Not an established event: it puts nobody there'))
for k,(en,es,d) in list(VOCAB['predicate'].items()): _M.setdefault('place_of_'+k,(f'place noted for: {en}',f'lugar anotado para: {es}','The place goes with that statement: it does not say that the person was there'))
for k,(en,es,d) in list(VOCAB['place_role'].items()): _M.setdefault(k,(en,es,d))
for k,(en,es,d) in list(_M.items()): _M.setdefault('denied_'+k,('somebody denies: '+en,'alguien niega: '+es,''))
import reading_pass as _RP   # the questions of the one pass over each text: docs/READING_PASS.md
VOCAB.update(pass_section={x['code']:(x['code'].replace('_',' '),x['code'].replace('_',' ') if x['es']=='' else x['es'],x['en']) for x in _RP.SECTIONS},pass_answer=dict(_RP.ANSWERS),left_out=dict(_RP.LEFT))
ONLY_SUMMARY={'reality':{'versions_differ'},'sex':{'disputed'}}   # codes the builder writes and nobody enters
RENAMED={'level':{'core':'main','borderline':'connected','context':'background'}}
# value of one unit in the smallest unit of its system. Ratios without a sourced check are marked in schema/SCHEMA.md
UNITS={'TOURNOIS':('denier',{'denier':1,'sou':12,'livre':240}),'PARISIS':('denier',{'denier':1,'sou':12,'livre':240}),'FRANC':('centime',{'centime':1,'franc':100}),'CAS':('maravedi',{'maravedi':1,'real':34,'ducado':375}),'CAS.PLATA':('maravedi',{'maravedi':1,'real':34}),'CAS.VELLON':('maravedi',{'maravedi':1,'real':34}),
 **{s:('dinero',{'dinero':1,'sueldo':12,'libra':240}) for s in('MALL','BCN','VAL','JAQ','SAR')},'PESO':('tomin',{'tomin':1,'peso':8}),'NAP':('grano',{'grano':1,'tarin':20,'ducado':100})}
