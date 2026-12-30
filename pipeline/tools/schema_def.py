"""The one definition of the database: tables, columns, types, links and views. build.py creates the SQLite file from it and
document.py prints the data dictionary and the diagram from it, so neither can drift from the other.
Line: name TYPE[!=required] [>table.column] [#vocabulary] | meaning   (TYPE: T text, I integer, R real, J JSON text, B 0/1, D date yyyy-mm-dd)"""
_T='''
@entities | Every person, event and collective in one list, so that any claim can point to any of them. | pk id
id T! | Identifier: P- person, E- event, C- collective. If two are joined, the one that was public first stays, and records or versions says where the other went
kind T! | person, event or collective
label T! | Name, title or description to show
@actors | Everybody and every body that a claim can speak of, in one list: people, and collectives of every kind, from the women of a street to a royal council. An actor is whoever can do something, suffer something, own something or be spoken of. The word is that of the study of networks, and not the trade of the stage. A summary worked out from the claims. kind and form say what each one is. Some fields are only for people, or only for collectives: there, empty means that it does not apply, and never that it is unknown. Never add the two kinds: a parish is not one more human being | pk id
id T! >entities.id | Identifier: P-… for a person, C-… for a collective
kind T! #actor_kind | person or collective
form T! #actor_form | What sort of actor it is. A program works it out from kind, from type and from whether the body is described as an institution
label T! | What to show. Of a person, the name, or a description in square brackets for people without a name. Of a collective, its description in Spanish, ours
label_en T | The same in English, if it is not only a name. Empty = show label
label_status T | How the English label was made: machine or reviewed. Empty = there is none, or we do not know who wrote it
name T ?person | Name as best known; empty if the source gives none
sex T #sex | Of a person, the working index of sex, taken from how sources class them; "disputed" when claims with predicate sex disagree or say that it changed. Of a collective, male, female or mixed. Empty = not recorded
level T #level !person | Why we follow it: as a main subject, as somebody connected, or as background. It says nothing about being marginalised
study J #study | Reading campaigns through which it came in. It says what we were reading, never what the person or the group was. Empty for background
groups J! | Names of groups applied to it and how: affirmed_by_self, self_under_coercion (only under duress), attributed, reported_only, compared (only likened to them), disputed, overruled, denied, doubted, analytical (only we or modern scholars say it)
active_from D | First date at which a source places it in life, or shows the collective acting
active_to D | Last date at which a source does so. Never after death_to
mentioned_until D | Last date in any document about it, also after a death
verification T! | Best reading behind it: reread (a comparison is recorded), image, htr_ocr or indirect
n_sources I! | Different sources behind the claims about it
disputed B! | 1 if some claim about it is disputed
summary_es T | Short summary in Spanish (the original). Written by us
summary_en T | Its English translation
life_story_es T | Life story in Spanish (the original). Written by us from the claims
life_story_en T | Its English translation
translation_status T | Of the summary and the story: machine or reviewed; empty if there is no translation
not_to_confuse_with T | Similar people or bodies that are another
note T | Free note, ours
birth_from D ?person | Earliest possible birth date
birth_to D ?person | Latest possible birth date
birth_basis T ?person | documented, baptism, computed (from stated ages), computed_ages_disagree, before_baptism
death_from D ?person | Earliest possible date of death
death_to D ?person | Latest possible date of death
death_basis T #modality ?person | Force of the claim that gives the death: recorded, alleged…
story_to_check B! ?person | 1 if something said about the person was refuted, or lost its support, after the texts were written
life_id T >lives.id ?person | The joined life this record belongs to, if any. To count human beings, count COALESCE(life_id, id) where kind is person: the records of one life are then one
type T #collective_type ?collective | Kind of collective, as our records class it
type_disputed B! ?collective | 1 if sources disagree about the kind
place T ?collective | Where the collective is or was, by its name today. The places of a person are in stops
place_id T >places.id ?collective | Place located
date_text T ?collective | When the collective is described, as entered. When it is seen acting is in active_from and active_to
date_from D ?collective | Earliest date of the description
date_to D ?collective | Latest date of the description
source_id T >sources.id ?collective | Source of the description
standing B! ?collective | 1 if it can be counted
batch T! >batches.batch ?collective | Batch of the description
institution_kind T #institution_kind ?collective | What kind of institution. Empty = nobody has described it as one
institution_unit T! #institution_unit ?institution | One body, or a whole that we cannot tell apart
institution_note_es T ?institution | Note about the institution, in Spanish
institution_note_en T ?institution | Its English translation
institution_batch T! >batches.batch ?institution | Batch that describes it as an institution
@lives | A joined life: two or more persons that are probably one human being, below the 95 that merges records. The persons stay apart, each with its identifier, sources and words, and undoing the life changes nothing else. | pk id
id T! | Identifier V-…
main_person_id T! >actors.id | The person whose name and summary stand for the life
name T! | Name to show
probability R! | From 80 to 100: the chance that ALL its persons are one, and not only each pair
reason T! | Why, in Spanish. There is always something beyond the name and the title
n_persons I! | How many persons it joins
decided_on T! | Date of the decision
author T! | Who decided
@life_persons | Which persons a joined life holds. | pk life_id,person_id
life_id T! >lives.id | The life
person_id T! >actors.id | The person. In one life at most
position I! | Order in time, by the first date of each
is_main B! | 1 for the person whose name stands for the life
probability R! | The chance that this person is the main person of the life. 100 for the main one
linked_to T >actors.id | The person of the same life with whom the link is argued. Empty for the main one
link_probability R | The chance that these two alone are one person
arguments J | For (+) and against (-), in Spanish
@life_clashes | What does not fit between the persons of one joined life. Both statements stay in claims: neither is corrected. |
life_id T! >lives.id | The life
kind T! #life_clash | What clashes
person_id T >actors.id | One of the persons
other_person_id T >actors.id | The other
claim_id T >claims.id | One statement
other_claim_id T >claims.id | The other
note T | In words, in Spanish
found_by T! | reader, or builder when the program found it by itself
@records | One person as found in one batch of reading, before joining. Kept so that every join can be undone, and as the list that leads from any old identifier to today's person. | pk id
id T! | Identifier P-… of the record. Never changes
person_id T! >actors.id | Person it belongs to today
batch T! >batches.batch | Batch it came in
local_key T! | Key inside the batch
name T | Name in this record. A decision never writes over it
descriptor T | Description used when there is no name
sex T #sex | Sex as classed in this record
level T! #level | Level given in this record
reason T | Why it was recorded
summary_es T | Summary in Spanish
life_story_es T | Life story in Spanish
not_to_confuse_with T | Similar people who are someone else
note T | Free note
@names | Every form of a name, for searching: of people, and of the institutions that our records mention. |
actor_id T! >actors.id | Whose name it is: a person or a collective
person_id T >actors.id | The same if it is a person; empty for a collective
record_id T >records.id | Record of a person that gives this form
wording T! | A form of the name. As the document writes it only when source_basis is stated or found_in_passage
type T! #name_type | What kind of name it is
source_id T >sources.id | The document the form is taken from. Read it with source_basis: only with stated or found_in_passage is it known that the document writes it so
source_basis T! #name_basis | How we know the source: stated, found_in_passage, only_source (the record rests on one document, but nobody has checked that it spells the name this way: the form may be ours) or not_recorded
speaker T #speaker | Who calls the person so, if the reading says it; empty = not noted
date_text T | When it was used, if the source says
doubtful B! | 1 if the reading of the name is doubtful
search_key T! | The same name without accents or capitals
loose_key T! | A looser key that puts common old spellings together (Joseph and José, x and j, b and v). It finds; it does not prove
batch T >batches.batch | Batch that gives the name of an institution
@events | One event, after joining versions judged to be the same event. A SUMMARY: date, place, reality and size are claims, each with its source (occurred_on, occurred_at, reality_is, size). | pk id
id T! >entities.id | Identifier E-…
title_es T! | Title in Spanish. Ours
title_en T | Title in English
type T! #event_type | Kind of event
subtype T | Free detail of the kind; "requisitoria" marks a wanted notice in a gazette
freedom T #freedom | In what way somebody gets out of slavery or captivity here, or is refused it. Also on a lawsuit, a rule or a sale, whose type stays. Empty if the event decides nothing about that. Being let out of prison or the galleys is not entered here. Since release 6.0.100
date_text T! | Date as entered. If versions disagree, all of them, separated by /
date_from D | Earliest date in any standing version
date_to D | Latest date in any standing version
date_end_to D | Latest end
date_kind T #date_kind | What a range of dates means; empty if the date is not a range
date_disputed B! | 1 if versions give dates that cannot both be true
sort_date D | Middle of the range, moved where needed so that an event never comes before what it follows or answers. Only for putting things in order
place T | Place, by its name today
place_id T >places.id | Place located
place_role T #place_role | What that place is: where it happened, where it was decided…
place_affected T | Place where it took effect, if another. If there are several, all of them, and each has its own row in v_event_places
place_affected_id T >places.id | That place, located. Empty if there are several
place_disputed B! | 1 if versions give different places for the same role. See v_event_places
reality T! #reality | Whether it happened, was only ordered, alleged…
concerns T! #concerns | marginalisation = a group name, a measure against a group, or one of the 17 charges for what people believed, were or how they lived (vagrancy, sodomy, bigamy, concubinage, adultery, procuring, prostitution, cross-dressing, sorcery, witchcraft, false sanctity, judaizing, secret Islam, Protestantism, propositions, blasphemy, other heresy) stands behind the event; life = none of those is recorded, though there may be another charge, such as theft or killing. Worked out by the program from what is entered, the same way for everybody. A group name counts wherever it comes from: a reader put it on the event, a measure names it, or the documents of the event use it (event_groups.basis = named_in_its_papers). So a wanted notice for a theft counts when it calls the person itinerant, and not when it only gives a trade. Until release 6.0.35 names found only in the documents did not count. Harm done to somebody is not marginalisation by itself. To find every event with a charge use offences, not this column
concerns_because J #concerns_because | Which reasons put the event under marginalisation, worked out by the program and never entered. A list; no value when concerns = life. A group at which a measure is aimed counts as measure and not again as a name. An event with only a name is not thereby ordinary: in a lawsuit for freedom the name is the whole matter. Since release 6.0.45
offences J #offence | What a case, rule or measure is about, in our coding. It names nobody: who was charged is in the claims
speaker T #speaker | Who tells it
speaker_name T | Name or description of the speaker
level T! #level | Why we follow it
description_es T! | What happened, in Spanish. Ours
description_en T | The same in English
translation_status T | machine or reviewed; empty if there is no translation
source_id T! >sources.id | Source of the main version
page T | Page, folio or image
method T #method | How the source was read
status T! #status | Whether it stands
undermined T #undermined | Why its support has fallen, if it has
standing B! | 1 if it can be counted. 0 if it was our error, was superseded, or lost its support
n_versions I! | Versions joined
response T #response | Answer to a petition, if known
note T | Free note, ours
batch T! >batches.batch | Batch of the main version
@versions | One event or collective as told in one batch, before joining. Kept so that every join can be undone. | pk id
id T! | Identifier E-… or C-… of the version. Never changes
entity_id T! >entities.id | Event or collective it belongs to today
batch T! >batches.batch | Batch
local_key T! | Key inside the batch
title_es T! | Title of the event, or description of the collective
description_es T | What happened
source_id T >sources.id | Source
page T | Page
method T #method | How it was read
speaker T #speaker | Who tells it
speaker_name T | Name or description of the speaker
reading_confidence R | 0 to 100: is the text read correctly?
interpretation_confidence R | 0 to 100: is the meaning right?
status T! #status | Whether it stands
note T | Free note
@event_groups | Index of the groups that an event touches, for finding events. It is not a statement by a source: for who applied a name to whom, use v_group_claims. | pk event_id,group_code
event_id T! >events.id | Event
group_code T! >groups.code | Group
basis T! | participant (somebody who takes part carries the name), impact (the event is aimed at the group), absence (the source says they were NOT there), our_reading, or named_in_its_papers (nobody put the group on the event: the program took it from a document of this event that gives the name to somebody it is about; never from a surname, from a scholar, from us, from a name denied or doubted, nor from what another document calls them)
named_by T! | Whose word the name is, at best, for this event: period, period_as_reported, modern, ours, not_recorded, in_the_passage (a passage copied from the document of this event has the word, but nobody has noted who says it nor of whom) or only_in_another_paper (the period does call one of them so, but not in the documents of this event: it may be years later). ours = nobody recorded in this event says it and no copied passage has the word: the code is our reading. Show it beside every count of events by group
@event_impacts | What an event changed, for whom, and by what means. | pk id
id T! | Identifier
event_id T! >events.id | Event
version_id T! | Version that says so
group_code T >groups.code | Group affected, if it was aimed at one
applies_to_sex T #sex | Filled if a speaker says that the rule or harm falls on women, or on men, as such. Never our inference: that is a claim gender_reading
compared_with T | Who, in the words of the report, was treated otherwise in the same matter
domain T! #domain | Side of life affected
direction T! #direction | Better, worse or neither
mechanism T #mechanism | By what means
grounds J #grounds | Reasons a speaker gives
speaker T #speaker | Who gives those reasons, or says on whom it falls
scope_ordered T #scope | Reach as ordered
scope_documented T #scope | Reach as documented
basis T! #impact_basis | Text, documented consequence or inference
target T | Who or what was affected, in our words
agent T | Who did it, in our words
agent_kind T #agent_kind | What kind of body or person did it, as the reader found it. Empty = nobody has entered it; not_stated = the source does not say. Never guessed from the type of event. Since release 6.0.45, so older effects are empty
note T | Free note
@claims | The centre of the database. One row = one source says one thing about a person, an event or a collective. Claims that turn out false stay, marked. | pk id
id T! | Identifier H-…. Given once and never changed, even if the claim is corrected
subject T! >entities.id | Who or what the claim is about
predicate T! #predicate | What is said: a property (age, occupation), a tie (mother_of), a part in an event, or a statement about an event or collective. Read it as: subject IS predicate object
object T >entities.id | The other person, event or collective, if any
value T | The content: free text in Spanish, in our words, or a code (see each predicate)
term T | The word of the source for it, found inside a quotation of the report
term_unconfirmed T | A word offered as the source's that does not appear inside any quotation. Do not count it as vocabulary of the period
contrast T | The opposite word, when somebody denies a name: term "converso", contrast "cristiano viejo"
tie_kind T #tie_kind | On tied_to: kind of tie. On father_of and mother_of: birth, adoptive, foster or step; empty = not stated
date_text T | Date of the FACT, as entered
date_from D | Earliest date
date_to D | Latest date
date_kind T #date_kind | What a range means
date_end T | End, as entered
date_end_to D | Latest end
date_said T | When it was said, if that is not the date of the fact
said_from D | Earliest date on which it was said
said_to D | Latest date
date_as_written T | The date as the document gives it, when it counts the year or the days otherwise. date is then the same day in OUR reckoning (year from 1 January)
calendar T #calendar | How the document counts, when it is not the ordinary way. It explains date_as_written: date is already converted
date_basis T #date_basis | How the date is known. Empty = whoever entered it did not say
sequence I | Order in the speaker's own account, when the stays have no dates, or of the stops of a journey
presence T #presence | On was_in, resides_in and stays_in: what the source says about being there. Empty = simply that they were, or lived, there
journey T | Name shared by the stops of ONE journey that the source tells. Without it, two places are joined only by us, in order of date
why T | Why they moved, stayed or left, according to the speaker of the claim, in our words. Empty = nobody says it, or nobody noted it
duration T | How long, as told: "doce años"
sort_date D | Middle of the range, or the sort_date of the event. Only for putting things in order
place_words T | The place as the document writes it
place_text T | The place by its name today, or the clearest name we can give
place_id T >places.id | Place located. Empty if there are rival places: see place_readings
place_confidence R | 0 to 100: is it that place? Empty = no doubt was recorded. 50 = the reader marked the place as doubtful: it keeps its place_id, so show the doubt beside it
source_id T >sources.id | Source; empty only for ties we infer
page T | Page, folio or image
method T #method | How the source was read
reading_confidence R | 0 to 100: is the text read correctly? Empty = the reader did not say
interpretation_confidence R | 0 to 100: is the meaning right? Empty = the reader did not say
modality T! #modality | With what force it is said
speaker T #speaker | Who says it
speaker_id T >entities.id | The speaker, if in the database: a person, or an office
speaker_name T | The speaker in words, if not. "not named in the report" = somebody looked
on_behalf_of T | For whom the speaker speaks (a lawyer, a guardian): identifier or words
coercion T #coercion | Whether the speaker was under duress. Empty = nobody noted it
stance T #stance | Whether the speaker affirms, denies, doubts… Where assumed names it, "affirms" was supplied by the program: show it as stance_shown of v_group_claims does
grounds J #grounds | Reasons the speaker gives for the name or the charge
said_in T >events.id | The act in which it was said: the hearing, the petition, the sentence
decided_by T | Who decided or ordered it: identifier of an office or person, or words
basis T #basis | On ties: written in the source or inferred by us. Also "inferred" on other claims that we deduce
probability R | 0 to 100, for inferred ties and for doubts about identity. Empty = no estimate
arguments J | Arguments for and against
status T! #status | Whether it stands, and if not, whose word or error it was
undermined T #undermined | Why its support has fallen, if it has
standing B! | 1 if it can be counted. 0 if it was our error, was superseded or overruled, lost its support, or is only a question. USE THIS TO FILTER
evidence T! #evidence | What the claim rests on in the source layer
reason T | Why it was corrected, refuted, superseded or overruled
exclude_from_dates B! | 1 if an age should not be used to compute a birth date
heard_from T | From whom the speaker heard it: identifier or words
alternative_reading T | Another possible reading
assumed J | Fields the reader left out and the program filled: modality, stance, place_role, speaker_id… A default, not a reading
note T | Free note, ours
made_by T! #made_by | Reader, builder (from the block of an event or collective) or decision
batch T! | Batch, or decision:…
subject_record T! | Record or version the claim was first attached to
object_record T | The same for the object
@claim_links | How one claim depends on another. |
claim_id T! >claims.id | Claim
relation T! #claim_relation | Superseded by, rests on, rival of, same statement
other_id T! | The other claim
@place_readings | Several possible places for one claim, or a place that goes against the shared list of wordings. |
claim_id T! >claims.id | Claim
place_text T! | Name
place_id T >places.id | Place located
confidence R | 0 to 100
reason T | Why
@money | Sums, goods and prices, one row per entry, each the detail of a claim. Rival sums are rival claims: read the speaker before adding. | pk id
id T! | Identifier of the entry
claim_id T! >claims.id | Claim it details: who says it, when, and whether it stands
counterpart T >entities.id | The other party, if in the database
collected_by T >entities.id | Who actually collected it, if neither party (a husband who takes his wife's wage)
paid_by T #payer | Who paid; on freedom_price always
kind T! #money_kind | Kind
direction T #money_direction | Whether the subject receives or pays. Empty = the source does not settle it, or paid_by says it
amount T! | Amount as counted by the source. "?" = no figure given; "none" = the source says there was nothing
quantity_min R | Lowest figure in the smallest unit of the system; empty if it cannot be computed safely
quantity_max R | Highest figure in the same unit
unit T | That unit: maravedi, dinero… or the good itself
system T #money_system | Money of account. Never add across systems
system_inferred B! | 1 if we deduced the system from the place
uncertain B! | 1 if the figure is approximate, the reading doubtful, or the ratio of the units unchecked
per T #per | Rate: per day, year… Empty = a single sum
of_sex T #sex | Filled when the sum is for the women, or for the men, of a mixed group
for_how_many R | How many people one sum pays for, or buys: 11 for eleven people sold together. Empty = one, or not stated: read words
each B! | 1 if the sum is for each member of a collective
times R | How many days or units were paid at that rate
payment T #payment | Claimed, ordered, owed, paid… Empty = not recorded
asset T #asset | What part of a total it is
part B! | 1 if it is a part of a total, or the balance left of a debt, given in the same claim; leave it out of sums
joint T | Shared key when several claims quote one single sum for several people; count it once
words T | Words of the source, found inside a quotation
our_words T | The same in our words, or words that could not be confirmed as a quotation
@measures | Figures that size an event or a collective: people, households, places, time. One row per figure, detail of a claim, so each has a speaker and a source. Rival figures are rival rows. | pk id
id T! | Identifier of the entry
claim_id T! >claims.id | Claim it details: who says it, where, and whether it still stands
aspect T! #aspect | What was counted
amount T! | Figure as given: 88 person, 300..400 household, 1500.. person (more than), ..20 person (at most), 300~ person (about), 310|400 person (two readings), ? person (many, no figure)
quantity_min R | Lowest figure; empty if there is none
quantity_max R | Highest figure; empty if there is none or it is open
unit T! #measure_unit | What one unit is. Never add or compare across units
uncertain B! | 1 if approximate or the reading doubtful
origin T! #figure_origin | Stated by the speaker, calculated, or estimated
formula T | How it was calculated or estimated, and from what
per T #per | Rate: per day, month, year
sex T #sex | Filled if the figure counts only women or only men
part B! | 1 if it covers only a part (one kingdom, one day). Leave it out of totals
out_of T | Whole it was taken from, if the speaker gives it: 177 house
out_of_min R | Lowest figure of that whole
out_of_max R | Highest figure of that whole
out_of_id T >entities.id | Collective whose population is the whole. The pairing is our choice, not the speaker's. The share is worked out in v_event_share, for every rival figure
words T | Words of the source, found inside a quotation
our_words T | The same in our words, or words that could not be confirmed
@claim_codes | Household, housing, tax status, literacy, hunger, what a speaker says about consent, and what a proof was. No row means not recorded. |
claim_id T! >claims.id | Claim it details
code T! #code | Situation
figure R | Figure, for household.size
words T | Words of the source, if given
@offences | What a person was charged with or convicted of. A charge, never an identity. |
claim_id T! >claims.id | Claim that joins person and case. Its modality says if it is a charge or a ruling
code T! #offence | Offence
words T | The charge as worded, found inside a quotation
our_words T | The charge in our words, or words that could not be confirmed
act T | The act described, if any
degree T #degree | Part taken
derived B! | 1 if a program took it from existing text and nobody has checked it
@outcomes | How a case ended for one person. No row means not recorded, not that there was no ending. |
claim_id T! >claims.id | Claim that joins person and case; decided_by there says who decided
code T! #outcome | Outcome
date_text T | Date as entered
words T | Words of the source, found inside a quotation
our_words T | The same in our words
derived B! | 1 if a program took it from existing text and nobody has checked it
@penalties | Punishments, one row each, so that they can be counted. |
claim_id T! >claims.id | Claim that joins person and case; decided_by there says who ordered it
kind T! #penalty | Kind of punishment
amount T | Amount or length: 200 lash, 10 year, 2000 maravedi, 1 life
quantity_min R | Lowest figure
quantity_max R | Highest figure
unit T #penalty_unit | Unit
each B! | 1 if it is for each of several people; 0 if for this person, or not stated
joint T | Shared key when one punishment (a fine, the costs) falls on several people together
state T! #penalty_state | Whether it was carried out
condition T | For state conditional: only if what
words T | Words of the source, found inside a quotation
our_words T | The same in our words: from where they were banished, under what threat
derived B! | 1 if a program took it from existing text and nobody has checked it
@harms | What a person is said to have suffered, in an event or during a stay. |
claim_id T! >claims.id | Claim that joins person and event or place. Its speaker says who tells it
code T! #harm | Harm
words T | Words of the source, found inside a quotation
our_words T | The same in our words, or words that could not be confirmed
@sources | Every text that somebody opened or that we know of: a lawsuit, a letter, a newspaper, a novel, a play, a study, a catalogue. type says what sort of thing it is, and role what it is to us. One row for each copy, so a book that carries three plays is one row, and the plays are in works. Nothing here is a judgement of ours except where said. | pk id
id T! | Identifier F-…. Given once and never changed, even if the reference is corrected
shelfmark T | Archive reference
title T | Title. Often a description given by the archive or by us, not the document's own
type T #source_type | Kind of source
date T | Date; if readers date it differently, the range that holds them all
url T | Web address
pares_id T | Identifier in PARES, the portal of the Spanish archives
variants J | Other ways its reference has been written in our reports
date_from D | Earliest date that the date allows. Worked out from it
date_to D | Latest date
reuse T! #reuse | On what terms its words may be published
credit T | The credit line the archive or publisher asks for
found_by T >searches.id | The search that led to it. Empty = nobody noted it
role T #source_role | What it is to us: a document of the time, literature, a modern study, a finding aid or a report of ours. Empty = nobody has judged it, as with a book that may be old or modern
role_from T #decided_how | Whether a rule took the role from the type, or a reader judged it
@source_read_in | The study, edition or other work through which we know a document that we have not read ourselves. source_id is the document, and read_in_source_id is the work that we opened. A document may have several. Without a row, nobody has said it, or we read the document. | pk source_id,read_in_source_id
source_id T! >sources.id | The document
read_in_source_id T! >sources.id | The study or other work in which we read of it
batch T! >batches.batch | Batch
@source_remarks | What somebody, or we, say about a document: that it is forged, misdated, a copy of another; notes from reading it. | 
source_id T! >sources.id | Document
kind T! #remark | What is said of it
value T | Detail
other_source_id T >sources.id | The document it is a copy of
words T | Words of whoever says it
speaker T #speaker | Who says it. Empty = a note of ours
reason T | Reasons
batch T! >batches.batch | Batch
@primary_sources | The document behind what we read, when we read a study, a web page or a catalogue entry that cites it: which document it is, and who says so. With a claim or an event, it backs that one; with neither, everything that rests on the source. It is a reference, not a reading: nobody of ours has seen that document unless primary_source_id has claims read in its image. |
claim_id T >claims.id | The claim it backs
event_id T >events.id | The event it backs
source_id T! >sources.id | What we read, which cites the document
primary_source_id T >sources.id | The document, if it is one of our sources
reference T | The document as it is cited: archive, shelfmark, folio. Empty if primary_source_id says it all
page T | Where in the document
url T | Its address, if it has one that opens the document or its record
stated_by T! #speaker | Who gives the reference: scholar, cataloguer, press, or researcher when it is us who found it
note T | How far it was checked, or what is missing in the reference
batch T! >batches.batch | Batch
@group_bases | On what basis somebody defines a group, or says that a person is one of it: blood, trade, way of life… One row for each basis, so one act can have several. It is what that speaker says, never what the group was. What WE conclude is not here: it stays in claims.grounds, with the speaker researcher. |
claim_id T >claims.id | The claim in which it is said
event_id T >events.id | The event in which it is said, such as a law
argument_id T >arguments.id | The argument in which it is said
source_id T! >sources.id | The document
page T | Where in the document
group_code T >groups.code | The group, by our code. Empty if our list has none for the name, such as "castellano"
group_named T | The name that the speaker uses, as written. Empty if they use none
basis T! #grounds | What the definition rests on
words T! | The exact words
told T! #basis_told | Whether the words say it, the name carries it, or a reader deduced it
use T! #basis_use | What the speaker does with it: it defines, it is a sign, it proves, or it is rejected
speaker T! #speaker | Who says it
speaker_name T | Name or description of whoever says it
sure I! | 1 to 3: how clear it is that the words say this
found_by I! | How many independent readers found it
note T | Note
batch T! >batches.batch | Batch
@basis_readings | Which mentions of a group were read to find on what basis it is defined, and what the reading gave, also when the words do not say. One row for each mention. It is the total against which group_bases can be counted: a mention without a row here has not been read for this. |
claim_id T >claims.id | The claim in which the group is named
event_id T >events.id | The event in which it is named, such as a law
argument_id T >arguments.id | The argument in which it is named
source_id T! >sources.id | The document
group_code T >groups.code | The group, by our code
group_named T | The name that the speaker uses, as written
result T! #basis_reading | said, silent or unclear
words_seen T! #words_seen | How much was read to say so
same_words_as T >claims.id | Another claim resting on the same words, where the rows of group_bases stand. Several people named in one line share one ground: count it once
found_by I! | How many independent readers read it
note T | Note
batch T! >batches.batch | Batch
@group_consequences | What a speaker says must follow, or orders, because somebody is called by the name of a group. It is the second half of group_bases: basis to name, and name to consequence. No row means that nobody noted one, not that there was none. | pk id
id T! | Identifier GC-…
claim_id T >claims.id | The claim in which it is said
event_id T >events.id | The event in which it is said, such as a law
argument_id T >arguments.id | The argument in which it is said
source_id T! >sources.id | The document
page T | Where in the document
group_code T >groups.code | The group, by our code. Empty if our list has none, or if a joined name ("xitano e bagabundo") takes two
group_named T | The name that the speaker uses, as written
domain T #domain | What part of life it touches. Empty if the words do not say: "castigado"
direction T! #direction | Whether the consequence itself is for worse or for better, also when it is contested or undone
words T! | The exact words
told T! #basis_told | Whether the words tie it to the name, or a reader does
stance T! #consequence_stance | Asserted, contested or undone
even_if B! | 1 if the name is granted only for the sake of argument. Never an admission
undoes_id T >group_consequences.id | The consequence that this one takes back
basis_words T | The words of the ground to which the document itself ties it, if it does
speaker T! #speaker | Who says it here
speaker_name T | Name or description of whoever says it
act_by T | Who did the act, when the speaker only tells it
only_known_from_this_side B! | 1 if we know it only through a party with an interest in it
sure I! | 1 to 3: how clear it is that the words say this
found_by I! | How many independent readers found it
note T | Note
batch T! >batches.batch | Batch
@group_attributes | A trait or a deed that a speaker ties to those who bear the name of a group: that they steal, that they are clean, that they dance. It is neither what makes somebody one of them (group_bases) nor what should be done with them (group_consequences). To deny a trait is not to deny the name. |
claim_id T >claims.id | The claim in which it is said
event_id T >events.id | The event in which it is said, such as a law
argument_id T >arguments.id | The argument in which it is said
source_id T! >sources.id | The document
page T | Where in the document
group_code T >groups.code | The group, by our code. Empty if our list has none
group_named T | The name that the speaker uses, as written. Empty if they use none
what_es T! | The trait, in a few plain words, in Spanish. Ours
what_en T! | The same, in English
words T! | The exact words
told T! #basis_told | Whether the words tie it to the name, or a reader does
stance T! #attribute_stance | What the speaker does with it: affirms, denies, mocks or reports it
of_whom T #attribute_of | Of the whole group, not of all, or only of these people. Always there when it is denied
speaker T! #speaker | Who says it
speaker_name T | Name or description of whoever says it
sure I! | 1 to 3: how clear it is that the words say this
found_by I! | How many independent readers found it
note T | Note
batch T! >batches.batch | Batch
@rules_invoked | A rule that somebody leans on in a document: a law, a privilege, a statute, a custom. What it orders is told as the one who invokes it tells it. That somebody invokes a rule does not show that it existed, that it said so, or that it was obeyed. |
claim_id T >claims.id | The claim in which it is invoked
event_id T >events.id | The event in which it is invoked, if it is not in a claim
source_id T! >sources.id | The document in which it is invoked
page T | Where in the document
rule T! | Which rule: kind, who gave it, date, as far as the document says
rule_event_id T >events.id | The rule itself, if it is one of our events
rule_source_id T >sources.id | The document or edition of the rule itself, if we have it
given_as T! #rule_given | How the document gives it: copied, summarised, only named
rule_read T! #rule_read | Whether we have read the rule itself
words T | What it orders, in the words of the document that invokes it
our_words T | What it orders, in our words
invoked_by T! #speaker | Who invokes it
invoked_by_name T | Name or description of whoever invokes it
only_known_from_this_side B! | 1 if we know the rule only because this party, with an interest in the case, cites it
note T | Note
batch T! >batches.batch | Batch
@passages | Words copied from a document of any kind, from a lawsuit to a novel, and nothing else. If edition_id is filled, they are the words of a work, and no claim may rest on them if the work presents itself as invented: no summary, no score, no judgement. Never changed. A better reading is another passage; one that turns out to hold words of ours is withdrawn, with a reason, to the table withdrawn. | pk id
id T! | Identifier T-…; depends on the source and the words, so any change of a letter would give another
source_id T! >sources.id | The document the words belong to
read_in_source_id T >sources.id | The edition, study, catalogue or later file where we read them, if it was not the document itself
text T! | The words, exactly as the reader wrote them down, with the reader's signs
languages J | Languages (ISO codes); empty = not recorded
words_by T! #words_by | Whose words they are
words_by_basis T! #decided_how | Whether a rule or a reader decided whose words they are
read_from T #read_from | What was looked at to read them
report T | Report in which the reading was first written down
report_hash T | Frozen copy of that report in data/frozen-reports/. Empty for the words of a work, whose report is in contributions/
recorded_on T | Date on which it entered this table
edition_id T >work_editions.id | For the words of a novel, a play, a song and the like: the copy of the work that they belong to. Empty for any other document
file_order I | Order in the file it came in, for the words of a work
@passage_locations | Where in the document the words stand. The same words on two folios have two rows. Rows are only added. |
passage_id T! >passages.id | Passage
page T | Place as cited by the reader
folio T | Folio or page, taken from it
image_from I | First image, taken from it
image_to I | Last image
position T #position | Where on the page: body, margin…
hand T | A different hand, as described by the reader
image_hash T | Fingerprint of the image, to find it again
transcription_rules J! #transcription_rule | How the words were copied, and what [...] stands for
reader T #reader | What kind of reader wrote them down
read_on T | Date of the reading, if recorded
added_on T | Date on which this row was added
@passage_checks | Each time a passage was read again AND the two readings were compared. Rows are only added. | 
passage_id T! >passages.id | First reading
second_passage_id T >passages.id | Second reading, if it differs
blind B | 1 if the second reader did not see the first reading
result T! #check_result | Outcome
differing_words T | Where the readings differ, and how
preferred_passage_id T >passages.id | Reading preferred after comparing
reason T | Why
reader T! #reader | Kind of reader
checked_on T | Date
@readings | Which images of a source were read, which were not, and what was not found there. With this, a silence can count. | 
source_id T! >sources.id | Source
images_read T | Images, folios or pages read
images_not_read T | Those left unread
not_found T | What was looked for and does not appear
copied T #extent_copied | How much of the document we copied. It is not text_state, which only says whether the public copy shows the words. Empty = nobody noted it
not_copied T | Which part was not copied, and what it holds
reader T #reader | Kind of reader
read_on T | Date
report T | Report
batch T >batches.batch | Batch
@passage_links | Which passage each statement rests on. The link is our judgement; the passage is not. | 
passage_id T! >passages.id | Passage
claim_id T >claims.id | Claim that rests on it
event_id T >events.id | Event that rests on it, if it is not a claim
impact B! | 1 if it supports an impact of the event
relation T! #relation | Supports or contradicts
words T | The part of the passage that matters here
words_en T | English translation of that part, ours
page T | Page as cited with the claim
names_person T #names_person | Whether those words name the person the claim is about: in_words, in_passage (they do not, but the rest of the passage does) or not_named (the name stands elsewhere in the document, or only in our report). Worked out by a program from the names we know, so an odd spelling can pass for not_named. Empty if the claim is not about a person. It is no judgement on the claim
decided_by T! #decided_how | rule: a program matched the quotation of the claim; reader: somebody made the link
reason T | Why, if a reader made it
@unverified_quotes | Text that a batch offered as a quotation and that could not be confirmed as the words of a source. Not evidence until a reader confirms it. | 
claim_id T >claims.id | Claim
event_id T >events.id | Event
source_id T! >sources.id | Source it is attributed to
page T | Page
text T! | The text
why T! #unverified | Why it was not accepted
@support_gaps | Why a statement has no words that support it, for those that somebody sorted when the search for pages stopped (28 December 2026). A claim without a row here is not thereby supported: look for a passage_links row with relation supports. | pk claim_id
claim_id T! >claims.id | Claim, always one that stands
code T! #support_gap | Why. When a passage that supports the claim is linked, its row leaves, except page_says_otherwise, which only a reader closes. own_deduction is given only where evidence is inferred
decided_by T! #decided_how | reader: the reason was read line by line; rule: a program sorted it from the reports, checked only on samples, so some rows can be under the wrong code
report T | Folder in contributions/ whose report.md tells more, where there is one
@withdrawn | Everything taken out, with the reason. The identifiers stay here for ever, so that nothing disappears in silence. | pk id
id T! | Identifier of what was withdrawn: H-, P-, E-, C-, F- or T-, or the two letters of a reading (SC-, PG-, VO- and the like)
kind T! | claim, person, event, collective, source, passage, or reading (a row that says how a text or a work was read, such as the group under which a phrase was put)
code T #withdrawal | Kind of reason, for passages
reason T! | Why
text T | The words, for passages
by_decision T | Decision that withdrew it
withdrawn_on T | Date
@claim_trades | Trades that can be counted. The wording of the source stays in claims.value; this is our sorting of it, and one wording can give several. A trade with no row here is one that no rule knows: it is not "no trade". | pk claim_id,code
claim_id T! >claims.id | Claim of predicate occupation
code T! #trade | Kind of trade, ours
basis T! #trade_basis | Who sorted it
@translations | English for the free Spanish texts of the tables, by the Spanish text itself, so that it serves wherever that text stands. What is not here has not been translated: show the Spanish, marked as Spanish. Titles and summaries have their own columns _en, which win. | pk text_es,kind
text_es T! | Text in Spanish, exactly as in the table
text_en T! | English
status T! #text_status | Who has read it
kind T! #translation_kind | Whose words the first column holds: ours, or those of a document, which may be in another language than Spanish. Join by the text and by kind, because the same word may be ours in one place and of a document in another
@groups | Names that sources apply to people. A name applied, never an essence. | pk code
code T! | Code. Its first part is in the list group_axis
name_en T! | Label in English
name_es T! | Label in Spanish
definition_en T | Definition in English
definition_es T | Definition in Spanish
not_included_en T | What it does not mean, in English
not_included_es T | What it does not mean, in Spanish
who_uses_the_word_en T | Who uses the word in what we have read, in English
who_uses_the_word_es T | The same in Spanish
reviewed B! | 1 if a person has reviewed the definition; 0 if only an AI model wrote it
@vocabulary | Every controlled code used in the tables, with its label in both languages. | pk vocabulary,code
vocabulary T! | Name of the list
code T! | Code
label_en T! | Label in English
label_es T! | Label in Spanish
definition_en T | Definition, where the label is not enough
family T | The wider heading under which a list shows this code: a code of the list named <vocabulary>_family. Empty if the list has no families
@places | Places, located. All coordinates come from the memory of an AI model unless checked = 1. | pk id
id T! | Identifier L-…
name T! | Name today
name_en T | The usual name of today in English, if it is another. Empty: the same as name
type T #place_type | Kind
province T | Province
province_en T | The same in English, if it is another
region T | Region
region_en T | The same in English, if it is another
country T | Country
country_en T | The same in English, if it is another
lat R | Latitude
lon R | Longitude
radius_km R | How far the point may be from the truth, or from the edge of a large place
checked B | 1 if checked against a gazetteer
note T | Note
@place_wordings | Each name of a place used in the claims, and where it was located, unless a claim says otherwise in place_readings. |
wording T! | As entered
n I! | Times used
place_id T >places.id | Place
confidence R | 0 to 100; empty = no doubt was recorded
reason T | Why it could not be located, or why there is doubt
@place_names | The names that a place has had, each with the document that gives it and the date. The name of today is in places. | pk id
id T! | Identifier PN-…
place_id T >places.id | Place. Empty if it is not located yet
place_text T! | The place, as entered
name T! | The name, letter by letter as the source gives it
language T | Language of the name (ISO 639-3)
kind T! #place_name_kind | What kind of name it is
date_text T | When it was used, as entered. 1512 = it is found in 1512, and says nothing of the years around it
date_from D | Earliest date
date_to D | Latest date
date_kind T #date_kind | What a range means
date_end T | End, as entered
date_end_to D | Latest end
source_id T! >sources.id | Who says so
page T | Where in the source
words T | The words of the source
note T | Note
batch T! >batches.batch | Batch
@place_relations | What a place was part of, who ruled it, and which court or bishopric it belonged to, each with its source and its dates. province, region and country in the table places are those of today: these are those of the time. | pk id
id T! | Identifier PR-…
place_id T >places.id | Place. Empty if it is not located yet
place_text T! | The place, as entered
relation T! #place_relation | What it is to the other
other_place_id T >places.id | The larger territory, the earlier site, the other place
other_text T | The other place, as entered
collective_id T >actors.id | Or the court, lord, chapter or other body
date_text T | When it was so, as entered. 1659-11-07.. = from that day on; 1512 = it was so in 1512, and nothing more
date_from D | Earliest date
date_to D | Latest date. Empty with a date_from = nothing here says when it ended
date_kind T #date_kind | What a range means
date_end T | End, as entered
date_end_to D | Latest end
event_id T >events.id | The event that brought it about: a treaty, a sale, a division
source_id T! >sources.id | Who says so
page T | Where in the source
words T | The words of the source
our_words T | What the source says, in our words, if they cannot be copied
sure I! | 3 the source says it outright, 2 it follows from what it says, 1 doubtful
note T | Note
batch T! >batches.batch | Batch
@institution_relations | Whom an institution answered to, where its appeals went, what it was a section of, where it sat, over what territory and in what matters it could act. Each with its source and its dates. | pk id
id T! | Identifier IR-…
institution_id T! >actors.id | The institution
relation T! #institution_relation | What it is to the other
other_id T >actors.id | The other institution
place_id T >places.id | The town of its seat, or its territory
place_text T | The place, as entered
matter T | The matters or persons it could act on
date_text T | When it was so, as entered
date_from D | Earliest date
date_to D | Latest date
date_kind T #date_kind | What a range means
date_end T | End, as entered
date_end_to D | Latest end
event_id T >events.id | The event that brought it about
source_id T! >sources.id | Who says so
page T | Where in the source
words T | The words of the source
our_words T | What the source says, in our words
sure I! | 3 the source says it outright, 2 it follows from what it says, 1 doubtful
note T | Note
batch T! >batches.batch | Batch
@institution_powers | What an institution could do to somebody, claimed that it could, or was told that it could not, each with its source. It is not a list of what it did: that is in v_institution_effects. | pk id
id T! | Identifier IP-…
institution_id T! >actors.id | The institution
power T! #power | What it could do
stance T! #power_stance | Whether it has it, claims it or is denied it
over_whom T | To whom
limits T | With what limit
date_text T | When, as entered
date_from D | Earliest date
date_to D | Latest date
date_kind T #date_kind | What a range means
date_end T | End, as entered
date_end_to D | Latest end
rule_event_id T >events.id | The rule that it rests on
source_id T! >sources.id | Who says so
page T | Where in the source
words T | The words of the source
our_words T | What the source says, in our words
sure I! | 3 the source says it outright, 2 it follows, 1 doubtful
note T | Note
batch T! >batches.batch | Batch
@institution_acts | Which institution, through which office and which person, did what in an event or a claim. basis says how we know that it was that body: its words, the case, only the town, or a guess from the shelfmark. | pk id
id T! | Identifier IA-…
claim_id T >claims.id | The claim it is about
event_id T >events.id | Or the event
institution_id T >actors.id | The institution. Empty if only its officer is named
body_named T | The body, as the source writes it
office T | The office of whoever acted, as written: juez de instrucción interino
person_id T >actors.id | Whoever acted for it, if in persons
person_named T | Or the name, as written
role T! #institution_role | What it did
basis T! #act_basis | How we know that it was this body
source_id T! >sources.id | Source
page T | Where in the source
words T | The words of the source
our_words T | What the source says, in our words
sure I! | 3 the source says it outright, 2 it follows, 1 doubtful
note T | Note
batch T! >batches.batch | Batch
@institution_mentions | Where our records already named an institution in words or by its identifier: the speaker of a claim, who decided, who caused an effect. The program writes it, by comparing those words with institution_names, letter by letter without accents. | pk field,record_id,institution_id
institution_id T! >actors.id | The institution
field T! #mention_field | In which field
record_id T! | The claim, or the effect (event_impacts)
words T | The words that named it. Empty if it was the identifier
@page_numbers | What each page number counts: the page printed on the paper, the order of the page inside the file, an image, a leaf. The program works it out for every page of every document that any table names, and joins it by source_id and page. It changes no page and nobody enters it. | pk source_id,page
source_id T! >sources.id | The document
page T! | The page, as it is written in the other tables
counts T! #page_counts | What the number counts
how T #page_how | How we know. Empty if we do not
printed I | The number printed on the paper, if it is known. The first one if the page names several
in_file I | The order of that page inside the file, counting from 1, to open it there: the link of the document, and #page= with this number
@source_makers | Which institution made a document, asked for it, published it or keeps it. It is not who speaks in it: the writ of a court carries the words of both sides. | -
source_id T! >sources.id | The document
institution_id T >actors.id | The institution
kind T #institution_kind | Only its kind, if we do not know which one
role T! #maker_role | What it had to do with the document
basis T! #act_basis | How we know
words T | The words that say it
sure I! | 3 the document says it, 2 it follows, 1 doubtful
note T | Note
batch T! >batches.batch | Batch
@corrections | Errors found and corrected, with their cause. |
about T! | What it corrects: a person, event, collective, source (F-) or claim (H-)
what T | What was wrong
before T | Before
after T | After
cause T! #correction_cause | Cause
reason T | Reason
file T | File corrected
corrected_on T | Date
batch T | Batch
@novelty | How new a finding seems, and how far we searched. |
about T! >entities.id | Person, event or collective
probability R | 0 to 100 that nobody has published it
scope T | What is new
note T | Note
published_in T | Where it was already published
batch T! >batches.batch | Batch
@discarded | Findings considered and dropped. |
what T! | What
reason T | Why
batch T! >batches.batch | Batch
@searches | Searches made, also those that found nothing, and how much was read. Without them a blank area looks like an absence, and a wave of reading looks like a wave of persecution. | pk id
id T! | Identifier
question T! | What was sought
where_searched T | Where
series T | The series read, if it was one: Gaceta de Madrid
territory J | Places it covers, by name; empty = not recorded
date_from D | First date covered
date_to D | Last date covered
route T | How
terms J | Words searched
units_total I | Units in that series and period (issues, files, folios); empty = unknown
units_read I | Units read; empty = unknown
units_with_findings I | Units in which something was found; empty = unknown
chosen_by T #chosen_by | How what was looked at was chosen: by a word, in order, at random, because something pointed there. Empty = nobody has said yet; not_known = asked, and nobody noted it
unit T | What one unit is in the three counts: an issue, an image, a file
count_note T | What is not known of the counts, and why
status T #search_status | How it ended
limits T | Limits of the search
groups J | Group codes
report T | Report
@samples | Lists of documents from which some were drawn by lot. Only what was drawn by lot, and read in the order of the draw, lets us say how common something was in the whole list. | pk id
id T! | Identifier SA-…
batch T! | File it came in
name_en T! | Name, in English
name_es T! | The same, in Spanish
unit_en T! | What one unit is: a file of a trial, which may try several people, and not a person
population I! | How many units the list had when the lots were drawn
size I! | How many places were drawn
list_en T! | Which list it is
list_url T! | Link to it
list_taken_on D! | When it was copied
left_out_en T | What was taken out of the list before, and why
rule_en T! | The rule, written before the draw
rule_es T! | The same, in Spanish
seed T! | What makes the draw repeatable
drawn_on D! | When it was drawn
limits_en T! | What the sample cannot show
limits_es T! | The same, in Spanish
@sample_places | Every place of a sample, in the order of the draw, with the document that fills it. A share is counted on the places, from the first one on and with no gap: v_samples says how far that goes. A stand-in keeps the classes in proportion and nothing else. | pk id
id T! | Identifier SP-…
batch T! | File it came in
sample_id T! >samples.id | The sample
position I! | Place in the order of the draw
how T! #sample_how | Whether the file drawn is read, another stands in for it, or nothing does
classes J! | What the file drawn is by the list, with the names that the sample uses: {"offence": "Bigamy", "period": "1551-1600"}. It is the sorting of the archive, and not ours
drawn_ref T! | Number that the archive gives to the file drawn
drawn_shelfmark T | Its shelfmark
drawn_title T | Its title, as the archive writes it
drawn_dates T | Its dates, as the archive writes them. Empty = none
read_ref T | Number of the file to read. Empty if the place is empty
read_shelfmark T | Its shelfmark
read_title T | Its title
read_dates T | Its dates
why_empty_en T | Why nothing can be read for this place
source_id T >sources.id | Our document, once it is here. The program finds it by read_ref. To be here is not to be read: v_sample_places says whether we hold words of it
@leads | Seen only in a search engine's results or named without a source. Not data: something to open and check. | 
what T! | What is said
groups J | Group codes it may concern
date_text T | Date, as entered
place T | Place
seen_in T! | Where it was seen
cited_work T | Work or shelfmark it points to
note T | Note
batch T! >batches.batch | Batch
@argument_texts | One occasion on which somebody gives reasons: a claim, an answer, a ruling, a petition. docs/ARGUMENTS.md explains how the four tables of arguments are made and what they cannot show. | pk id
id T! | Identifier AT-…
batch T! | File it came in
position I! | Order in the file: the order in which the document gives them
source_id T! >sources.id | The document
images J! | The images of the document where the text is
speaker_label T! | Who speaks, as a name or a description
speaker_persons J | Identifiers of the speakers who have a record
composed_by T! #composed_by | Who chose the words
reaches_us T! #reaches_us | Whether the text itself is there, or somebody else reports it
kind T! #argument_text_kind | Kind of text
for_whom T | On whose behalf
to_whom T | To whom
date_text T | When, as we write it
date_from D | Earliest date
date_to D | Latest date
place T | Where, in words
place_id T >places.id | Where, if the place is in our list
answers J | Identifiers of the texts that it replies to or decides on
reasons T #reasons_given | Only for decisions read whole: whether they give reasons. Nobody guesses a reason that is not given
discourse T #discourse | In what setting the words were used: not the trade of the speaker, nor the kind of book where we read them. Empty until somebody has read the text for it
discourse_sure I | How clear the setting is, 1 to 3
discourse_why_es T | Why this setting, in Spanish
discourse_why_en T | The same, in English
asks_es T | What the speaker wants, in Spanish
asks_en T | The same, in English
note_es T | Note, in Spanish
note_en T | Its English translation
@arguments | One reason, claim, denial, request or order that turns on somebody belonging to a group, with the exact words. It is always somebody's, and never a fact about a person or a group. It gives nobody a name, and their number measures nothing. | pk id
id T! | Identifier AG-…
batch T! | File it came in
position I! | Order in the file: the order in which the document gives them
text_id T! >argument_texts.id | The occasion on which it was said
source_id T! >sources.id | The document
image I! | The image of the document
words T! | The exact words, letter by letter
gist_es T! | A paraphrase in one plain sentence. It only helps to read the words
gist_en T | The same, in English
group_named T | The name that the text uses for the group, as it writes it. Empty if it names none
kind T! #argument_kind | What the reason rests on
side T! #argument_side | For or against those to whom the name is applied, in this dispute
act T! #argument_act | What the speaker does with it
even_if B! | 1 if it is said only for the sake of argument ("even if he were a gitano"). Never an admission
sure I! | 1 to 3: how clear it is that the words say this
found_by I! | How many independent readers found it, 1 or 2
differences T | Where two readers did not agree, both answers
note_es T | Note, in Spanish
@argument_links | Which argument answers, settles or repeats which other. | pk id
id T! | Identifier AL-…
batch T! | File it came in
from_id T! >arguments.id | The later argument
to_id T! >arguments.id | The argument that it answers, decides on or takes up
kind T! #argument_link_kind | What it does with the other
basis T! #argument_link_basis | Whether the document itself ties them, or a reader did
found_by I! | How many independent readers found it, 1 or 2
note_es T | Note, in Spanish
@argument_readings | What an argument does, and not only what it says. A proposal of a reader, with what speaks against it. Only a person can accept it. | pk id
id T! | Identifier AR-…
batch T! | File it came in
argument_ids J! | The arguments that it rests on
level T! #reading_level | What the reading can lean on
does_es T! | What it does, in Spanish
does_en T | The same, in English
against_es T! | What speaks against the reading
against_en T | The same, in English
would_disprove_es T! | What would show that it is wrong
would_disprove_en T | The same, in English
reader T! | Who proposes it
read_on D! | When
state T! #reading_state | Whether a person has accepted it
checked_by T | The person who accepted or rejected it
checked_on D | When
@works | Novels, tales, plays, songs and the like that speak of a group. A work shows what was written, and not what happened. The book that carries it is one of the documents (sources), and its words are among the passages. Its characters and scenes are not persons or events of the database, and no figure or network may mix them. | pk id
id T! | Identifier WK-…
batch T! | File it came in
position I! | Order in the file
title T! | Title
part_of T | The book it belongs to
author T! | Author, as we write the name
form T! #work_form | Kind of work
language T! | Language
written T | When it was written, as we write the date
first_printed T | When it was first printed
dates_note_es T | Note about the dates, in Spanish
truth T! #work_truth | Whether the work presents what it tells as invented or as true
discourse T! #discourse | In what setting the words were used
read T! #work_read | How much of it was read
read_note_es T! | Exactly what was read, in Spanish
groups J #group | Groups that the work speaks of
summary_es T! | Summary, in Spanish. Ours
summary_en T! | The same, in English
refers_to J | Records of the database that the work is about, each with its reason: {id, why_es}
@work_editions | The copy of a work that was opened: which document carries which work. A book with three plays has three rows with one source_id, and a work read in two books has two rows. | pk id
id T! | Identifier WE-…
batch T! | File it came in
position I! | Order in the file
work_id T! >works.id | The work
title T! | Title of the book, as printed
place T! | Place of printing
printer T! | Printer or publisher
year T! | Year printed on it
edition_kind T! #edition_kind | First, later, collected, facsimile, modern
url T! | Link that opens it
page_images_es T! | How a page is found among the images, in Spanish
opened_on D! | When it was opened
read_from T! #work_read_from | Image, or text read by a machine
reuse T! | Whether its text may be copied
holder T | Who keeps the copy
source_id T! >sources.id | The document: the book, among all the others
note_es T | Note, in Spanish
@characters | Those who appear in a work. Never persons of the database. | pk id
id T! | Identifier CH-…
batch T! | File it came in
position I! | Order in the file
work_id T! >works.id | The work
name T! | Name as the work gives it, or a description
other_names J | Other names in the work
kind T! #character_kind | Invented, or a real person put into a fiction
sex T! #character_sex | As the work presents them
age T | Age, in the words of the work
groups J | The groups that the work gives them: {code, word, said_by, passage_id}
summary_es T! | Who they are in the work, in Spanish. Ours
summary_en T! | The same, in English
pages T! | Where they appear
turns_out_es T | What the work reveals at the end, in Spanish
turns_out_en T | The same, in English
real_actor_id T >actors.id | The person or the one particular collective of the database that they are taken from. Only a pointer: what the work tells never enters that record, and a pointer to a collective says nothing about any of its members. A whole people is not a collective: it goes in groups
real_person_id T >actors.id | The same if it is a person; empty for a collective
real_person_basis_es T | Who makes the identification, and how sure it is
@episodes | What happens in a work, in order. Never events of the database. | pk id
id T! | Identifier EP-…
batch T! | File it came in
position I! | Order in the file
work_id T! >works.id | The work
story_order I! | Order in the story
title_es T! | Title, in Spanish. Ours
title_en T! | The same, in English
what_es T! | What happens, in Spanish. Ours
what_en T! | The same, in English
by_ids J | Characters who do it
to_ids J | Characters to whom it is done
acts J #mechanism | What kind of act, with the codes used for real events, so that both can be compared and never added
place T! | Place, as the work gives it
place_kind T! #work_place_kind | Whether the place exists
place_role T! #work_place_role | Whether the scene happens there or is only told
place_id T >places.id | The place in our list, only if it is real. For a map of its own
story_time T | Time inside the story. Never a date of history
pages T! | Where in the edition
passage_ids J | Passages that tell it
@portrayals | One thing that a work says about somebody because of the group, or about the group, with the exact words and whoever says them. | pk id
id T! | Identifier PO-…
batch T! | File it came in
position I! | Order in the file
work_id T! >works.id | The work
passage_id T! >passages.id | Where the words stand
words T! | The exact words
voice_in_work T! #voice_in_work | Author, narrator or character: three different voices
speaker_id T >characters.id | The character who speaks
speaker_es T | Who speaks, if they have no record
about_ids J | Characters of whom it is said
groups J #group | Groups of whom it is said
group_named T | The name used, as written. Empty if none is there
race_word T | The word raza or its forms, as written. Empty if it is not there
name_use T! #name_use | What the speaker does with the name
attributes J | What is tied to the name: what_es, what_en, words, stance (attribute_stance), of_whom (attribute_of), note_es
bases J | On what basis these words define the group: basis (grounds), words, told (basis_told), use (basis_use), sure, note_es
gist_es T! | One plain sentence, in Spanish. Ours
gist_en T! | The same, in English
sure I! | 1 to 3: how clear it is that the words say this
found_by I! | How many independent readers found it, 1 or 2
note_es T | Note, in Spanish
@saying_texts | A text that a reader has broken down into who says what: one or more passages read together. docs/SAYINGS.md explains these tables. Nothing here is a claim of the database, and no count of claims, people or events may read it: it is another reading of words that are already there. | pk id
id T! | Identifier ST-…
batch T! | File it came in
position I! | Order in the file
source_id T! >sources.id | The document, of any kind. For a literary work, the book that carries it
edition_id T >work_editions.id | The copy of a literary work. Empty for any other document: this, and not source_id, tells them apart
passage_ids J | Passages of the document, in order
work_passage_ids J | Passages of the edition, in order
readers I! | How many readers broke it down separately before it was agreed
reader T! | Who signs the agreed reading
read_on D! | When
note_en T | What was hard, what is left out, and what was decided by whom
@sayings | Somebody says something to somebody. A new saying begins when the voice, the listener or the force changes. | pk id
id T! | Identifier SY-…
text_id T! >saying_texts.id | The text
position I! | Order in the text
inside_id T >sayings.id | The saying that tells this one. Empty only for the outermost voice, and each text has one
words T | Exact words that open it. Empty if the voice shows only in the heading of the document
force T! #saying_force | What the speaker does by saying it
obtained T #obtained | How these words were got from the speaker. On the main saying only
grammatical_voice T #grammatical_voice | Who says I or we. On the outermost saying only
answers_id T >sayings.id | The question, or the words, that this saying answers. Empty if it answers nothing, or if what it answers is not in the text
@saying_roles | Who takes part in a saying, and how. | pk saying_id,role,position
saying_id T! >sayings.id | The saying
role T! #saying_role | What they do in it
position I! | Order among those with the same role
who T! | As the reader names them, in English, with the names as written
who_id T | A person, a collective or an event of the database, or a character of a work (CH-…), who is nobody real
who_group T >groups.code | The group, if the words speak of it as a whole
@statements | One thing that can be said, apart from who says it and from whether they say yes or no. Two sayings about the same thing meet here. The main denial is never here: it is the stance. A statement is not true because it is in this table. | pk id
id T! | Identifier SM-…, made from what it says: equal parts give one statement. Each belongs to its document or edition, unless it speaks of somebody identified and says something that can be compared: only those can be shared by several documents
scope T | The document or edition that it belongs to. Empty if it can be shared
subject T | Of whom or what, in English. Names, and words that class people, as written
subject_ids J | Persons, collectives or events of the database, or characters (CH-…)
subject_group T >groups.code | The group that the words name as a whole. It puts nobody in it
subject_statement_id T >statements.id | If the subject is another statement
relation T! | The verb or the tie. In a link, a code of statement_link
object T | What is said, or the other end of the tie
object_ids J | As subject_ids
object_group T >groups.code | As subject_group
object_statement_id T >statements.id | If the object is another statement: she said that…
kind T! #statement_kind | What kind of thing is said. DOES is acts, undergoes or becomes. IS is called, tied or like
holds T #holds | How long or how firmly the words say that it holds. Empty in a link
norm T #norm | Only if the text tells of a rule, a permission, a power or a capacity. Empty in a link
amount T | How many of the subject: a code of statement_amount, or a number. Empty in a link
pieces J | When, where, how, with what, for what, except
ideas J #idea | Ideas that it uses, such as thief or poor. The word as written is in idea_words
from_id T >statements.id | A link: its first end. Empty if the text asks for it
from_denied B | A link: 1 if the first end is taken as denied
to_id T >statements.id | A link: its second end. Empty if the text asks for it
to_denied B | A link: 1 if the second end is taken as denied
@stances | What a saying does with a statement: affirms it, denies it, puts it in an "if", orders it… One statement may have many, from different voices. Different voices that disagree both stay. | pk id
id T! | Identifier SC-…
text_id T! >saying_texts.id | The text
position I! | Order in the text
saying_id T! >sayings.id | Who says it, and to whom
statement_id T! >statements.id | What is said
stance T! #statement_stance | Yes, no, inside an if, asked, left open, or let it be so. calls_for and forbids direct somebody: they are not truth values
words T! | The exact words. They stand letter by letter in one of the passages
claim_id T >claims.id | The claim of the database that rests on the same words and says the same, if somebody has compared them. The two are one thing said once: never add them
@stance_records | What another table of the database already keeps of a stance: an argument, a passage of a literary work, or the event that it tells. Nothing is said twice: it is one thing, kept twice. | pk stance_id,record_id,how
stance_id T! >stances.id | The stance
record_id T! | Identifier of the other record: AG-… (arguments), PO-… (portrayals) or E-… (events)
how T! #stance_record_how | same: the two rest on the same words, so never add them. tells: this voice tells that event, and other voices may tell it otherwise
text_id T! >saying_texts.id | The text
@stance_markers | A word such as "it seems" that weakens or strengthens a stance. | pk id,stance_id
id T! | Identifier SK-…: one word that reaches several stances has several rows
text_id T! >saying_texts.id | The text
words T! | The word, exact
effect T! #marker_effect | What it does
stance_id T! >stances.id | The stance that it touches
reach T! #marker_reach | Whether it surely touches it
@idea_words | The word with which a text says an idea, as written. | pk text_id,statement_id,idea,word
text_id T! >saying_texts.id | The text
statement_id T! >statements.id | The statement
idea T! #idea | The idea
word T! | The word, as written
against B! | 1 if whoever denies the statement says the idea by it: «no tuue dineros», which denies that somebody had money, under poor. Usually the statement is the contrary of the idea
@trait_ideas | The idea under which a reader puts a trait that another table keeps (group_attributes, or the attributes of portrayals), so that it can be set beside the words of the texts broken down. The trait stays where it is. | pk record_id,words,idea
record_id T! | The claim, event, argument or portrayal that keeps the trait
words T | The exact words of the trait, as kept there. Together with record_id they say which trait
idea T! #idea | The idea. Ours
against B! | 1 if the trait says the contrary of the idea: "they do not live cleanly", under honest
reader T! | Who chose the idea
read_on D! | When
batch T! | File it came in
@interpretations | What a reader infers and the words do not say: irony, what is hinted at, how somebody answers a rule. It is signed, it is never a stance, and another reader may say the opposite in another row. | pk id
id T! | Identifier SI-…
text_id T! >saying_texts.id | The text
position I! | Order in the text
about_id T! | The saying, statement or stance that it speaks of
says_en T! | What the reader thinks
why_en T! | What in the words leads to it
sure I! | 1 a guess, 2 likely, 3 almost sure
rule_en T | If it says how somebody answers a rule: which rule
response T #rule_response | How they answer it. It belongs to these words and never to the person
accepts_how J #rule_accepts | Only if response is accepts: in what way they leave the rule standing. One answer can do two of them. Empty if nobody has looked
words T | The exact words that show the answer
reader T! | Who infers it
read_on D! | When
state T! #reading_state | Whether a person has accepted it
checked_by T | The person who accepted or rejected it
checked_on D | When
@question_replies | How a question was met. One row for each question and each answer to it. A silence has a question and no answer, so it can be found here and nowhere else. A question without a row has not been looked at: it says nothing about the reply. | pk id
id T! | Identifier SQ-…
text_id T! >saying_texts.id | The text
position I! | Order in the text
question_id T >sayings.id | The question, or the words with which somebody is pressed to speak. Empty if the document tells how a question was met and never writes the question: then asked_en says what was asked
asked_en T | What was asked, in English and as far as the words show. Never empty if question_id is
asker T | Who asked, if the text says so. Only if question_id is empty: otherwise the roles of the question say it
asked T | Who was asked. As asker, and never empty if question_id is
asked_who_id T | The person or collective of the database who was asked, or a character of a work (CH-…). As asker
answer_id T >sayings.id | The saying that answers it. Empty if no words of an answer are in the text
met T! #question_met | How it was met, about the main thing asked
told_by T! #met_told_by | Whether the text says how it was met, or only the reader sees it
words T | The exact words that say how it was met. Never empty if told_by is text
reader T! | Who judges it
read_on D! | When
note_en T | Any doubt, and what the judge made of the reply
@voices | A name in both languages for each voice in the network of words, and where it stands: whether it is one of those whom the document sets apart, somebody who speaks for them, or somebody else. It belongs to one speaker in one document or work. The name as the reader or the document has it stays in its own table. Nothing here puts anybody in a group. | pk id
id T! | Identifier VO-…
source_id T >sources.id | The document. Empty for a literary work
work_id T >works.id | The literary work. Empty for a document
speaker T! | Who speaks, letter by letter as v_words_said has it
name_es T! | The name to show, in Spanish
name_en T! | The same, in English
stands T! #voice_stands | Where the voice stands with respect to those whom the document or the work sets apart
year I | The year of the words, if it is known. Empty for a literary work
through_es T | Whose text carries these words to us, if it is not their own: a royal writ that copies the lawsuit. In Spanish
through_en T | The same, in English
why_en T | Why it stands there, if it is not plain
reader T! | Who judges it
read_on D! | When
batch T! | File it came in
@voice_sides | On which side a voice stands for one of the groups that it speaks of, when a reader has judged it for that group. voices.stands is one value for the whole document, and one voice may be an own voice for one group and somebody else for another: Christian captives who speak of Muslims. Without a row, nobody has judged that group apart, and voices.stands is all that there is. It says who speaks and puts nobody in a group. | pk voice_id,group_code
voice_id T! >voices.id | The voice
group_code T! >groups.code | The group of which it speaks
stands T! #voice_stands | Where it stands with respect to that group
why_en T! | Why
reader T! | Who judges it
read_on D! | When
batch T! | File it came in
@voice_people | Who a voice is, among the persons, the bodies and the characters that have a record. What is true of somebody (sex, living, rank) is kept once, on that record, and all the voices joined to it share it: «Daniel» and «Daniel Morton» are two voices and one character. Without a row, nobody has joined the voice, or it is nobody in particular, such as a narrator. | pk voice_id,who_id
voice_id T! >voices.id | The voice
who_id T! | The person (P-…) or body (C-…), or the character of the same work (CH-…)
how T! #voice_person | Whether it is they who speak, one of several, whoever carries the words, or the one they speak for
why_en T | Why we hold them to be the same, if it is not plain
reader T! | Who decides it
read_on D! | When
batch T! | File it came in
@profiles | Sex, rank and living of a character or of a voice, as the text shows them: exactly one value for each, or two if it changes. A literary voice that is a character has none of its own: it shares that of the character. In a document it belongs to the voice in that document, because the same person may be enslaved in one document and free in another. A name never gives a rank or a living. | pk id
id T! | Identifier PF-…
about_id T! | The character (CH-…) or the voice (VO-…)
aspect T! #profile_aspect | Which of the three. The sex of a character is in characters
phase T! #profile_phase | Whether the value holds all through, when they first appear, or at the end
value T! | One code of the list of that aspect: profile_sex, profile_rank or profile_living
words T | The exact words that show it. If it is empty and a value is given, it rests on our summary of the work or the document
why_en T | Why, if it is not plain
reader T! | Who judges it
read_on D! | When
batch T! | File it came in
@judgements | What a reader judges of a phrase (the power of the speaker over those spoken of, and whether the words favour them) or of a character (how the work treats it). It is our judgement and not a fact of the text, so each matter has one value, the readings it comes from, and the reason if they differ. What other characters say of somebody is in the phrases, apart from how the work treats them. | pk id
id T! | Identifier JD-…
record_id T! | The stance (SC-…), portrayal (PO-…), claim, event or argument that keeps the phrase, or the character (CH-…)
words T | The phrase, as v_words_said has it, if the record may keep several. Empty for a stance, a portrayal and a character
matter T! #judgement_matter | What is judged
value T! | One code of the list of that matter: judgement_power, judgement_favour or judgement_treated
reading_1 T! | What the first reader answered
reading_2 T | What the second answered, without seeing the first. Both are automatic readers so far
covers T #judgement_covers | Only for treated: whether the work was read whole
why_en T | Why it was settled so, if they differ
reader T! | Who settles it
read_on D! | When
batch T! | File it came in
@phrase_groups | Under which group a phrase of the network of words is shown, and whether it speaks of the group or only of a person. A reader decides it, because many phrases speak of somebody without naming a group. It is for showing and finding: it puts nobody in a group, and what a person is called is in the claims. | pk id
id T! | Identifier PG-…
record_id T! | The stance, claim, event, argument or portrayal that keeps the phrase: record_id of v_words_said
words T! | The words of the phrase, as v_words_said has them
group_code T! >groups.code | The group under which it is shown. A phrase may be under more than one
about T! #phrase_about | Whether it speaks of the group or of a person
why_en T | Why, if it is not plain
reader T! | Who decides it
read_on D! | When
batch T! | File it came in
@unknowns | What the text leaves unanswered, and why. An empty field says nothing: this table says that somebody looked. | pk id
id T! | Identifier SU-…
text_id T! >saying_texts.id | The text
position I! | Order in the text
about_id T! | The text, saying, statement or stance
what_en T! | What is not known
mark T! #unknown_mark | Why
note_en T | More on it
@reading_pass | What a reader answered to each question of the one pass over a text (docs/READING_PASS.md): filled, nothing here, or not done and why. So an empty table can be told from one that nobody looked at. A text without a row was read before the question was asked, or is still to be read again for it: v_reading_pass shows it as not_asked. | pk id
id T! | Identifier RP-…
source_id T >sources.id | The document
work_id T >works.id | Or the literary work
section T! #pass_section | The question
answer T! #pass_answer | filled, nothing or not_done
why_en T | Why it was not done
reader T! | Who read it
read_on D! | When
batch T! | File it came in
@passages_left_out | Passages of a text that a reader looked at and did not take apart into who says what, with the reason. Those that are neither here nor in saying_texts are still to do: v_passages_apart counts them. | pk passage_id
passage_id T! | The passage, of a document (T-…) or of a literary work (WP-…)
why T! #left_out | The reason
like_id T | The passage that was taken apart in its place: one line of the same list, or the same words
note_en T | More on it
reader T! | Who decides it
read_on D! | When
batch T! | File it came in
@hypotheses | Rival explanations. Our reasoning, written by an AI model and not reviewed, kept apart from the sources. | pk id
id T! | Identifier
topic T! | Question they compete on
kind T | phase, integration, continuity, or machinery (several measures that worked as one)
thesis T! | Thesis
period T | Years
rivals J | Rival hypotheses
what_would_change_it T | What would change it
status T! | open, weakened or abandoned
@hypothesis_evidence | Evidence for and against each hypothesis. |
hypothesis_id T! >hypotheses.id | Hypothesis
side T! #hypothesis_side | For or against
target_id T | Claim or event it rests on; empty = only a report is cited, nobody has tied it to a claim yet
text T | What it says
fallen B! | 1 if that claim or event no longer stands
@objections | What a descendant, a community or anybody else objects to in a record. It is kept beside the record, and hides nothing. | pk id
id T! | Identifier
about T! | Identifier of the record
kind T! #objection | What they say is wrong with it
raised_by T | Who, in general terms, never their name
raised_on T | Date
text T | What they say
answer T | Our answer
state T! #objection_state | State
@batches | Each file of extraction, with who made it and when. | pk batch
batch T! | Name of the batch
study T #study | What was being read
created_on T! | Date it was made
created_by T! | Who made it
model T | Model, if a program read the reports
reports J | Project reports it comes from
notes T | Notes
@decisions | Reversible decisions: joining, refuting, withdrawing, inferring ties. Those that a rule makes at each build start with auto: and lapse with what they rest on. A cancelled one stays here with in_force = 0. | pk id
id T! | Identifier
type T! #decision_type | Type
decided_on T! | Date
author T! | Who decided
probability R | 0 to 100
reason T | Reason
data J! | The decision in full
in_force B! | 0: it was cancelled by another decision, which says why
@meta | About this build: release, licence, how to cite, and what these data cannot show. | pk key
key T! | Key
value T | Value
'''
ONLY=dict(person='Only for people: empty for a collective, because it does not apply',collective='Only for collectives: empty for a person, because it does not apply',institution='Only for institutions: empty for the rest, because it does not apply')
IS=dict(person="kind='person'",collective="kind='collective'",institution='institution_kind IS NOT NULL')
def applies(c,f):   # does this field apply to this row?
    return not c['only'] or (bool(f.get('institution_kind')) if c['only']=='institution' else f.get('kind')==c['only'])
TABLES={}
for l in _T.strip().split('\n'):
    if l[0]=='@':
        p=[x.strip() for x in l[1:].split('|')]; t=p[0]; pk=p[2][3:].split(',') if len(p)>2 and p[2].startswith('pk ') else []
        TABLES[t]=dict(description=p[1],pk=pk,columns=[])
    else:
        a,d=l.split(' | ',1); w=a.split(); ty=w[1]
        c=dict(name=w[0],type=ty[0],required=ty.endswith('!'),fk=None,vocab=None,only=None,must=None,description=d.strip())
        for x in w[2:]:
            if x[0]=='>': c['fk']=x[1:].split('.')
            if x[0]=='#': c['vocab']=x[1:]
            if x[0]=='?': c['only']=x[1:]; c['description']+='. '+ONLY[x[1:]]
            if x[0]=='!': c['must']=x[1:]
        TABLES[t]['columns'].append(c)
LAYERS={1:('Sources','The documents themselves.'),2:('Passages','Words copied from the documents, never altered.'),3:('Statements','What we say that the sources say, each one tied to its source.'),4:('Analysis','What we add: joining, summaries, links, judgements, hypotheses.'),0:('Book-keeping','Lists of codes, places and files.')}
LAYER={**dict.fromkeys(['sources','readings','samples','sample_places'],1),**dict.fromkeys(['passages','passage_locations'],2),**dict.fromkeys(['claims','claim_links','place_readings','records','names','versions','event_impacts','money','measures','claim_codes','offences','outcomes','penalties','harms','unverified_quotes','argument_texts','arguments','argument_links','works','work_editions','characters','episodes','portrayals','rules_invoked','place_names','place_relations','institution_relations','institution_powers','institution_acts','source_makers','group_bases','group_consequences','group_attributes','basis_readings','saying_texts','sayings','saying_roles','statements','stances','stance_records','stance_markers','idea_words','trait_ideas','question_replies','voices','voice_sides','voice_people','profiles','judgements','phrase_groups'],3),**dict.fromkeys(['reading_pass','passages_left_out','interpretations','unknowns','page_numbers','source_read_in','institution_mentions','entities','actors','lives','life_persons','life_clashes','argument_readings','events','event_groups','passage_checks','passage_links','support_gaps','source_remarks','primary_sources','withdrawn','claim_trades','corrections','novelty','discarded','searches','leads','hypotheses','hypothesis_evidence','objections','decisions'],4),**dict.fromkeys(['groups','vocabulary','places','place_wordings','batches','meta','translations'],0)}
SQLTYPE=dict(T='TEXT',I='INTEGER',R='REAL',J='TEXT',B='INTEGER',D='TEXT')
def create(t,vocab):
    d=TABLES[t]; L=[]
    for c in d['columns']:
        s=f'"{c["name"]}" {SQLTYPE[c["type"]]}'+(' NOT NULL' if c['required'] and not c['only'] else '')
        if c['only']: s+=f' CHECK({IS[c["only"]]} OR "{c["name"]}" IS NULL)'+(f' CHECK(NOT({IS[c["only"]]}) OR "{c["name"]}" IS NOT NULL)' if c['required'] else '')
        if c['must']: s+=f' CHECK(NOT({IS[c["must"]]}) OR "{c["name"]}" IS NOT NULL)'
        if c['type']=='B': s+=f' CHECK("{c["name"]}" IN (0,1))'
        if c['vocab'] and c['type']!='J': s+=f' CHECK("{c["name"]}" IN ('+','.join("'"+x+"'" for x in vocab[c['vocab']])+'))'
        L.append(s)
    if d['pk']: L.append('PRIMARY KEY ('+','.join(f'"{x}"' for x in d['pk'])+')')
    L+=[f'FOREIGN KEY ("{c["name"]}") REFERENCES "{c["fk"][0]}"("{c["fk"][1]}")' for c in d['columns'] if c['fk']]
    return f'CREATE TABLE "{t}" (\n  '+',\n  '.join(L)+'\n)'
SAVED=dict(v_cases=('cases',('who_id','event_id','code','claim_id','measure,standing,code,sex,who_id')),v_event_size_range=('event_sizes',('event_id',)),v_by_sex_and_group=('by_sex_and_group',('group_code',)),v_group_counts=('group_counts',('group_code',)),v_stops=('stops',('who_id,position','place_id')),v_route_steps=('route_steps',('who_id','from_place_id','to_place_id')),v_life_stops=('life_stops',('who_id,position','person_id')),v_life_route_steps=('life_route_steps',('who_id',)))   # views that are also written as tables, because working them out for everybody is slow
INDEXES=['reading_pass(source_id,section)','sample_places(sample_id,position)','sample_places(source_id)','reading_pass(work_id,section)','claims(subject,predicate)','claims(predicate,value)','claims(object,predicate)','claims(batch)','passages(edition_id)','work_editions(source_id)','claims(date_from)','claims(source_id)','claims(speaker_id)','claims(said_in)','claim_links(claim_id)','claim_links(other_id)','actors(kind)','actors(institution_kind)','names(actor_id)','names(search_key)','names(loose_key)','names(person_id)','records(person_id)','events(date_from)','event_groups(group_code)','event_impacts(event_id)','money(claim_id)','money(kind,system)','measures(claim_id)','measures(out_of_id)','claim_codes(claim_id)','claim_trades(code)','offences(claim_id)','offences(code)','outcomes(claim_id)','penalties(claim_id)','penalties(kind)','harms(claim_id)','harms(code)','passages(source_id)','passage_locations(passage_id)','passage_checks(passage_id)','passage_links(claim_id)','passage_links(event_id)','passage_links(passage_id)','place_readings(claim_id)','source_remarks(source_id)','argument_texts(source_id)','arguments(text_id)','arguments(source_id)','argument_links(from_id)','argument_links(to_id)','sayings(text_id)','stances(text_id)','stances(saying_id)','stances(statement_id)','stance_records(record_id)','stance_markers(stance_id)','trait_ideas(record_id)','trait_ideas(idea)','statements(subject_group)','interpretations(text_id)','unknowns(text_id)']
def voice(a):   # whose word it is, for any claim
    return f"CASE WHEN {a}.speaker='researcher' THEN 'ours' WHEN {a}.speaker IN('scholar','cataloguer') THEN 'modern' WHEN {a}.speaker IS NULL OR {a}.speaker='not_recorded' THEN 'not_recorded' WHEN {a}.method IN('catalogue','index','study','search') THEN 'period_as_reported' ELSE 'period' END"
WORDS="(SELECT GROUP_CONCAT(k.words,' // ') FROM passage_links k WHERE k.claim_id={a}.id AND k.relation IN('supports','not_judged'))"
WHO="COALESCE((SELECT label FROM entities WHERE id={a}.speaker_id),{a}.speaker_name)"
ID="{a}.id claim_id,{a}.source_id,{a}.page,{a}.status,{a}.standing,{a}.modality,{a}.speaker,"+WHO+" speaker_label"
def shown(a):   # what we show of a stance: "affirms" is the program's word, and not the document's, wherever assumed names it
    return f"CASE WHEN COALESCE({a}.assumed,'') NOT LIKE '%\"stance\"%' THEN {a}.stance WHEN {a}.made_by='builder' THEN 'our_filing' ELSE 'not_stated' END"
def ids(a): return ID.replace('{a}',a)+f",{voice(a)} voice"
EV="CASE WHEN {a}.subject LIKE 'E-%' THEN {a}.subject WHEN {a}.object LIKE 'E-%' THEN {a}.object END"
ev=lambda a:EV.replace('{a}',a)
CASE_EV="COALESCE("+EV+",CASE WHEN {a}.said_in LIKE 'E-%' THEN {a}.said_in END,(SELECT CASE WHEN COUNT(DISTINCT y.object)=1 AND MIN(NOT(COALESCE({a}.date_from,'0')>COALESCE(z.date_end_to,z.date_to,'9') OR COALESCE({a}.date_end_to,{a}.date_to,'9')<COALESCE(z.date_from,'0')))=1 THEN MIN(y.object) END FROM claims y JOIN events z ON z.id=y.object WHERE y.subject={a}.subject AND y.predicate='takes_part_in' AND y.value IN('accused','convicted') AND y.source_id={a}.source_id AND y.standing=1))"   # a sentence with no event: the only case of that person in that document, if the dates allow it. Its place is no test: it is often where the sentence was served
JUDGES="(SELECT GROUP_CONCAT(label,'; ') FROM (SELECT DISTINCT n.label FROM claims j JOIN entities n ON n.id=j.subject WHERE j.object={e} AND j.predicate='takes_part_in' AND j.value='judge' AND j.standing=1 ORDER BY 1))"
def cases(measure,t,code,detail,words):
    x=CASE_EV.replace('{a}','c'); own="("+ev('c')+" IS NOT NULL OR COALESCE(c.said_in,'') LIKE 'E-%')"   # for an event that we found, the seat of its court says nothing about the sentence, and its judge only with a warning
    return f"SELECT CASE WHEN c.stance='denies' THEN 'denied_{measure}' {'WHEN d.state='+chr(39)+'threatened'+chr(39)+' THEN '+chr(39)+'threatened_penalty'+chr(39)+' WHEN d.state='+chr(39)+'conditional'+chr(39)+' THEN '+chr(39)+'conditional_penalty'+chr(39) if measure=='penalty' else ''} ELSE '{measure}' END measure,d.{code} code,{detail},{words},c.subject who_id,n.kind who_kind,n.label who_label,COALESCE(p.sex,k.sex,'not recorded') sex,e.id event_id,CASE WHEN e.id IS NOT NULL AND NOT "+own+f" THEN 1 ELSE 0 END event_found_by_us,COALESCE(c.date_from,e.date_from) date_from,COALESCE(c.date_to,e.date_to) date_to,COALESCE((SELECT label FROM entities WHERE id=c.decided_by),c.decided_by,{JUDGES.replace('{e}','e.id')},CASE WHEN {own} AND e.place_role='decided' THEN e.place END) office,CASE WHEN c.decided_by IS NOT NULL THEN 'stated' WHEN {JUDGES.replace('{e}','e.id')} IS NOT NULL THEN CASE WHEN {own} THEN 'judge_in_the_case' ELSE 'judge_of_the_case_we_matched' END WHEN {own} AND e.place_role='decided' AND e.place IS NOT NULL THEN 'seat_only' END office_basis,CASE WHEN instr(s.shelfmark,',')>0 THEN trim(substr(s.shelfmark,1,instr(s.shelfmark,',')+COALESCE(NULLIF(instr(substr(s.shelfmark,instr(s.shelfmark,',')+1),','),0),length(s.shelfmark))-1)) ELSE COALESCE(s.shelfmark,s.title) END papers_of,"+ids('c')+f",c.stance,c.batch FROM {t} d JOIN claims c ON c.id=d.claim_id JOIN entities n ON n.id=c.subject LEFT JOIN persons p ON p.id=c.subject LEFT JOIN collectives k ON k.id=c.subject LEFT JOIN sources s ON s.id=c.source_id LEFT JOIN events e ON e.id="+x
ALSO='term_unconfirmed contrast tie_kind date_end date_said date_as_written calendar date_basis sequence presence journey why duration place_words place_confidence reading_confidence interpretation_confidence on_behalf_of coercion stance grounds said_in decided_by basis probability arguments undermined reason heard_from alternative_reading'.split()   # columns of claims that only some claims have: v_claims_short names those that are filled
def inside(small,large):
    "SQL: the place of one stop is written as lying in the place of the other: Ciutadella (Menorca) and Menorca. A town is no larger place: Panamá, the city, does not hold Bayano (Panamá)."
    return f"{large}.place_type IN('island','region','province','country','kingdom','district','county') AND instr({small}.place_text,' (')>0 AND instr(', '||replace(substr({small}.place_text,instr({small}.place_text,' (')+2),')','')||',',', '||substr({large}.place_text,1,instr({large}.place_text||' (',' (')-1)||',')>0"
# fields that lead to actors and take one kind only: the program refuses the other
OF_ONE_KIND=[(t,c['name'],'person' if c['name'].endswith('person_id') or c['name']=='linked_to' else 'collective') for t,d in TABLES.items() for c in d['columns'] if c['fk'] and c['fk'][0]=='actors' and c['name'] not in('actor_id','real_actor_id')]
OLD_TABLES={   # what the table actors took in: whoever asks for the old tables gets the same rows and columns
'persons':('The people of actors: one row per person. It was a table until people and collectives were put together, and keeps its columns.',"SELECT id,name,label,sex,level,study,birth_from,birth_to,birth_basis,death_from,death_to,death_basis,active_from,active_to,mentioned_until,groups,summary_es,summary_en,life_story_es,life_story_en,translation_status,story_to_check,not_to_confuse_with,verification,n_sources,disputed,note,life_id FROM actors WHERE kind='person'"),
'collectives':('The collectives of actors: a confraternity, a gang, a tribunal, "the women of the town". It was a table until people and collectives were put together, and keeps its columns: description_es and description_en are label and label_en.',"SELECT id,label description_es,label_en description_en,type,type_disputed,sex,place,place_id,date_text,date_from,date_to,level,source_id,standing,note,batch FROM actors WHERE kind='collective'"),
'institutions':('The collectives of actors that are described as an institution: a court, a council, a tribunal, a parish. It was a table, and keeps its columns. Whom it answered to, where it sat and what it could do are in institution_relations and institution_powers.',"SELECT id collective_id,institution_kind kind,institution_unit unit,institution_note_es note,institution_batch batch FROM actors WHERE institution_kind IS NOT NULL"),
'institution_names':('The names under which our records mention an institution: the rows of names that belong to a collective. It was a table, and keeps its columns.',"SELECT actor_id collective_id,wording name,search_key,batch FROM names WHERE person_id IS NULL")}
VIEWS={**OLD_TABLES,
'work_passages':('The words copied from literary works, with their page: the rows of passages that have an edition_id. It was a table until all documents were put together, and keeps its columns.',
 "SELECT pa.id,ed.batch,pa.file_order position,pa.edition_id,(SELECT lo.page FROM passage_locations lo WHERE lo.passage_id=pa.id LIMIT 1) page,COALESCE((SELECT lo.image_from FROM passage_locations lo WHERE lo.passage_id=pa.id LIMIT 1),0) image,pa.text,pa.read_from FROM passages pa JOIN work_editions ed ON ed.id=pa.edition_id"),
'v_life':('One person, everything in order: what, when, where, who says it and from which source. ORDER BY position. Rows with standing = 0 are shown so that nobody is surprised; leave them out to count. (denied) before what means that the speaker says it is NOT so. A place where nobody says they were is named for what it was: barred_from, sent_to, bound_for, sought_in or not_there, never was_in; was_there says it for every place, as in v_stops.',
 "WITH r0 AS (SELECT c.subject person_id,c.id cid,c.object other_id,0 reversed FROM claims c WHERE c.subject LIKE 'P-%' UNION ALL SELECT c.object,c.id,c.subject,1 FROM claims c WHERE c.object LIKE 'P-%' AND c.object<>c.subject),j AS MATERIALIZED (SELECT id,subject,COALESCE(MAX(sort_date) OVER(PARTITION BY subject,journey ORDER BY sequence),MIN(sort_date) OVER(PARTITION BY subject,journey)) d FROM claims WHERE journey IS NOT NULL AND sequence IS NOT NULL),r AS (SELECT r0.*,COALESCE((SELECT j.d FROM j WHERE j.id=c.id AND j.subject=r0.person_id),c.sort_date) jd FROM r0 JOIN claims c ON c.id=r0.cid) SELECT r.person_id,ROW_NUMBER() OVER(PARTITION BY r.person_id ORDER BY c.predicate='possibly_same',CASE WHEN c.predicate IN('birth','baptism','native_of') AND r.reversed=0 AND COALESCE(c.stance,'')<>'denies' THEN 0 WHEN r.jd IS NULL AND c.sequence IS NULL THEN 3 WHEN c.predicate='death' AND r.reversed=0 AND COALESCE(c.stance,'')<>'denies' THEN 2 WHEN c.predicate='burial' AND r.reversed=0 THEN 2 ELSE 1 END,CASE WHEN c.predicate='birth' THEN 0 WHEN c.predicate='baptism' THEN 1 ELSE 2 END,r.jd,COALESCE(c.journey,c.source_id),c.sequence,c.predicate='burial',c.id) position,CASE c.stance WHEN 'denies' THEN '(denied) ' WHEN 'doubts' THEN '(doubted) ' ELSE '' END||CASE WHEN r.reversed=1 THEN '(of) ' ELSE '' END||CASE WHEN c.presence IN('barred_from','sent_to','bound_for','sought_in','not_there') THEN c.presence ELSE c.predicate END what,c.presence,(SELECT s.was_there FROM stops s WHERE s.who_id=r.person_id AND s.claim_id=c.id ORDER BY s.position LIMIT 1) was_there,c.stance,c.value,n.label other,r.other_id,e.title_es event,COALESCE(c.date_text,CASE WHEN c.predicate IN('takes_part_in') THEN e.date_text END) date_text,COALESCE(c.date_from,CASE WHEN c.predicate='takes_part_in' THEN e.date_from END) date_from,COALESCE(c.date_end_to,c.date_to,CASE WHEN c.predicate='takes_part_in' THEN COALESCE(e.date_end_to,e.date_to) END) date_to,COALESCE(c.date_kind,CASE WHEN c.date_end IS NOT NULL THEN 'duration' END,CASE WHEN c.date_text IS NULL AND c.predicate='takes_part_in' THEN e.date_kind END) date_kind,c.date_said,c.sequence,c.duration,COALESCE(c.place_words,'') place_words,COALESCE(c.place_text,CASE WHEN c.predicate='takes_part_in' THEN e.place WHEN c.predicate='stays_in' THEN k.place END) place,COALESCE(c.place_id,CASE WHEN c.predicate='takes_part_in' THEN e.place_id WHEN c.predicate='stays_in' THEN k.place_id END) place_id,CASE WHEN COALESCE(c.place_text,CASE WHEN c.predicate='takes_part_in' THEN e.place WHEN c.predicate='stays_in' THEN k.place END) IS NULL THEN NULL WHEN c.predicate='native_of' THEN 'origin: not a presence' WHEN c.predicate='vecino_of' THEN 'legal residence' WHEN c.place_text IS NOT NULL THEN 'said of the person' WHEN c.predicate='stays_in' THEN 'place of the institution' ELSE 'place of the event: '||COALESCE(e.place_role,'unknown') END kind_of_place,c.place_confidence,(SELECT GROUP_CONCAT(q.place_text||COALESCE(' ('||q.confidence||')',''),' or ') FROM place_readings q WHERE q.claim_id=c.id) rival_places,"+ids('c')+",c.undermined,c.evidence FROM r JOIN claims c ON c.id=r.cid LEFT JOIN entities n ON n.id=r.other_id LEFT JOIN events e ON e.id=c.object LEFT JOIN collectives k ON k.id=c.object"),
'v_stops':('SAVED also as the table stops, the same rows: use that one to count over everybody. EVERY PLACE in the record of a person, a collective or an event, one row each, for drawing it on a map and following it through time. meaning says what the place was for them; was_there says whether that puts them there: stated, implied (nobody says it in so many words, but something shows it: they married or took part in something that happened there, the text of the event shows them there, or we deduce it from what the source tells), origin, legal (a domicile in law), after_death, unknown or no. The seat of a court, the town where a notice was printed, a destination nobody says was reached and a place of banishment are "no"; so are a place somebody denies, an event held after the person had died or in their absence, and any place where another claim says that they were not_there on those dates (a wedding by proxy). The steps of one journey keep their own order, whatever document tells each of them. The seat of a court is implied only for somebody whom the text brings before it, in an event with no other place. When only a program worked out what the place was (meaning_assumed = 1), was_there is unknown and no line is drawn. ORDER BY position; order_from says where the order comes from. began_by = the latest day on which it can have begun; for somebody who took part in a long event on an unknown day, its last day. A stop that WE deduced has no source_id: place_claim_id leads to the source of the place.',
 """WITH s AS (
SELECT x.who_id,c.id cid,NULL ev,c.place_words,CASE WHEN q.claim_id IS NULL THEN c.place_text ELSE q.place_text END place_text,CASE WHEN q.claim_id IS NULL THEN c.place_id ELSE q.place_id END place_id,COALESCE(q.confidence,c.place_confidence) conf,q.claim_id IS NOT NULL rival,
 COALESCE(c.presence,CASE c.predicate WHEN 'native_of' THEN 'origin' WHEN 'birth' THEN 'born' WHEN 'baptism' THEN 'baptised' WHEN 'marriage' THEN 'married' WHEN 'spouse_of' THEN 'married' WHEN 'death' THEN 'died' WHEN 'burial' THEN 'buried' WHEN 'vecino_of' THEN 'legal_residence' WHEN 'resides_in' THEN 'lived' WHEN 'was_in' THEN 'present' WHEN 'lives_with' THEN 'lived' WHEN 'stays_in' THEN 'stayed_in_institution' ELSE 'place_of_'||c.predicate END) meaning,
 NULL place_claim,c.standing ok,c.date_text dt,c.date_from df,COALESCE(c.date_end_to,c.date_to) dz,CASE WHEN c.date_kind='duration' THEN c.date_from ELSE c.date_to END ds,c.date_kind dk,c.sort_date sd,0 assumed
 FROM (SELECT id,subject who_id FROM claims WHERE subject NOT LIKE 'E-%' UNION SELECT id,object FROM claims WHERE predicate IN('spouse_of','partner_of','lives_with','travels_with') AND object LIKE 'P-%') x JOIN claims c ON c.id=x.id LEFT JOIN place_readings q ON q.claim_id=c.id WHERE c.place_text IS NOT NULL OR q.claim_id IS NOT NULL
UNION ALL SELECT c.subject,c.id,NULL,NULL,k.place,k.place_id,NULL,0,COALESCE(c.presence,'stayed_in_institution'),NULL,c.standing,c.date_text,c.date_from,COALESCE(c.date_end_to,c.date_to),CASE WHEN c.date_kind='duration' THEN c.date_from ELSE c.date_to END,c.date_kind,c.sort_date,0 FROM claims c JOIN collectives k ON k.id=c.object WHERE c.predicate='stays_in' AND c.place_text IS NULL AND k.place IS NOT NULL
UNION ALL SELECT t.subject,t.id,e.id,a.place_words,CASE WHEN q.claim_id IS NULL THEN a.place_text ELSE q.place_text END,CASE WHEN q.claim_id IS NULL THEN a.place_id ELSE q.place_id END,COALESCE(q.confidence,a.place_confidence),q.claim_id IS NOT NULL,
 CASE a.value WHEN 'happened' THEN CASE WHEN e.reality<>'established' THEN 'event_'||e.reality ELSE 'took_part_in_event' END WHEN 'decided' THEN CASE WHEN e.subtype='requisitoria' THEN CASE WHEN t.value IN('accused','convicted') THEN 'wanted_by_the_court_seated_there' ELSE 'named_in_a_notice_of_the_court_seated_there' END WHEN t.value IN('accused','convicted') THEN 'tried_by_an_authority_seated_there' ELSE 'decided_there' END WHEN 'published' THEN 'news_printed_there' WHEN 'took_effect' THEN 'order_applied_there' WHEN 'lived_there' THEN 'home_of_the_person_concerned' ELSE CASE WHEN e.subtype='requisitoria' THEN CASE WHEN t.value IN('accused','convicted') THEN 'wanted_by_the_court_seated_there' ELSE 'named_in_a_notice_of_the_court_seated_there' END ELSE 'event_place_unexplained' END END||CASE WHEN a.value='happened' AND e.reality='established' AND t.value NOT IN('victim','accused','convicted','witness','enforcer','signatory') THEN '_as_'||t.value ELSE '' END,
 a.id,t.standing*a.standing,COALESCE(t.date_text,e.date_text),CASE WHEN t.date_text IS NULL THEN e.date_from ELSE t.date_from END,CASE WHEN t.date_text IS NULL THEN COALESCE(e.date_end_to,e.date_to) ELSE COALESCE(t.date_end_to,t.date_to) END,COALESCE(CASE WHEN t.date_kind='duration' THEN t.date_from ELSE t.date_to END,e.date_end_to,e.date_to),COALESCE(t.date_kind,e.date_kind),COALESCE(t.sort_date,e.sort_date),CASE WHEN t.presence='present' THEN 0 ELSE COALESCE(a.assumed LIKE '%place_role%',0) END
 FROM claims t JOIN events e ON e.id=t.object JOIN claims a ON a.subject=e.id AND a.predicate='occurred_at' LEFT JOIN place_readings q ON q.claim_id=a.id WHERE t.predicate='takes_part_in' AND t.place_text IS NULL
UNION ALL SELECT e.id,a.id,e.id,a.place_words,CASE WHEN q.claim_id IS NULL THEN a.place_text ELSE q.place_text END,CASE WHEN q.claim_id IS NULL THEN a.place_id ELSE q.place_id END,COALESCE(q.confidence,a.place_confidence),q.claim_id IS NOT NULL,CASE WHEN a.value='happened' THEN COALESCE(a.presence,CASE WHEN e.reality='established' THEN 'happened' ELSE 'event_'||e.reality END) ELSE a.value END,a.id,a.standing,COALESCE(a.date_text,e.date_text),CASE WHEN a.date_text IS NULL THEN e.date_from ELSE a.date_from END,CASE WHEN a.date_text IS NULL THEN COALESCE(e.date_end_to,e.date_to) ELSE COALESCE(a.date_end_to,a.date_to) END,COALESCE(CASE WHEN a.date_kind='duration' THEN a.date_from ELSE a.date_to END,CASE WHEN e.date_kind='duration' THEN e.date_from ELSE e.date_to END),COALESCE(a.date_kind,e.date_kind),COALESCE(a.sort_date,e.sort_date),COALESCE(a.assumed LIKE '%place_role%',0) FROM claims a JOIN events e ON e.id=a.subject LEFT JOIN place_readings q ON q.claim_id=a.id WHERE a.predicate='occurred_at'),
na AS MATERIALIZED (SELECT subject,COALESCE(place_id,place_text) pk,date_from,COALESCE(date_end_to,date_to) date_to FROM claims WHERE presence='not_there' AND standing=1 AND COALESCE(stance,'affirms')='affirms' AND COALESCE(place_id,place_text) IS NOT NULL),
w AS (SELECT s.*,COALESCE(CASE WHEN c.journey IS NOT NULL AND c.sequence IS NOT NULL THEN COALESCE(MAX(s.sd) OVER(PARTITION BY s.who_id,c.batch,c.journey ORDER BY c.sequence),MIN(s.sd) OVER(PARTITION BY s.who_id,c.batch,c.journey)) END,s.sd) jd,CASE WHEN c.stance IN('denies','doubts') THEN CASE c.stance WHEN 'denies' THEN 'no' ELSE 'unknown' END WHEN s.ev IS NOT NULL AND substr(s.who_id,1,1)='P' AND (c.presence='not_there' OR s.df>(SELECT death_to FROM persons WHERE id=s.who_id)) THEN 'no' WHEN s.ev IS NOT NULL AND c.predicate='takes_part_in' AND c.presence='present' AND COALESCE(c.modality,'') NOT IN('ordered','asked') AND (s.meaning LIKE 'took_part_in_event%' OR s.meaning IN('tried_by_an_authority_seated_there','decided_there') AND NOT EXISTS(SELECT 1 FROM claims z WHERE z.subject=s.ev AND z.predicate='occurred_at' AND z.standing=1 AND z.value<>'decided')) AND NOT EXISTS(SELECT 1 FROM na WHERE na.subject=s.who_id AND na.pk=COALESCE(s.place_id,s.place_text) AND COALESCE(na.date_from,'0')<=COALESCE(s.dz,'9') AND COALESCE(na.date_to,'9')>=COALESCE(s.df,'0')) THEN 'implied' WHEN s.meaning IN('married','took_part_in_event') OR s.meaning LIKE 'took_part_in_event_as_%' THEN CASE WHEN EXISTS(SELECT 1 FROM na WHERE na.subject=s.who_id AND na.pk=COALESCE(s.place_id,s.place_text) AND COALESCE(na.date_from,'0')<=COALESCE(s.dz,'9') AND COALESCE(na.date_to,'9')>=COALESCE(s.df,'0')) THEN 'no' WHEN s.meaning LIKE 'took_part_in_event_as_%' THEN 'unknown' WHEN c.modality IN('ordered','asked') THEN 'no' WHEN c.basis='inferred' OR c.source_id IS NULL OR s.assumed=1 THEN 'unknown' ELSE 'implied' END WHEN c.modality IN('ordered','asked') OR s.meaning IN('bound_for','sent_to','sought_in','barred_from','not_there','tried_by_an_authority_seated_there','decided_there','decided','news_printed_there','published','wanted_by_the_court_seated_there','named_in_a_notice_of_the_court_seated_there') THEN 'no' WHEN s.meaning IN('lived','present','arrived','left','passed_through','born','baptised','died','stayed_in_institution','happened') THEN CASE WHEN s.ev IS NULL AND (c.basis='inferred' OR c.modality='deduced') THEN 'implied' ELSE 'stated' END WHEN s.meaning='origin' THEN 'origin' WHEN s.meaning='legal_residence' THEN 'legal' WHEN s.meaning='buried' THEN 'after_death' ELSE 'unknown' END was_there FROM s JOIN claims c ON c.id=s.cid)
SELECT w.who_id,CASE substr(w.who_id,1,1) WHEN 'P' THEN 'person' WHEN 'C' THEN 'collective' ELSE 'event' END who_kind,ROW_NUMBER() OVER(PARTITION BY w.who_id ORDER BY CASE WHEN w.meaning IN('origin','born') AND COALESCE(c.stance,'')<>'denies' THEN 0 WHEN w.jd IS NOT NULL THEN 1 WHEN c.sequence IS NOT NULL THEN 2 ELSE 3 END,w.meaning='origin',w.was_there='after_death',w.jd,NOT(w.df IS NULL AND w.jd IS NOT NULL AND c.sequence IS NULL),COALESCE(c.journey,c.source_id),c.sequence,w.cid,w.place_text) position,CASE WHEN w.meaning IN('origin','born') AND COALESCE(c.stance,'')<>'denies' THEN 'start_of_life' WHEN w.sd IS NOT NULL THEN 'date' WHEN c.sequence IS NOT NULL THEN 'told_order' ELSE 'unknown' END order_from,
CASE WHEN c.stance='denies' THEN 'denied_'||w.meaning ELSE w.meaning END meaning,w.was_there,c.stance,w.dt date_text,w.df date_from,w.dz date_to,w.ds began_by,w.dk date_kind,c.date_said,c.sequence,c.duration,c.journey,w.place_words,w.place_text,w.place_id,l.name place,l.type place_type,l.lat,l.lon,l.radius_km,w.conf place_confidence,w.rival is_one_of_rival_places,w.assumed meaning_assumed,w.ev event_id,w.place_claim place_claim_id,CASE WHEN w.who_id=c.object THEN c.object_record ELSE c.subject_record END record_id,c.batch,"""+ids('c')+",w.ok stands,c.undermined FROM w JOIN claims c ON c.id=w.cid LEFT JOIN places l ON l.id=w.place_id"),
'v_route_steps':('From one stop to the next, for drawing lines. how says what joins them: recorded_journey (the source tells the journey), told_order (one speaker, or one document whose voices agree, gives the order), from_origin (from the only birthplace anybody states to the stop that is certainly the first of all we know), date_order (joined only by us, because one is known to have begun before the other, or they had left the one by the day they were in the other), maybe_not_first (from the birthplace to a stop that may not be the first) or order_unknown. draw = 0 where no line should be drawn: the last two, or an end with no place on the map. another_stop_may_fall_between = 1: the order of these two is known, but another recorded stop, dated less closely or not at all, may belong between them: draw it as a broken line. No line leaves a place of death, and none leaves a birthplace when two are stated. Witnesses or documents that tell the same journey differently have a track each. A line is never the road they took. track keeps apart where they were (dated) and where they were domiciled in law (domicile): being a vecino of a town does not prove being in it. SAVED also as the table route_steps, the same rows: use that one to count over everybody. Rival places and stops where nobody puts them there are left out: see v_stops.',
 """WITH g AS MATERIALIZED (SELECT *,COALESCE(place_id,place_text) pk FROM stops WHERE stands=1 AND was_there IN('stated','implied','origin') AND is_one_of_rival_places=0),
g2 AS MATERIALIZED (SELECT *,COALESCE(place_id,place_text) pk FROM stops WHERE stands=1 AND who_kind='person' AND was_there IN('legal','origin') AND is_one_of_rival_places=0 AND order_from IN('start_of_life','date')),
alls AS MATERIALIZED (SELECT *,COALESCE(place_id,place_text) pk FROM stops WHERE stands=1 AND was_there IN('stated','implied') AND order_from<>'start_of_life'),
rival AS MATERIALIZED (SELECT DISTINCT a.who_id,a.batch,CASE WHEN a.journey IS NULL THEN COALESCE(a.source_id,'') ELSE '' END src,COALESCE(a.journey,'') jn FROM g a JOIN g b ON b.who_id=a.who_id AND b.batch=a.batch AND b.journey IS a.journey AND (a.journey IS NOT NULL OR b.source_id IS a.source_id) AND b.sequence=a.sequence AND b.pk<>a.pk AND COALESCE(b.speaker_label,b.speaker,'')||' '||COALESCE(b.source_id,'')<>COALESCE(a.speaker_label,a.speaker,'')||' '||COALESCE(a.source_id,'') WHERE a.sequence IS NOT NULL),
o AS MATERIALIZED (SELECT who_id,MIN(position) position FROM stops WHERE stands=1 AND order_from='start_of_life' GROUP BY who_id HAVING COUNT(DISTINCT COALESCE(place_id,place_text))=1 AND MAX(is_one_of_rival_places)=0),
f AS MATERIALIZED (SELECT b.who_id,b.position,NOT EXISTS(SELECT 1 FROM alls x WHERE x.who_id=b.who_id AND x.pk<>b.pk AND NOT COALESCE(b.began_by<x.date_from,0) AND NOT COALESCE(b.sequence<x.sequence AND b.batch=x.batch AND b.source_id IS x.source_id AND b.journey IS x.journey AND COALESCE(b.speaker_label,b.speaker,'')=COALESCE(x.speaker_label,x.speaker,''),0)) sure FROM g b WHERE b.order_from<>'start_of_life'),
t AS (SELECT g.*,'dated' track,0 o2 FROM g WHERE order_from='date' UNION ALL SELECT g2.*,'domicile',0 FROM g2 WHERE order_from='date'
UNION ALL SELECT g.*,CASE WHEN g.journey IS NULL THEN 'told '||g.batch||' '||COALESCE(g.source_id,'') ELSE 'journey '||g.batch||' '||g.journey END||CASE WHEN r.who_id IS NULL THEN '' ELSE ' as told by '||COALESCE(g.speaker_label,g.speaker,'?')||' in '||COALESCE(g.source_id,'?') END,g.sequence FROM g LEFT JOIN rival r ON r.who_id=g.who_id AND r.batch=g.batch AND r.src=CASE WHEN g.journey IS NULL THEN COALESCE(g.source_id,'') ELSE '' END AND r.jn=COALESCE(g.journey,'') WHERE g.sequence IS NOT NULL),
n AS (SELECT t.*,LAG(position) OVER z p FROM t WINDOW z AS (PARTITION BY who_id,track ORDER BY o2,position)),
ab AS (SELECT who_id,track,position b,p a FROM n WHERE p IS NOT NULL
UNION ALL SELECT f.who_id,'dated',f.position,o.position FROM (SELECT who_id,COALESCE(MIN(CASE WHEN sure THEN position END),MIN(position)) position FROM f GROUP BY who_id) f JOIN o ON o.who_id=f.who_id
UNION ALL SELECT l.who_id,'domicile',l.position,o.position FROM (SELECT who_id,MIN(position) position FROM g2 WHERE order_from='date' GROUP BY who_id) l JOIN o ON o.who_id=l.who_id),
c AS (SELECT ab.who_id,ab.track,a.who_kind,a.position ap,b.position bp,(a.order_from<>'start_of_life' OR ab.track='domicile') AND EXISTS(SELECT 1 FROM alls x WHERE x.who_id=ab.who_id AND x.pk NOT IN(a.pk,b.pk) AND x.order_from<>'start_of_life' AND NOT COALESCE(x.began_by<a.date_from,0) AND NOT COALESCE(b.began_by<x.date_from,0) AND NOT(ab.track NOT IN('dated','domicile') AND x.sequence IS NOT NULL)) mid,
CASE WHEN ab.track LIKE 'journey%' THEN 'recorded_journey' WHEN ab.track LIKE 'told%' THEN 'told_order' WHEN a.order_from='start_of_life' THEN CASE WHEN ab.track='domicile' AND NOT EXISTS(SELECT 1 FROM g2 x WHERE x.who_id=ab.who_id AND x.order_from='date' AND x.pk<>b.pk AND NOT COALESCE(b.began_by<x.date_from,0)) OR ab.track='dated' AND (SELECT sure FROM f WHERE f.who_id=ab.who_id AND f.position=b.position) THEN 'from_origin' ELSE 'maybe_not_first' END WHEN a.began_by<b.date_from OR a.meaning='left' AND a.date_to<=b.date_from THEN 'date_order' ELSE 'order_unknown' END how
FROM ab JOIN (SELECT * FROM g UNION SELECT * FROM g2) a ON a.who_id=ab.who_id AND a.position=ab.a JOIN (SELECT * FROM g UNION SELECT * FROM g2) b ON b.who_id=ab.who_id AND b.position=ab.b WHERE a.meaning NOT IN('died','buried') AND a.pk<>b.pk AND NOT(ab.track IN('dated','domicile') AND a.journey IS NOT NULL AND a.journey IS b.journey AND a.sequence IS NOT NULL AND b.sequence IS NOT NULL))
SELECT c.who_id,c.who_kind,c.track,c.ap from_position,c.bp to_position,a.place_text from_place,b.place_text to_place,a.place_id from_place_id,b.place_id to_place_id,a.lat from_lat,a.lon from_lon,b.lat to_lat,b.lon to_lon,a.meaning from_meaning,b.meaning to_meaning,a.date_text from_date,b.date_text to_date,a.date_from from_date_from,a.date_to from_date_to,b.date_from to_date_from,b.date_to to_date_to,c.how,
CASE WHEN a.lat IS NULL OR b.lat IS NULL OR c.how IN('order_unknown','maybe_not_first') OR c.how IN('date_order','from_origin') AND ("""+inside('a','b')+' OR '+inside('b','a')+""") THEN 0 ELSE 1 END draw,c.mid another_stop_may_fall_between,
CASE WHEN b.was_there='legal' OR a.was_there='legal' THEN 'legal' WHEN a.was_there='implied' OR b.was_there='implied' THEN 'implied' WHEN a.was_there='origin' THEN 'origin' ELSE 'stated' END weakest_presence,MIN(COALESCE(a.place_confidence,100),COALESCE(b.place_confidence,100)) lowest_place_confidence,a.meaning_assumed OR b.meaning_assumed meaning_assumed,a.record_id=b.record_id same_record,a.claim_id from_claim_id,b.claim_id to_claim_id,a.source_id from_source_id,b.source_id to_source_id,a.modality from_modality,b.modality to_modality
FROM c JOIN stops a ON a.who_id=c.who_id AND a.position=c.ap JOIN stops b ON b.who_id=c.who_id AND b.position=c.bp"""),
'v_group_moves':('How the people of a group moved, between which places and in which decade of arrival. people is the number the answer rests on: those recorded here, never the size of a movement. A name is an attribution: named_by says whether the period or we gave it.',
 "SELECT q.value group_code,"+voice('q')+" named_by,s.how,s.from_place_id,s.from_place,s.to_place_id,s.to_place,substr(s.to_date_from,1,3)||'0s' decade,COUNT(DISTINCT CASE WHEN s.who_kind='person' THEN s.who_id END) people,COUNT(DISTINCT CASE WHEN s.who_kind='collective' THEN s.who_id END) collectives,s.weakest_presence rests_on,COUNT(DISTINCT s.to_claim_id) claims,GROUP_CONCAT(DISTINCT s.who_id) who_ids FROM route_steps s JOIN claims q ON q.subject=s.who_id AND q.predicate='group' AND q.standing=1 AND q.stance='affirms' WHERE s.how NOT IN('order_unknown','maybe_not_first') GROUP BY 1,2,3,4,5,6,7,8,s.weakest_presence"),
'v_same_place':('POSSIBLE coincidence of two people: same place, dates that overlap. It does not say that they met. same_event = 1 when both took part in one event. Look at place_type (a country is not a meeting place) and at the width of the dates.',
 "WITH g AS MATERIALIZED (SELECT * FROM stops WHERE stands=1 AND who_kind='person' AND was_there IN('stated','implied','legal') AND is_one_of_rival_places=0 AND place_id IS NOT NULL AND date_from IS NOT NULL AND date_to IS NOT NULL) SELECT a.who_id,b.who_id other_id,n.label other,a.place_id,a.place,a.place_type,a.was_there,b.was_there other_was_there,MAX(a.date_from,b.date_from) overlap_from,MIN(a.date_to,b.date_to) overlap_to,a.date_text,b.date_text other_date_text,COALESCE(a.event_id=b.event_id,0) same_event,a.claim_id,b.claim_id other_claim_id,a.source_id,b.source_id other_source_id FROM g a JOIN g b ON b.place_id=a.place_id AND b.who_id<>a.who_id AND a.date_from<=b.date_to AND b.date_from<=a.date_to JOIN entities n ON n.id=b.who_id"),
'v_claims_short':('START HERE to read claims: the same rows as the table claims, one for each, with the names in place of the identifiers and only the columns that nearly every claim has. told_by is the speaker by name, or else by kind. words are those of the document that support the claim, where we have them. also_filled names the other columns of claims that say something in this row, such as coercion or said_in: look them up there by claim_id. What the program supplied by default is not named there. A group is shown by its code: the table groups gives its name. standing = 1 for what can be counted.',
 "SELECT c.id claim_id,c.subject about_id,n.label about,c.predicate,COALESCE(o.label,c.value) what,c.object object_id,CASE WHEN c.object IS NOT NULL THEN c.value END detail,c.term,"+WORDS.replace('{a}','c')+" words,c.date_text,c.place_text,COALESCE("+WHO.replace('{a}','c')+",c.speaker) told_by,"+voice('c')+" voice,c.modality,c.standing,s.shelfmark document,c.page,NULLIF(RTRIM("+'||'.join(f"CASE WHEN c.{k} IS NOT NULL AND COALESCE(c.assumed,'') NOT LIKE '%\"{k}\"%' THEN '{k}, ' ELSE '' END" for k in ALSO)+",', '),'') also_filled FROM claims c JOIN entities n ON n.id=c.subject LEFT JOIN entities o ON o.id=c.object LEFT JOIN sources s ON s.id=c.source_id"),
'v_testimony':('Who said what about whom: every claim whose speaker is known by name, and every accusation. "not named in the report" means that somebody looked.',
 f"SELECT c.speaker_id,{WHO.replace('{a}','c')} speaker_name,c.subject about_id,n.label about,c.predicate,c.value,c.object,o.label object_label,c.said_in,c.on_behalf_of,c.heard_from,c.coercion,c.stance,"+shown('c')+" stance_shown,c.date_text,c.date_said,"+WORDS.replace('{a}','c')+" words,"+ids('c')+" FROM claims c JOIN entities n ON n.id=c.subject LEFT JOIN entities o ON o.id=c.object WHERE c.speaker IS NOT NULL AND c.made_by<>'builder' UNION ALL SELECT c.subject,n.label,c.object,o.label,c.predicate,c.value,NULL,NULL,c.said_in,c.on_behalf_of,c.heard_from,c.coercion,c.stance,"+shown('c')+",c.date_text,c.date_said,"+WORDS.replace('{a}','c')+","+ids('c')+" FROM claims c JOIN entities n ON n.id=c.subject JOIN entities o ON o.id=c.object WHERE c.predicate='accuses'"),
'v_event_persons':('Who took part in each event, and in what role. The number of rows is the number of people NAMED HERE, never the size of the event.',
 "SELECT e.id event_id,e.title_es,e.date_text,c.subject who_id,n.kind who_kind,n.label,c.value role,"+ids('c')+" FROM claims c JOIN events e ON e.id=c.object JOIN entities n ON n.id=c.subject WHERE c.predicate='takes_part_in'"),
'v_event_places':('Every place of every event, with what the place is and who says so.',
 "SELECT e.id event_id,e.title_es,e.reality,c.value place_role,c.place_words,c.place_text,c.place_id,l.name place,l.lat,l.lon,l.radius_km,c.place_confidence,"+ids('c')+" FROM claims c JOIN events e ON e.id=c.subject LEFT JOIN places l ON l.id=c.place_id WHERE c.predicate='occurred_at'"),
'v_event_reach':('Where each event reached: the places that its own record gives (reach = the place role: decided, took_effect, happened…) and, apart, the homes of the people it touched (reach = home_of_person). A home is not a claim about the event: it says where the people judged, helped or punished lived, as their sources give it. Use it to draw a decision on the land it fell on and not only on the seat of the court.',
 "SELECT event_id,place_role reach,place_id,place,place_text,lat,lon,radius_km,NULL person_id,NULL role,claim_id,standing FROM v_event_places UNION ALL SELECT DISTINCT t.object,'home_of_person',h.place_id,l.name,h.place_text,l.lat,l.lon,l.radius_km,t.subject,t.value,h.id,t.standing*h.standing FROM claims t JOIN claims h ON h.subject=t.subject AND h.predicate IN('resides_in','vecino_of') AND COALESCE(h.stance,'affirms')='affirms' JOIN places l ON l.id=h.place_id WHERE t.predicate='takes_part_in' AND t.object LIKE 'E-%' AND t.value IN('accused','convicted','affected','beneficiary','victim','petitioner','defendant','claimant') AND COALESCE(t.stance,'affirms')='affirms'"),
'v_event_versions':('Date, place and reality of each event as each source gives them. Look here when date_disputed, place_disputed or versions_differ is set.',
 "SELECT e.id event_id,e.title_es,c.predicate attribute,CASE c.predicate WHEN 'occurred_on' THEN c.date_text||COALESCE(' to '||c.date_end,'') WHEN 'occurred_at' THEN c.place_text||' ('||c.value||')' ELSE c.value END value,c.date_from,c.date_to,c.date_kind,e.n_versions,"+ids('c')+",c.subject_record version_id FROM claims c JOIN events e ON e.id=c.subject WHERE c.predicate IN('occurred_on','occurred_at','reality_is')"),
'v_sizes':('Every figure that sizes an event or a collective, one row each, with who says it. The last rows are durations worked out from the dates. The number of people named in the database is not here on purpose: it is never the size of an event.',
 "SELECT "+ev('c')+" event_id,CASE WHEN c.subject LIKE 'C-%' THEN c.subject END collective_id,n.label,m.aspect,m.unit,m.per,m.sex,m.part,CASE WHEN c.modality='ordered' THEN 'ordered' ELSE 'documented' END reach,m.quantity_min,m.quantity_max,m.uncertain,m.origin,m.formula,m.amount,m.words,m.our_words,m.id measure_id,"+ids('c')+" FROM measures m JOIN claims c ON c.id=m.claim_id JOIN entities n ON n.id=c.subject UNION ALL SELECT id,NULL,title_es,'duration','day',NULL,NULL,0,CASE WHEN reality='ordered' THEN 'ordered' ELSE 'documented' END,NULL,julianday(date_end_to)-julianday(date_from)+1,0,'calculated','at most: last day - first day + 1',NULL,NULL,NULL,NULL,NULL,source_id,page,status,standing,'deduced','researcher',NULL,'ours' FROM events WHERE date_end_to IS NOT NULL AND date_from IS NOT NULL"),
'v_event_size_range':('For the map and the timeline: one row per event, aspect, unit and reach, from the lowest to the highest figure still standing. state says how to draw it. Every event is here; no_figure means that nobody has ENTERED one: the text of the event may still give a number, and it does not mean that it was small. size_of_a_group_in_it = the recorded size of a collective that took part, one row per role: never add them.',
 "WITH f AS (SELECT * FROM v_sizes WHERE standing=1 AND event_id IS NOT NULL AND aspect<>'population'),z AS (SELECT t.object event_id,'group_that_was_'||t.value aspect,s.unit,s.per,s.sex,s.reach,MIN(COALESCE(s.quantity_min,s.quantity_max)) lo,MAX(COALESCE(s.quantity_max,s.quantity_min)) hi,MAX(s.uncertain) un,COUNT(DISTINCT s.claim_id) n,COUNT(DISTINCT s.source_id) src,GROUP_CONCAT(DISTINCT s.origin) org FROM claims t JOIN v_sizes s ON s.collective_id=t.subject AND s.standing=1 AND s.part=0 WHERE t.predicate='takes_part_in' AND t.standing=1 AND t.subject LIKE 'C-%' GROUP BY t.object,t.value,s.unit,s.per,s.sex,s.reach) SELECT f.event_id,aspect,unit,per,sex,reach,MIN(COALESCE(quantity_min,quantity_max)) lowest,MAX(COALESCE(quantity_max,quantity_min)) highest,MAX(quantity_min IS NULL AND quantity_max IS NOT NULL) open_below,MAX(quantity_min IS NOT NULL AND quantity_max IS NULL) open_above,MAX(uncertain) approximate,COUNT(DISTINCT CASE WHEN COALESCE(quantity_min,quantity_max) IS NOT NULL THEN COALESCE(quantity_min,'')||'-'||COALESCE(quantity_max,'') END) different_figures,COUNT(DISTINCT COALESCE(speaker,'')||COALESCE(speaker_label,source_id)) speakers,COUNT(DISTINCT source_id) sources,GROUP_CONCAT(DISTINCT origin) origins,CASE WHEN COUNT(COALESCE(quantity_min,quantity_max))=0 THEN 'words_only' WHEN COUNT(DISTINCT CASE WHEN COALESCE(quantity_min,quantity_max) IS NOT NULL THEN COALESCE(quantity_min,'')||'-'||COALESCE(quantity_max,'') END)>1 THEN 'rival_figures' WHEN MAX(quantity_max) IS NULL OR MIN(quantity_min) IS NULL OR MIN(quantity_min)<MAX(quantity_max) THEN 'range' ELSE 'one_figure' END state FROM f WHERE part=0 GROUP BY f.event_id,aspect,unit,per,sex,reach UNION ALL SELECT event_id,aspect,unit,per,sex,reach,lo,hi,0,0,un,n,n,src,org,'size_of_a_group_in_it' FROM z UNION ALL SELECT id,NULL,NULL,NULL,NULL,NULL,NULL,NULL,0,0,0,0,0,0,NULL,CASE WHEN id IN(SELECT event_id FROM f WHERE part=1) THEN 'parts_only' ELSE 'no_figure' END FROM events WHERE standing=1 AND id NOT IN(SELECT event_id FROM f WHERE part=0 AND aspect<>'duration') AND id NOT IN(SELECT event_id FROM z)"),
'v_event_share':('Share of a whole, worked out here and never stored: the figure against the whole its speaker gives, or against every figure for the population of the group. Both sides keep their speaker. Same unit only. years_apart is the distance between the event and the population figure: a share over many years apart means little.',
 f"SELECT {ev('c')} event_id,c.id claim_id,m.aspect,m.unit,m.part,m.sex,c.speaker figure_by,{WHO.replace('{a}','c')} figure_name,m.amount,'same claim' whole_by,NULL whole_name,m.out_of whole,ROUND(100.0*m.quantity_min/m.out_of_max,1) share_low,ROUND(100.0*m.quantity_max/m.out_of_min,1) share_high,NULL years_apart,c.source_id figure_source,c.source_id whole_source,c.status FROM measures m JOIN claims c ON c.id=m.claim_id WHERE m.out_of IS NOT NULL AND c.standing=1 UNION ALL SELECT {ev('c')},c.id,m.aspect,m.unit,m.part,m.sex,c.speaker,{WHO.replace('{a}','c')},m.amount,d.speaker,{WHO.replace('{a}','d')},w.amount||' ('||COALESCE(d.date_text,'no date')||')',ROUND(100.0*m.quantity_min/w.quantity_max,1),ROUND(100.0*m.quantity_max/w.quantity_min,1),ABS(CAST(substr(v.date_from,1,4) AS INTEGER)-CAST(substr(d.date_from,1,4) AS INTEGER)),c.source_id,d.source_id,c.status FROM measures m JOIN claims c ON c.id=m.claim_id JOIN claims d ON d.subject=m.out_of_id AND d.predicate='size' AND d.standing=1 JOIN measures w ON w.claim_id=d.id AND w.aspect='population' AND w.unit=m.unit AND w.part=0 AND w.sex IS NULL AND w.id<>m.id LEFT JOIN events v ON v.id={ev('c')} WHERE m.out_of IS NULL AND c.standing=1"),
'v_ties':('Ties between people and collectives, with both names. basis_assumed = 1: the reader did not say how the tie is known, and the program put "written", because readers are told to say it when a tie is inferred; it is so for nearly all of them, so "written" means that nobody declared an inference. possibly_same is left out: it is a doubt about identity, not a tie. A tie that somebody denies is left out too: see v_testimony. kin_only_in_words = 1 when the record of either person names relatives in words that are not entered as people: they are not alone because this list is short.',
 "SELECT c.subject,p.kind subject_kind,p.label subject_label,c.predicate,c.object,q.kind object_kind,q.label object_label,c.value,c.term,c.tie_kind,c.basis,COALESCE(c.assumed LIKE '%basis%',0) basis_assumed,c.probability,c.date_text,c.date_from,c.date_to,c.date_end_to,s.date attested_on,EXISTS(SELECT 1 FROM claims w WHERE w.subject IN(c.subject,c.object) AND w.predicate='other' AND w.value LIKE 'parientes%') kin_only_in_words,"+ids('c')+",c.undermined FROM claims c JOIN entities p ON p.id=c.subject JOIN entities q ON q.id=c.object LEFT JOIN sources s ON s.id=c.source_id WHERE p.kind<>'event' AND q.kind<>'event' AND c.predicate<>'possibly_same' AND COALESCE(c.stance,'')<>'denies'"),
'v_parentage':('Parent and child. probability is empty when nobody estimated it: "written" is not "certain". rivals = how many different people are given for the same place of father or mother, this one included.',
 "SELECT t.subject parent,t.subject_label parent_label,t.object child,t.object_label child_label,t.predicate,t.tie_kind,t.basis,t.basis_assumed,t.probability,CASE WHEN t.basis='inferred' THEN 'inferred' WHEN t.probability IS NOT NULL THEN 'written, identity estimated' ELSE 'written, no estimate' END estimate,(SELECT COUNT(DISTINCT x.subject) FROM claims x WHERE x.object=t.object AND x.predicate=t.predicate AND x.standing=1 AND COALESCE(x.stance,'')<>'denies' AND COALESCE(x.tie_kind,'birth')=COALESCE(t.tie_kind,'birth')) rivals,t.modality,t.status,t.standing,t.speaker,t.speaker_label,t.voice,t.claim_id,t.source_id,t.page FROM v_ties t WHERE t.predicate IN('father_of','mother_of')"),
'v_group_claims':('Every time somebody applies a group name to a person or collective: who says it, when, with what force and why. voice: period, period_as_reported (we have it through a catalogue or study), modern, ours, not_recorded. words_by says who wrote the words we have: archive_staff beside a speaker of the period means that an indexer reports what that person wrote. stance_shown is the stance to show and to count: not_stated = no reader said whether the speaker affirms the name, and the affirms kept in stance was supplied by the program; our_filing = nobody says it, it is where we file one of our own collectives.',
 "SELECT c.subject who_id,p.kind who_kind,p.label,c.value group_code,c.term,c.term_unconfirmed,c.contrast,c.stance,"+shown('c')+" stance_shown,c.assumed,c.date_text,c.date_from,c.date_said,c.coercion,c.grounds,c.heard_from,c.alternative_reading,c.probability,c.basis,c.said_in,"+WORDS.replace('{a}','c')+" words,(SELECT GROUP_CONCAT(DISTINCT t.words_by) FROM passage_links k JOIN passages t ON t.id=k.passage_id WHERE k.claim_id=c.id AND k.relation IN('supports','not_judged')) words_by,"+ids('c')+",c.undermined,c.evidence FROM claims c JOIN entities p ON p.id=c.subject WHERE c.predicate='group'"),
'v_terms':('Words used for each group, by whose word it is. Rows with no group_code are the other words that class a person (called): Old Christian, neighbour of good name, of sound mind. Only words found inside a quotation, and only from speakers who do not deny them; what they oppose to it is in contrast. first_applied_here is the first time the word is APPLIED TO SOMEBODY in this database; the word may stand earlier in a passage or a law: look for it in passages.text too (example query "First time a word is seen"). stances are the ones to show, as in stance_shown of v_group_claims: not_stated = the program had supplied affirms.',
 f"SELECT c.term,CASE WHEN c.predicate='group' THEN c.value END group_code,{voice('c')} voice,COUNT(*) n,COUNT(DISTINCT c.source_id) sources,MIN(c.date_from) first_applied_here,MAX(c.date_from) last_applied_here,GROUP_CONCAT(DISTINCT c.speaker) speakers,GROUP_CONCAT(DISTINCT {shown('c')}) stances FROM claims c WHERE c.predicate IN('group','called') AND c.term IS NOT NULL AND c.standing=1 AND COALESCE(c.stance,'affirms')<>'denies' GROUP BY 1,2,3"),
'v_group_counts':('People behind each group name, by who applies it. word_not_copied = somebody of the period says it, but the word itself has not been copied: do not quote it. Counts say what was read, not how common anything was. One person can be in several columns.',
 f"SELECT c.value group_code,g.name_en,g.name_es,COUNT(DISTINCT c.subject) people_named_here,COUNT(DISTINCT CASE WHEN {voice('c')}='period' AND c.term IS NOT NULL THEN c.subject END) named_by_the_period_with_its_word,COUNT(DISTINCT CASE WHEN {voice('c')}='period' AND c.term IS NULL THEN c.subject END) by_the_period_word_not_copied,COUNT(DISTINCT CASE WHEN {voice('c')}='period_as_reported' AND c.term IS NOT NULL THEN c.subject END) period_as_reported_with_its_word,COUNT(DISTINCT CASE WHEN {voice('c')}='period_as_reported' AND c.term IS NULL THEN c.subject END) period_as_reported_word_not_copied,COUNT(DISTINCT CASE WHEN {voice('c')}='modern' THEN c.subject END) named_by_scholars_or_catalogues,COUNT(DISTINCT CASE WHEN {voice('c')}='ours' THEN c.subject END) named_by_us,COUNT(DISTINCT CASE WHEN {voice('c')}='not_recorded' THEN c.subject END) speaker_not_recorded,(SELECT COUNT(*) FROM (SELECT d.subject FROM claims d WHERE d.predicate='group' AND d.value=c.value AND d.standing=1 AND d.stance='affirms' AND d.subject LIKE 'P-%' GROUP BY d.subject HAVING SUM(d.speaker NOT IN('researcher','scholar','cataloguer'))=0)) only_by_us_or_scholars,COUNT(DISTINCT c.source_id) sources,COUNT(DISTINCT c.batch) batches,COUNT(*) claims,SUM(COALESCE(c.assumed LIKE '%stance%',0)) stance_assumed FROM claims c JOIN persons p ON p.id=c.subject LEFT JOIN groups g ON g.code=c.value WHERE c.predicate='group' AND c.stance='affirms' AND c.standing=1 GROUP BY c.value"),
'v_cases':('Charges, endings, punishments and harms in one list, one row each: who, sex, office, date, who says it. measure = offence, outcome, penalty or harm; denied_offence and the like are what somebody says did NOT happen: never count them as charges. office comes from decided_by or, if empty, from whoever judged the case (office_basis says which: stated, judge_in_the_case or seat_only, where all we know is the town of the court). threatened_penalty is what a law or order says will be done, to nobody in particular. conditional_penalty was ordered against somebody only if something happens, such as breaking the banishment: count it apart, because nothing here says that it was carried out. Saved also as the table cases, the same rows and faster. papers_of is the archive series that tells it: it is not the court that decided, but it is known for nearly every row. event_found_by_us = 1: the claim names no event, and it is the only case of that person in that document.',
 cases('offence','offences','code',"NULL amount,NULL quantity_min,NULL quantity_max,NULL unit,d.degree detail,NULL joint,d.derived","d.words,d.our_words")+' UNION ALL '+cases('outcome','outcomes','code',"NULL,NULL,NULL,NULL,d.date_text,NULL,d.derived","d.words,d.our_words")+' UNION ALL '+cases('penalty','penalties','kind',"d.amount,d.quantity_min,d.quantity_max,d.unit,d.state,d.joint,d.derived","d.words,d.our_words")+' UNION ALL '+cases('harm','harms','code',"NULL,NULL,NULL,NULL,NULL,NULL,0","d.words,d.our_words")),
'v_money':('Every sum with who says it, for whom, when and from which source. Rival statements of one sum are rival rows: do not add them. To add up, take standing = 1, part = 0, one system, one unit, one kind, one speaker per case, and count each joint key once.',
 "SELECT m.*,c.subject who_id,n.kind who_kind,n.label who_label,COALESCE(m.of_sex,p.sex,k.sex,'not recorded') sex,c.predicate,"+ev('c')+" event_id,c.value,c.date_text,c.date_from,c.date_to,"+ids('c').replace('c.id claim_id,','')+",c.batch FROM money m JOIN claims c ON c.id=m.claim_id JOIN entities n ON n.id=c.subject LEFT JOIN persons p ON p.id=c.subject LEFT JOIN collectives k ON k.id=c.subject"),
'v_initiatives':('What people and collectives we follow started themselves: petitions, complaints, claims, protection. Background figures are left out. Being the author of an act of violence is not here.',
 "SELECT n.id who_id,n.kind,n.label,COALESCE(p.level,k.level) level,COALESCE(p.sex,k.sex,'not recorded') sex,c.value role,e.id event_id,e.title_es,e.type,e.date_text,e.response,"+ids('c')+" FROM claims c JOIN events e ON e.id=c.object JOIN entities n ON n.id=c.subject LEFT JOIN persons p ON p.id=n.id LEFT JOIN collectives k ON k.id=n.id WHERE c.predicate='takes_part_in' AND c.standing=1 AND e.standing=1 AND c.value IN('petitioner','complainant','claimant','protector') AND COALESCE(p.level,k.level,'main')<>'background'"),
'v_same_institution':('Pairs of people recorded in the same institution at overlapping dates, once each. Same place; contact not documented.',
 "SELECT a.object collective_id,k.description_es,a.subject person_a,b.subject person_b,MIN(a.date_text) dates_a,MIN(b.date_text) dates_b,MIN(a.id) claim_a,MIN(b.id) claim_b,MIN(a.source_id) source_a,MIN(b.source_id) source_b FROM claims a JOIN claims b ON b.object=a.object AND b.predicate='stays_in' AND a.subject<b.subject AND b.standing=1 JOIN collectives k ON k.id=a.object WHERE a.predicate='stays_in' AND a.standing=1 AND a.date_from<=COALESCE(b.date_end_to,b.date_to) AND b.date_from<=COALESCE(a.date_end_to,a.date_to) GROUP BY a.object,a.subject,b.subject"),
'v_co_accused':('Pairs of people accused in the same case, once each. It does not show that they knew each other.',
 "SELECT a.object event_id,a.subject person_a,b.subject person_b,MIN(a.id) claim_a,MIN(b.id) claim_b,MIN(a.source_id) source_a,MIN(b.source_id) source_b FROM claims a JOIN claims b ON b.object=a.object AND a.subject<b.subject AND b.predicate='takes_part_in' AND b.standing=1 AND b.value IN('accused','convicted') JOIN persons p ON p.id=a.subject JOIN persons q ON q.id=b.subject WHERE a.predicate='takes_part_in' AND a.standing=1 AND a.value IN('accused','convicted') GROUP BY a.object,a.subject,b.subject"),
'v_by_sex_and_group':('Women and men who carry the same name, compared: charges, endings, punishments, harms, money and situations, each with its denominator, one reading area at a time. people_with_the_name = everybody of that sex who carries it in this database; sources_on_them = documents behind them. named_by says whose label it is. area = the reading campaign through which the person first came in: compare women and men inside one area, because we read different documents in each. Fewer women in the documents does not mean that fewer women were affected.',
 f"WITH g AS (SELECT DISTINCT c.subject,c.value group_code,CASE WHEN {voice('c')} IN('period','period_as_reported') THEN 'period' WHEN {voice('c')}='not_recorded' THEN 'not_recorded' ELSE 'ours_or_modern' END named_by FROM claims c WHERE c.predicate='group' AND c.stance='affirms' AND c.standing=1),s AS (SELECT p.id,p.sex,(SELECT MIN(rtrim(rtrim(r.batch,'0123456789'),'-')) FROM records r WHERE r.person_id=p.id) area FROM persons p UNION ALL SELECT k.id,k.sex,(SELECT MIN(rtrim(rtrim(r.batch,'0123456789'),'-')) FROM versions r WHERE r.entity_id=k.id) FROM collectives k),t AS (SELECT g.group_code,g.named_by,s.area,COALESCE(s.sex,'not recorded') sex,COUNT(DISTINCT g.subject) people,COUNT(DISTINCT c.source_id) sources FROM g JOIN s ON s.id=g.subject JOIN claims c ON c.subject=g.subject AND c.standing=1 GROUP BY 1,2,3,4),z AS (SELECT measure,code,who_id subject,claim_id,source_id,modality,derived,standing FROM v_cases UNION ALL SELECT 'money',kind||COALESCE(' '||direction,''),who_id,claim_id,source_id,modality,0,standing FROM v_money UNION ALL SELECT 'situation',q.code,c.subject,c.id,c.source_id,c.modality,0,c.standing FROM claim_codes q JOIN claims c ON c.id=q.claim_id) SELECT g.group_code,g.named_by,s.area,z.measure,z.code,z.modality,COALESCE(s.sex,'not recorded') sex,COUNT(DISTINCT z.subject) people_named_here,t.people people_with_the_name,COUNT(DISTINCT z.source_id) sources,t.sources sources_on_them,SUM(z.derived) unchecked_rows FROM z JOIN g ON g.subject=z.subject JOIN s ON s.id=z.subject JOIN t ON t.group_code=g.group_code AND t.named_by=g.named_by AND t.sex=COALESCE(s.sex,'not recorded') AND t.area IS s.area WHERE z.standing=1 GROUP BY 1,2,3,4,5,6,7"),
'v_kin_without_the_name':('Kin of people who carry a group name, who do not carry it themselves in anything we have read. Wives known only through their husbands are here. It does NOT say that the name belonged to them.',
 "SELECT DISTINCT g.value group_code,"+voice('g')+" named_by,t.subject kin_id,k.label kin,COALESCE(k.sex,'not recorded') sex,t.predicate,t.object named_id,t.id claim_id,t.source_id,t.status,t.speaker FROM (SELECT id,subject,predicate,object,source_id,status,speaker FROM claims WHERE standing=1 AND predicate IN('father_of','mother_of','spouse_of','partner_of','betrothed_to','sibling_of','relative_of') UNION ALL SELECT id,object,'(of) '||predicate,subject,source_id,status,speaker FROM claims WHERE standing=1 AND predicate IN('father_of','mother_of','spouse_of','partner_of','betrothed_to','sibling_of','relative_of')) t JOIN claims g ON g.subject=t.object AND g.predicate='group' AND g.stance='affirms' AND g.standing=1 JOIN persons k ON k.id=t.subject WHERE NOT EXISTS(SELECT 1 FROM claims x WHERE x.subject=t.subject AND x.predicate='group' AND x.value=g.value AND x.standing=1)"),
'v_group_bases':('ON WHAT BASIS EACH SPEAKER DEFINES A GROUP, one row for each basis. said_by tells the speaker of the document (speaker) from a modern scholar or cataloguer (modern) and from us (us): never count them together. words is empty where only a code was noted, before December 2026. A name without a row has no basis noted yet: that is not the same as a speaker who gives none.',
 "SELECT 'group_bases' found_in,COALESCE(g.claim_id,g.event_id,g.argument_id) ref_id,g.group_code,g.group_named,g.basis,g.told,g.use,g.words,g.speaker,CASE WHEN g.speaker IN ('cataloguer','scholar') THEN 'modern' ELSE 'speaker' END said_by,g.sure,COALESCE(c.date_from,e.date_from,t.date_from) date_from,COALESCE(c.date_to,e.date_to,t.date_to) date_to,g.source_id FROM group_bases g LEFT JOIN claims c ON c.id=g.claim_id LEFT JOIN events e ON e.id=g.event_id LEFT JOIN arguments a ON a.id=g.argument_id LEFT JOIN argument_texts t ON t.id=a.text_id WHERE COALESCE(c.standing,e.standing,1)=1 UNION ALL SELECT 'claims',c.id,c.value,c.term,j.value,NULL,CASE WHEN c.stance IN ('denies','disputes_grounds') THEN 'in_a_denial' END,NULL,c.speaker,CASE WHEN c.speaker='researcher' OR c.modality='deduced' THEN 'us' WHEN c.speaker IN ('cataloguer','scholar') THEN 'modern' ELSE 'speaker' END,NULL,c.date_from,c.date_to,c.source_id FROM claims c,json_each(c.grounds) j WHERE c.predicate='group' AND c.standing=1 AND NOT EXISTS(SELECT 1 FROM group_bases g WHERE g.claim_id=c.id AND g.basis=j.value) UNION ALL SELECT 'event_impacts',i.event_id,i.group_code,NULL,j.value,NULL,NULL,NULL,i.speaker,CASE WHEN i.speaker='researcher' OR i.speaker IS NULL THEN 'us' WHEN i.speaker IN ('cataloguer','scholar') THEN 'modern' ELSE 'speaker' END,NULL,e.date_from,e.date_to,e.source_id FROM event_impacts i JOIN events e ON e.id=i.event_id,json_each(i.grounds) j WHERE i.group_code IS NOT NULL AND e.standing=1"),
'v_basis_readings':('HOW OFTEN THE WORDS SAY ON WHAT BASIS, one row for each mention of a group that was read for this. Count silent as an answer. A mention that is not here was not read: never count it as silent. bases holds the grounds found, with what the speaker does with each. Several rows can rest on the same words: count said_in to count each statement once. These are the documents somebody kept and we read, not all that were said.',
 "SELECT COALESCE(r.claim_id,r.event_id,r.argument_id) ref_id,COALESCE(r.same_words_as,r.claim_id,r.event_id,r.argument_id) said_in,CASE WHEN r.claim_id IS NOT NULL THEN 'claim' WHEN r.event_id IS NOT NULL THEN 'event' ELSE 'argument' END kind,r.group_code,COALESCE(r.group_named,c.term) group_named,r.result,r.words_seen,(SELECT group_concat(DISTINCT g.basis||':'||g.use) FROM group_bases g WHERE COALESCE(g.claim_id,g.event_id,g.argument_id)=COALESCE(r.same_words_as,r.claim_id,r.event_id,r.argument_id)) bases,c.stance,c.speaker,CASE WHEN c.speaker IN ('cataloguer','scholar') THEN 'modern' WHEN c.speaker='researcher' THEN 'us' ELSE 'speaker' END said_by,COALESCE(c.date_from,e.date_from,t.date_from) date_from,COALESCE(c.date_to,e.date_to,t.date_to) date_to,r.source_id,r.note FROM basis_readings r LEFT JOIN claims c ON c.id=r.claim_id LEFT JOIN events e ON e.id=r.event_id LEFT JOIN arguments a ON a.id=r.argument_id LEFT JOIN argument_texts t ON t.id=a.text_id WHERE COALESCE(c.standing,e.standing,1)=1"),
'v_basis_name_consequence':('FROM THE GROUND TO THE NAME AND TO WHAT FOLLOWS, one row for each consequence and each basis of the same name said in the same place. tied_by = document when the document itself ties that ground to the consequence; us when only we set the two side by side; empty when no basis of that name was noted there. Rows multiply when a text has several of each: count consequence_id, never rows.',
 "SELECT k.id consequence_id,k.group_code,k.group_named,b.basis,b.words basis_words,b.told basis_told,b.use basis_use,k.basis_words ground_in_the_consequence,CASE WHEN b.basis IS NULL THEN NULL WHEN k.basis_words IS NOT NULL AND (instr(b.words,k.basis_words) OR instr(k.basis_words,b.words)) THEN 'document' ELSE 'us' END tied_by,k.domain,k.direction,k.words consequence_words,k.told consequence_told,k.stance,k.even_if,k.undoes_id,k.speaker,k.speaker_name,b.speaker_name basis_speaker_name,k.source_id,k.page FROM group_consequences k LEFT JOIN arguments ka ON ka.id=k.argument_id LEFT JOIN claims kc ON kc.id=k.claim_id LEFT JOIN events ke ON ke.id=k.event_id LEFT JOIN (SELECT g.*,ga.text_id FROM group_bases g LEFT JOIN arguments ga ON ga.id=g.argument_id) b ON (b.claim_id=k.claim_id OR b.event_id=k.event_id OR b.text_id=ka.text_id) AND (b.group_code=k.group_code OR b.group_named=k.group_named) WHERE COALESCE(kc.standing,ke.standing,1)=1"),
'v_group_attributes':('WHAT IS SAID OF THOSE WHO BEAR A NAME, in the documents and in literature, one row for each trait and group. level tells them apart: never add them up, for a character of a novel is not a witness. stance is what that speaker does with the trait; it says nothing of whether it was true.',
 "SELECT 'documents' level,COALESCE(g.claim_id,g.event_id,g.argument_id) ref_id,g.group_code,g.group_named,g.what_es,g.what_en,g.words,g.stance,g.of_whom,g.speaker,g.speaker_name,g.source_id,NULL work_id,g.page,g.sure FROM group_attributes g LEFT JOIN claims c ON c.id=g.claim_id LEFT JOIN events e ON e.id=g.event_id WHERE COALESCE(c.standing,e.standing,1)=1 UNION ALL SELECT 'literature',p.id,j.value,p.group_named,json_extract(a.value,'$.what_es'),json_extract(a.value,'$.what_en'),json_extract(a.value,'$.words'),json_extract(a.value,'$.stance'),json_extract(a.value,'$.of_whom'),p.voice_in_work,COALESCE(h.name,p.speaker_es),(SELECT q.source_id FROM passages q WHERE q.id=p.passage_id),p.work_id,w.page,p.sure FROM portrayals p JOIN json_each(p.attributes) a LEFT JOIN json_each(p.groups) j LEFT JOIN characters h ON h.id=p.speaker_id LEFT JOIN work_passages w ON w.id=p.passage_id"),
'v_denials':('WHAT IS DENIED, in four kinds that must not be mixed: name (the name does not apply), ground (the reason given for the name), trait (the name stands, and what is said of those who bear it is rejected), treatment (what should follow from the name is rejected). level tells documents from literature. A denial is somebody\'s word, and shows neither that they were nor that they were not.',
 "SELECT 'documents' level,CASE c.stance WHEN 'denies' THEN 'name' ELSE 'ground' END denied,c.id ref_id,c.value group_code,COALESCE(c.term,c.term_unconfirmed) group_named,c.contrast put_in_its_place,(SELECT MAX(l.words) FROM passage_links l WHERE l.claim_id=c.id) words,NULL of_whom,c.speaker,c.source_id,NULL work_id,c.date_from FROM claims c WHERE c.predicate='group' AND c.standing=1 AND c.stance IN ('denies','disputes_grounds') UNION ALL SELECT 'documents','ground',COALESCE(g.claim_id,g.event_id,g.argument_id),g.group_code,g.group_named,NULL,g.words,NULL,g.speaker,g.source_id,NULL,COALESCE(c.date_from,e.date_from,t.date_from) FROM group_bases g LEFT JOIN claims c ON c.id=g.claim_id LEFT JOIN events e ON e.id=g.event_id LEFT JOIN arguments a ON a.id=g.argument_id LEFT JOIN argument_texts t ON t.id=a.text_id WHERE g.use='rejected' AND COALESCE(c.standing,e.standing,1)=1 UNION ALL SELECT 'documents','treatment',k.id,k.group_code,k.group_named,NULL,k.words,NULL,k.speaker,k.source_id,NULL,COALESCE(c.date_from,e.date_from,t.date_from) FROM group_consequences k LEFT JOIN claims c ON c.id=k.claim_id LEFT JOIN events e ON e.id=k.event_id LEFT JOIN arguments a ON a.id=k.argument_id LEFT JOIN argument_texts t ON t.id=a.text_id WHERE k.stance='contested' AND COALESCE(c.standing,e.standing,1)=1 UNION ALL SELECT v.level,'trait',v.ref_id,v.group_code,v.group_named,NULL,v.words,v.of_whom,v.speaker,v.source_id,v.work_id,NULL FROM v_group_attributes v WHERE v.stance='denied' UNION ALL SELECT 'literature','name',p.id,j.value,p.group_named,NULL,p.words,NULL,p.voice_in_work,(SELECT q.source_id FROM passages q WHERE q.id=p.passage_id),p.work_id,NULL FROM portrayals p LEFT JOIN json_each(p.groups) j WHERE p.name_use='denied' UNION ALL SELECT 'literature','ground',p.id,j.value,p.group_named,NULL,json_extract(b.value,'$.words'),NULL,p.voice_in_work,(SELECT q.source_id FROM passages q WHERE q.id=p.passage_id),p.work_id,NULL FROM portrayals p JOIN json_each(p.bases) b LEFT JOIN json_each(p.groups) j WHERE json_extract(b.value,'$.use')='rejected'"),
'v_sex_as_reason':('Where a speaker gives being a woman or a man as a reason, with the other reasons beside it; and where somebody argues that it was one (gender_reading). found_in tells them apart. case_id groups rows from one case.',
 "SELECT CASE c.predicate WHEN 'gender_reading' THEN 'argument' ELSE 'claim' END found_in,COALESCE("+ev('c')+",c.source_id) case_id,c.subject who_id,c.predicate what,c.value,c.grounds,c.stance,"+WORDS.replace('{a}','c')+" words,c.evidence evidence,"+ids('c')+" FROM claims c WHERE (c.grounds LIKE '%\"sex\"%' OR c.predicate='gender_reading') AND c.standing=1 UNION ALL SELECT 'impact',i.event_id,NULL,i.domain,i.direction,i.grounds,NULL,(SELECT GROUP_CONCAT(k.words,' // ') FROM passage_links k WHERE k.event_id=e.id AND k.impact=1),CASE WHEN EXISTS(SELECT 1 FROM unverified_quotes u WHERE u.event_id=e.id) THEN 'quote_unverified' WHEN EXISTS(SELECT 1 FROM passage_links k WHERE k.event_id=e.id AND k.impact=1) THEN 'transcribed' ELSE 'no_transcription_yet' END,i.id,e.source_id,e.page,e.status,e.standing,i.basis,i.speaker,NULL,"+voice('i').replace('i.method','e.method')+" FROM event_impacts i JOIN events e ON e.id=i.event_id WHERE (i.grounds LIKE '%\"sex\"%' OR i.applies_to_sex IS NOT NULL) AND e.standing=1"),
'v_claim_evidence':('Each claim beside the words it rests on, in the whole passage and in the part that matters, with where they stand, whether they were read again and which reading is preferred. Start here to check a claim.',
 "SELECT c.id claim_id,p.label subject_label,c.subject,c.predicate,c.object,c.value,c.status,c.standing,c.undermined,c.evidence,c.speaker,c.page claim_page,k.relation,k.words,t.text passage,t.words_by,t.words_by_basis,t.read_from,(SELECT GROUP_CONCAT(COALESCE(w.page,'no page'),' | ') FROM passage_locations w WHERE w.passage_id=t.id) pages,(SELECT MIN(w.image_from) FROM passage_locations w WHERE w.passage_id=t.id) image_from,(SELECT GROUP_CONCAT(x.result||COALESCE(': '||x.differing_words,''),' | ') FROM passage_checks x WHERE t.id IN(x.passage_id,x.second_passage_id)) read_again,(SELECT y.text FROM passage_checks x JOIN passages y ON y.id=x.preferred_passage_id WHERE t.id IN(x.passage_id,x.second_passage_id) AND x.preferred_passage_id<>t.id ORDER BY x.checked_on DESC LIMIT 1) better_reading,s.id source_id,s.shelfmark,s.title,s.url,t.report,t.id passage_id FROM claims c JOIN entities p ON p.id=c.subject LEFT JOIN passage_links k ON k.claim_id=c.id LEFT JOIN passages t ON t.id=k.passage_id LEFT JOIN sources s ON s.id=c.source_id"),
'v_to_transcribe':('What is missing in the source layer, document by document: claims whose words nobody has copied, quotations to confirm, and claims read in an image with no page. Those with most claims first.',
 "SELECT s.id source_id,s.shelfmark,s.title,s.type,s.url,COUNT(*) claims,SUM(c.evidence='no_transcription_yet') without_words,SUM(c.evidence='quote_unverified') quotes_to_confirm,SUM(c.page IS NULL AND c.method IN('image','blind_rereading')) image_claims_without_page FROM claims c JOIN sources s ON s.id=c.source_id WHERE c.standing=1 AND c.made_by<>'builder' AND (c.evidence IN('no_transcription_yet','quote_unverified') OR c.page IS NULL AND c.method IN('image','blind_rereading')) GROUP BY s.id ORDER BY claims DESC"),
'v_sources':('Each document with how close we have come to it, whether somebody contests it, and what rests on it: documents, literature, studies and catalogues alike, told apart by role and type. work_ids: the literary works that it carries, and work_written when they were written or first printed, for date is the year of the copy that we opened. A document with no claims and no work was read and gave nothing.',
 "SELECT s.*,CASE WHEN SUM(c.method IN('image','blind_rereading'))>0 THEN 'image' WHEN SUM(c.method IN('htr','ocr'))>0 THEN 'text' WHEN SUM(c.method='study')>0 THEN 'through_study' WHEN COUNT(c.id)>0 THEN 'catalogue_only' WHEN EXISTS(SELECT 1 FROM work_editions w WHERE w.source_id=s.id AND w.read_from='image') THEN 'image' WHEN EXISTS(SELECT 1 FROM work_editions w WHERE w.source_id=s.id) THEN 'text' END access,(SELECT GROUP_CONCAT(r.kind||COALESCE(' ('||r.speaker||')','')) FROM source_remarks r WHERE r.source_id=s.id AND r.kind IN('forged','altered','misdated','authorship')) contested,(SELECT r.other_source_id FROM source_remarks r WHERE r.source_id=s.id AND r.kind='copy' LIMIT 1) copy_of,COUNT(c.id) claims,(SELECT COUNT(*) FROM passages t WHERE t.source_id=s.id) passages,(SELECT GROUP_CONCAT(DISTINCT w.work_id) FROM work_editions w WHERE w.source_id=s.id) work_ids,(SELECT GROUP_CONCAT(DISTINCT COALESCE(k.written,k.first_printed)) FROM work_editions w JOIN works k ON k.id=w.work_id WHERE w.source_id=s.id) work_written FROM sources s LEFT JOIN claims c ON c.source_id=s.id GROUP BY s.id"),
'v_untranslated':('Free Spanish texts that a page would show and that have no English yet, by field. n = different texts.',
 "SELECT f.field,COUNT(DISTINCT f.t) n,COUNT(DISTINCT CASE WHEN t.text_es IS NULL AND f.en IS NULL THEN f.t END) without_english FROM (SELECT 'claims.value: '||predicate field,value t,NULL en FROM claims WHERE standing=1 AND value IS NOT NULL AND predicate IN('testimony','other','custom','health','appearance','dress','language','property','sentence','charged_with','condition','gender_reading','marital_status','occupation','called') UNION ALL SELECT 'events.title_es',title_es,title_en FROM events UNION ALL SELECT 'events.description_es',description_es,description_en FROM events UNION ALL SELECT 'collectives.description_es',description_es,description_en FROM collectives UNION ALL SELECT 'persons.summary_es',summary_es,summary_en FROM persons WHERE summary_es IS NOT NULL UNION ALL SELECT 'persons.life_story_es',life_story_es,life_story_en FROM persons WHERE life_story_es IS NOT NULL) f LEFT JOIN translations t ON t.text_es=f.t AND t.kind='ours' GROUP BY 1"),
'v_joins':('Each joining of records, with its probability and who decided it. For the doubt along a path, use tools/path_doubt.py.',
 "SELECT d.id decision_id,d.type,a.value record_a,b.value record_b,d.probability,d.author,d.decided_on,d.reason FROM decisions d JOIN json_each(d.data,'$.ids') a JOIN json_each(d.data,'$.ids') b ON b.key=a.key+1 WHERE d.in_force=1 AND d.type IN('same_person','same_event','same_collective')"),
}
# --- joined lives: the same stops and steps, with the persons of one life in one order
import re as _re
_C='who_kind order_from meaning was_there stance date_text date_from date_to began_by date_kind date_said sequence duration journey place_words place_text place_id place place_type lat lon radius_km place_confidence is_one_of_rival_places meaning_assumed event_id place_claim_id record_id batch claim_id source_id page status standing modality speaker speaker_label voice stands undermined'.split()
VIEWS['v_six_questions']=('One row for each event, question and answer: 1 set_apart_by_institution, 2 set_apart_by_community, 3 own_name (a participant accepts a name, in the document that puts them in the event), 4 name_refused (the same, denying it or its grounds), 5 took_part_or_let_in (admitted, recognised, exempted, or a wage, trade, loan, rent, dowry or annuity), 6 neither. Every event has at least six rows, so count events with COUNT(DISTINCT event_id), never rows. not_stated means that nothing here answers the question, and never no. In 1 and 2, either (a guild or confraternity), other_author (an owner, an employer, other) and author_not_stated stand under both questions: do not add 1 and 2. yes_under_constraint: coercion is filled. In 6 there is no yes, because a program cannot tell: nothing_recorded (concerns = life) or only_a_name (only a name and no effect: somebody has to read it). found_in and ref_id lead to the row that answers',
 "WITH effects AS ( SELECT i.event_id, i.id AS ref_id, i.group_code, i.mechanism, i.agent, i.agent_kind, CASE WHEN i.agent_kind IS NULL OR i.agent_kind = 'not_stated' THEN 'author_not_stated' WHEN i.agent_kind = 'guild_or_confraternity' THEN 'either' WHEN i.agent_kind IN ('crown','court','inquisition','church','town_council','army_or_police') THEN 'institution' WHEN i.agent_kind IN ('neighbours','kin') THEN 'community' ELSE 'other_author' END AS side FROM event_impacts i JOIN events e ON e.id = i.event_id WHERE i.direction IN ('worsens','mixed') AND i.mechanism IS NOT NULL AND i.mechanism <> 'disaster' AND e.standing = 1 AND e.concerns = 'marginalisation' ), own_words AS ( SELECT DISTINCT p.event_id, g.claim_id AS ref_id, g.group_code, g.stance, g.coercion FROM v_event_persons p JOIN v_group_claims g ON g.who_id = p.who_id AND g.source_id = p.source_id WHERE p.standing = 1 AND g.standing = 1 AND g.speaker = 'self' AND g.stance IN ('affirms','denies','disputes_grounds') ), answers AS ( SELECT event_id, 1 AS question, CASE side WHEN 'institution' THEN 'yes' ELSE side END AS answer, 'event_impacts' AS found_in, ref_id, group_code, mechanism AS detail, agent, agent_kind FROM effects WHERE side <> 'community' UNION ALL SELECT event_id, 2, CASE side WHEN 'community' THEN 'yes' ELSE side END, 'event_impacts', ref_id, group_code, mechanism, agent, agent_kind FROM effects WHERE side <> 'institution' UNION ALL SELECT event_id, 3, CASE WHEN coercion IS NULL THEN 'yes' ELSE 'yes_under_constraint' END, 'claims', ref_id, group_code, stance, NULL, NULL FROM own_words WHERE stance = 'affirms' UNION ALL SELECT event_id, 4, CASE WHEN coercion IS NULL THEN 'yes' ELSE 'yes_under_constraint' END, 'claims', ref_id, group_code, stance, NULL, NULL FROM own_words WHERE stance <> 'affirms' UNION ALL SELECT i.event_id, 5, 'yes', 'event_impacts', i.id, i.group_code, i.mechanism, i.agent, i.agent_kind FROM event_impacts i WHERE i.direction IN ('eases','mixed') AND i.mechanism IN ('admit','recognise','exempt') UNION ALL SELECT m.event_id, 5, 'yes', 'money', m.claim_id, NULL, m.kind, NULL, NULL FROM v_money m WHERE m.event_id IS NOT NULL AND m.standing = 1 AND m.kind IN ('wage','trade','loan','rent','dowry','annuity') UNION ALL SELECT e.id, 6, 'nothing_recorded', 'events', e.id, NULL, 'concerns = life', NULL, NULL FROM events e WHERE e.concerns = 'life' UNION ALL SELECT e.id, 6, 'only_a_name', 'events', e.id, NULL, e.concerns_because, NULL, NULL FROM events e WHERE e.concerns = 'marginalisation' AND NOT EXISTS (SELECT 1 FROM json_each(e.concerns_because) j WHERE j.value NOT IN ('name_in_source','name_our_reading')) AND NOT EXISTS (SELECT 1 FROM event_impacts i WHERE i.event_id = e.id) ), questions(question, asks) AS (VALUES (1,'set_apart_by_institution'),(2,'set_apart_by_community'),(3,'own_name'), (4,'name_refused'),(5,'took_part_or_let_in'),(6,'neither')) SELECT e.id AS event_id, e.title_es, q.question, q.asks, COALESCE(a.answer, 'not_stated') AS answer, a.found_in, a.ref_id, a.group_code, a.detail, a.agent, a.agent_kind FROM events e CROSS JOIN questions q LEFT JOIN answers a ON a.event_id = e.id AND a.question = q.question WHERE e.standing = 1")
VIEWS['v_group_reading']=('For each group and each voice that gives the name (named_by): how many sources give it, how each was read at best (on image, in automatic text, or sources_not_opened = known only through a study, a catalogue, an index or a search), and how many people and collectives carry it. NEVER add rows: one source and one person can stand under several voices. Sources, passages, people and collectives are four measures. passages_in_those_sources counts all their copied passages, not only those with the name. first_date and last_date are the dates of the names, not the span of the group. More sources for one group may only mean that more was kept, put online or read. Always show named_by',
 "WITH rank AS ( SELECT source_id, MIN(CASE WHEN method IN ('image','blind_rereading') THEN 1 WHEN method IN ('htr','ocr') THEN 2 ELSE 3 END) AS way FROM claims WHERE standing = 1 AND source_id IS NOT NULL GROUP BY source_id ), named AS ( SELECT g.group_code, g.voice AS named_by, g.source_id, g.who_id, g.who_kind, g.date_from, r.way FROM v_group_claims g LEFT JOIN rank r ON r.source_id = g.source_id WHERE g.standing = 1 AND g.stance = 'affirms' ), words AS ( SELECT n.group_code, n.named_by, COUNT(DISTINCT p.id) AS passages FROM (SELECT DISTINCT group_code, named_by, source_id FROM named) n JOIN passages p ON p.source_id = n.source_id AND p.edition_id IS NULL GROUP BY n.group_code, n.named_by ) SELECT n.group_code, n.named_by, COUNT(DISTINCT n.source_id) AS sources, COUNT(DISTINCT CASE WHEN n.way = 1 THEN n.source_id END) AS sources_read_on_image, COUNT(DISTINCT CASE WHEN n.way = 2 THEN n.source_id END) AS sources_read_in_automatic_text, COUNT(DISTINCT CASE WHEN n.way = 3 THEN n.source_id END) AS sources_not_opened, COALESCE(w.passages, 0) AS passages_in_those_sources, COUNT(DISTINCT CASE WHEN n.who_kind = 'person' THEN n.who_id END) AS people, COUNT(DISTINCT CASE WHEN n.who_kind = 'collective' THEN n.who_id END) AS collectives, MIN(n.date_from) AS first_date, MAX(n.date_from) AS last_date, SUM(n.date_from IS NULL) AS names_without_date FROM named n LEFT JOIN words w ON w.group_code = n.group_code AND w.named_by = n.named_by GROUP BY n.group_code, n.named_by")
VIEWS['v_place_history']=('What is recorded of each place through time: its names, and what it was part of, who ruled it, which court or bishopric it belonged to. One row for each name or relation, each with its source. Where nothing is recorded there is no row, and that says nothing about the place.',
 "SELECT n.place_id,COALESCE(p.name,n.place_text) place,'name' what,n.kind,n.name other,NULL other_place_id,NULL collective_id,n.language,n.date_text,n.date_from,n.date_to,n.date_end,n.date_end_to,NULL event_id,NULL sure,n.words,n.source_id,n.page,n.id record_id FROM place_names n LEFT JOIN places p ON p.id=n.place_id UNION ALL SELECT r.place_id,COALESCE(p.name,r.place_text),'relation',r.relation,COALESCE(o.name,r.other_text,c.description_es),r.other_place_id,r.collective_id,NULL,r.date_text,r.date_from,r.date_to,r.date_end,r.date_end_to,r.event_id,r.sure,COALESCE(r.words,r.our_words),r.source_id,r.page,r.id FROM place_relations r LEFT JOIN places p ON p.id=r.place_id LEFT JOIN places o ON o.id=r.other_place_id LEFT JOIN collectives c ON c.id=r.collective_id")
VIEWS['v_place_at']=('For each dated place in the record of somebody, a collective or an event: what that place was part of, who ruled it, which court or bishopric it belonged to AT THAT DATE. A village takes what is recorded of the county that it was part of: steps says how many relations were followed, and relation_ids which. holds is the weakest of them all. Two rows with the same relation and different others are two rulers, or two sources that disagree. No row = nothing recorded for that date, never that nobody ruled there.',
 "WITH RECURSIVE f AS (SELECT DISTINCT s.who_id,s.who_kind,s.claim_id,s.place_id,s.place,s.date_text,s.date_from,s.date_to FROM stops s WHERE s.date_from IS NOT NULL AND s.date_to IS NOT NULL AND s.place_id IN(SELECT place_id FROM place_relations)),r AS (SELECT x.*,COALESCE(x.date_end_to,x.date_to) hi FROM place_relations x WHERE x.relation IN('part_of','ruled_by','court_district_of','diocese_of') AND x.place_id IS NOT NULL),up(who_id,who_kind,claim_id,place_id,place,date_text,date_from,date_to,relation,other_place_id,other_text,collective_id,h,steps,relation_ids,sure,source_id) AS (SELECT f.*,r.relation,r.other_place_id,r.other_text,r.collective_id,CASE WHEN r.date_from IS NULL OR r.date_from>f.date_from OR r.date_end_to IS NOT NULL AND r.date_to>f.date_from THEN 1 WHEN r.hi IS NULL THEN 2 WHEN r.hi<f.date_to THEN 1 ELSE 3 END,1,r.id,r.sure,r.source_id FROM f JOIN r ON r.place_id=f.place_id AND COALESCE(r.date_from,'')<=f.date_to AND COALESCE(r.hi,'9999')>=f.date_from UNION ALL SELECT u.who_id,u.who_kind,u.claim_id,u.place_id,u.place,u.date_text,u.date_from,u.date_to,r.relation,r.other_place_id,r.other_text,r.collective_id,MIN(u.h,CASE WHEN r.date_from IS NULL OR r.date_from>u.date_from OR r.date_end_to IS NOT NULL AND r.date_to>u.date_from THEN 1 WHEN r.hi IS NULL THEN 2 WHEN r.hi<u.date_to THEN 1 ELSE 3 END),u.steps+1,u.relation_ids||','||r.id,MIN(u.sure,r.sure),r.source_id FROM up u JOIN r ON u.relation='part_of' AND r.place_id=u.other_place_id AND COALESCE(r.date_from,'')<=u.date_to AND COALESCE(r.hi,'9999')>=u.date_from WHERE u.steps<8 AND instr(u.relation_ids,r.id)=0) SELECT u.who_id,u.who_kind,u.claim_id,u.place_id,u.place,u.date_text,u.date_from,u.date_to,u.relation,COALESCE(o.name,u.other_text,c.description_es) other,u.other_place_id,u.collective_id,CASE u.h WHEN 3 THEN 'yes' WHEN 2 THEN 'since' ELSE 'perhaps' END holds,u.steps,u.sure,u.source_id,u.relation_ids FROM up u LEFT JOIN places o ON o.id=u.other_place_id LEFT JOIN collectives c ON c.id=u.collective_id")
VIEWS['v_times']=('EVERY DATE of the database in one shape. time_of keeps apart three times that must never be mixed: when the thing happened (historical), when it was said or written down (documentary), and when we read or corrected it (research). what says what the date is of; record_id is the row it comes from and about_id who or what it dates. precision is worked out from the two limits. Claims without a date are not here. A claim that does not stand is here, with standing = 0. NEVER count rows as facts: one event can have several dated claims.',
 "WITH t AS (SELECT 'historical' time_of,CASE WHEN c.predicate='occurred_on' THEN 'happened' WHEN c.predicate IN('birth','baptism') THEN 'born' WHEN c.predicate IN('death','burial') THEN 'died' ELSE 'was_so' END what,c.id record_id,c.subject about_id,c.date_text,c.date_from,c.date_to,c.date_end,c.date_end_to,c.date_kind,c.date_basis,c.calendar,c.date_as_written,c.source_id,c.standing FROM claims c WHERE c.date_text IS NOT NULL UNION ALL SELECT 'historical','name_used',n.id,n.place_id,n.date_text,n.date_from,n.date_to,n.date_end,n.date_end_to,n.date_kind,NULL,NULL,NULL,n.source_id,1 FROM place_names n WHERE n.date_text IS NOT NULL UNION ALL SELECT 'historical','held',r.id,r.place_id,r.date_text,r.date_from,r.date_to,r.date_end,r.date_end_to,r.date_kind,NULL,NULL,NULL,r.source_id,1 FROM place_relations r WHERE r.date_text IS NOT NULL UNION ALL SELECT 'documentary','written',s.id,s.id,s.date,s.date_from,s.date_to,NULL,NULL,NULL,NULL,NULL,NULL,s.id,1 FROM sources s WHERE s.date IS NOT NULL AND NOT EXISTS(SELECT 1 FROM work_editions w WHERE w.source_id=s.id AND w.year=s.date) UNION ALL SELECT 'documentary','written',a.id,a.id,a.date_text,a.date_from,a.date_to,NULL,NULL,NULL,NULL,NULL,NULL,a.source_id,1 FROM argument_texts a WHERE a.date_text IS NOT NULL UNION ALL SELECT 'documentary','said',c.id,c.subject,c.date_said,c.said_from,c.said_to,NULL,NULL,NULL,NULL,NULL,NULL,c.source_id,c.standing FROM claims c WHERE c.date_said IS NOT NULL UNION ALL SELECT 'documentary','printed',e.id,e.work_id,e.year,CASE WHEN e.year GLOB '[0-9][0-9][0-9][0-9]' THEN e.year||'-01-01' END,CASE WHEN e.year GLOB '[0-9][0-9][0-9][0-9]' THEN e.year||'-12-31' END,NULL,NULL,NULL,NULL,NULL,NULL,e.source_id,1 FROM work_editions e WHERE e.year IS NOT NULL UNION ALL SELECT DISTINCT 'research','read',r.source_id,r.source_id,r.read_on,r.read_on,r.read_on,NULL,NULL,NULL,NULL,NULL,NULL,r.source_id,1 FROM readings r WHERE r.read_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' UNION ALL SELECT DISTINCT 'research','corrected',k.about,k.about,k.corrected_on,k.corrected_on,k.corrected_on,NULL,NULL,NULL,NULL,NULL,NULL,NULL,1 FROM corrections k WHERE k.corrected_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]') SELECT t.time_of,t.what,t.record_id,t.about_id,t.date_text,t.date_from,t.date_to,t.date_end,t.date_end_to,CASE WHEN t.date_from IS NULL AND t.date_to IS NULL THEN 'none' WHEN t.date_from IS NULL OR t.date_to IS NULL THEN 'open' WHEN t.date_from=t.date_to THEN 'day' WHEN substr(t.date_from,1,7)=substr(t.date_to,1,7) AND substr(t.date_from,9)='01' AND substr(t.date_to,9)>='28' THEN 'month' WHEN substr(t.date_from,1,4)=substr(t.date_to,1,4) AND substr(t.date_from,6)='01-01' AND substr(t.date_to,6)='12-31' THEN 'year' ELSE 'range' END precision,t.date_kind,t.date_basis,t.calendar,t.date_as_written,t.source_id,t.standing FROM t")
_IN="COALESCE(k.description_es,a.body_named)"
VIEWS['v_institutions']=('Each institution in one row: its kind, its place, whom it answered to and where it sat as far as a source here says so, and how much of the database rests on it. papers_made_sure counts only documents that say who made them; papers_made_guess, those that we assign by their shelfmark. Never add the counts: one act can be told by several sources.',
 "SELECT i.collective_id institution_id,k.description_es,k.description_en,i.kind,i.unit,k.place,k.place_id,k.date_text,(SELECT GROUP_CONCAT(DISTINCT o.description_es) FROM institution_relations r JOIN collectives o ON o.id=r.other_id WHERE r.institution_id=i.collective_id AND r.relation='answers_to') answers_to,(SELECT GROUP_CONCAT(DISTINCT r.place_text) FROM institution_relations r WHERE r.institution_id=i.collective_id AND r.relation='seat_at') seats,(SELECT GROUP_CONCAT(DISTINCT p.power) FROM institution_powers p WHERE p.institution_id=i.collective_id AND p.stance='has') powers,(SELECT COUNT(*) FROM institution_acts a WHERE a.institution_id=i.collective_id) acts,(SELECT COUNT(*) FROM institution_mentions m WHERE m.institution_id=i.collective_id) mentions,(SELECT COUNT(DISTINCT s.source_id) FROM source_makers s WHERE s.institution_id=i.collective_id AND s.role='made' AND s.basis='in_the_words') papers_made_sure,(SELECT COUNT(DISTINCT s.source_id) FROM source_makers s WHERE s.institution_id=i.collective_id AND s.role='made' AND s.basis<>'in_the_words') papers_made_guess,(SELECT GROUP_CONCAT(n.name,' // ') FROM institution_names n WHERE n.collective_id=i.collective_id) names FROM institutions i JOIN collectives k ON k.id=i.collective_id")
VIEWS['v_source_institution']=('The institution that made each document: one row for each document and body. basis = from_the_shelfmark is a guess and must be shown as one. It is not who speaks in the document. A document without a row has no maker entered.',
 "SELECT m.source_id,s.shelfmark,m.institution_id,k.description_es institution,COALESCE(i.kind,m.kind) kind,i.unit,m.role,m.basis,m.sure,m.words,k.date_from institution_from,k.date_to institution_to FROM source_makers m JOIN sources s ON s.id=m.source_id LEFT JOIN institutions i ON i.collective_id=m.institution_id LEFT JOIN collectives k ON k.id=m.institution_id")
VIEWS['v_institution_acts']=('Everything that an institution is recorded as doing, in one shape: the acts read for this purpose (institution_acts) and the mentions found in the fields of claims and effects (institution_mentions). record_id is the act, the claim or the effect. A claim with voice of an institution is something it said, and never proof that it is true.',
 "SELECT a.institution_id,"+_IN+" institution,i.kind,a.office,a.person_id,COALESCE(n.label,a.person_named) person,a.role,a.event_id,a.claim_id,a.basis,a.sure,a.words,a.source_id,a.page,'act' found_in,a.id record_id FROM institution_acts a LEFT JOIN institutions i ON i.collective_id=a.institution_id LEFT JOIN collectives k ON k.id=a.institution_id LEFT JOIN entities n ON n.id=a.person_id UNION ALL SELECT m.institution_id,k.description_es,i.kind,NULL,NULL,NULL,CASE m.field WHEN 'speaker' THEN 'spoke' ELSE 'decided' END,"+CASE_EV.replace('{a}','c')+",c.id,'in_the_words',2,m.words,c.source_id,c.page,m.field,c.id FROM institution_mentions m JOIN claims c ON c.id=m.record_id JOIN institutions i ON i.collective_id=m.institution_id JOIN collectives k ON k.id=m.institution_id WHERE m.field IN('speaker','decided_by') UNION ALL SELECT m.institution_id,k.description_es,i.kind,NULL,NULL,NULL,'other',x.event_id,NULL,'in_the_words',2,m.words,e.source_id,e.page,m.field,CAST(x.id AS TEXT) FROM institution_mentions m JOIN event_impacts x ON CAST(x.id AS TEXT)=m.record_id JOIN events e ON e.id=x.event_id JOIN institutions i ON i.collective_id=m.institution_id JOIN collectives k ON k.id=m.institution_id WHERE m.field='effect_agent'")
VIEWS['v_institution_effects']=('From the institution to whom it touched: which body took part in an event, by which rule if one was invoked, and what is recorded there of each person (charge, ending, punishment, harm) or of a group (effect). It says that both are recorded in one event. Whether the body itself decided the punishment is said by role: summoned and spoke do not mean that it did.',
 "WITH a AS (SELECT DISTINCT x.institution_id,k.description_es institution,x.event_id,x.role,x.basis FROM institution_acts x JOIN collectives k ON k.id=x.institution_id WHERE x.event_id IS NOT NULL) SELECT a.institution_id,a.institution,a.role,a.basis,a.event_id,e.title_es,e.date_text,(SELECT GROUP_CONCAT(DISTINCT r.rule) FROM rules_invoked r WHERE r.event_id=a.event_id) rules,'person' touched,c.who_id touched_id,c.measure,c.code,c.stance,c.modality,c.claim_id record_id FROM a JOIN events e ON e.id=a.event_id JOIN cases c ON c.event_id=a.event_id WHERE c.standing=1 UNION ALL SELECT a.institution_id,a.institution,a.role,a.basis,a.event_id,e.title_es,e.date_text,(SELECT GROUP_CONCAT(DISTINCT r.rule) FROM rules_invoked r WHERE r.event_id=a.event_id),'group',i.group_code,'effect',i.domain||':'||i.direction,NULL,NULL,CAST(i.id AS TEXT) FROM a JOIN events e ON e.id=a.event_id JOIN event_impacts i ON i.event_id=a.event_id WHERE e.standing=1")
VIEWS['v_naming_and_power']=('For each time that somebody of the period names a person or a collective, what the voice that names could do and what is recorded as happening to the one who is named, in the same document. institution is known only where a record names it. charged and suffered are what the same source tells of the same person: they came together, and nothing here says that the name was the cause. nothing_recorded never means that nothing happened.',
 "SELECT g.claim_id,g.who_id,g.who_kind,g.label,g.group_code,g.term,g.stance_shown,g.speaker,g.speaker_label,g.date_text,(SELECT MIN(m.institution_id) FROM institution_mentions m WHERE m.record_id=g.claim_id AND m.field='speaker') speaking_institution_id,(SELECT GROUP_CONCAT(DISTINCT a.institution_id) FROM claims t JOIN institution_acts a ON a.event_id=t.object WHERE t.subject=g.who_id AND t.predicate='takes_part_in' AND t.source_id=g.source_id AND t.standing=1) institutions_of_the_case,(SELECT GROUP_CONCAT(DISTINCT c.code) FROM cases c WHERE c.who_id=g.who_id AND c.source_id=g.source_id AND c.standing=1 AND c.measure='offence') charged,(SELECT GROUP_CONCAT(DISTINCT c.code) FROM cases c WHERE c.who_id=g.who_id AND c.source_id=g.source_id AND c.standing=1 AND c.measure IN('penalty','harm','outcome')) suffered,CASE WHEN EXISTS(SELECT 1 FROM cases c WHERE c.who_id=g.who_id AND c.source_id=g.source_id AND c.standing=1 AND c.measure IN('penalty','harm')) THEN 'punished_or_harmed' WHEN EXISTS(SELECT 1 FROM cases c WHERE c.who_id=g.who_id AND c.source_id=g.source_id AND c.standing=1 AND c.measure='offence') THEN 'charged' ELSE 'nothing_recorded' END what_came_with_it,g.source_id,g.page FROM v_group_claims g WHERE g.standing=1 AND g.voice='period'")
VIEWS['v_stances']=('One row for each stance: the words, who speaks, inside whose saying, what is said and whether they affirm it, deny it, put it in an if, call for or forbid it. who and what are in English, words as written. does_or_is is worked out from kind. These are not claims: never add them to claims.',
 "SELECT a.id stance_id,t.source_id,t.edition_id,a.text_id,a.position,COALESCE((SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=y.id AND r.role='speaker'),(SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=y.id AND r.role='writer')) speaker,COALESCE((SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=y.inside_id AND r.role='speaker'),(SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=y.inside_id AND r.role='writer')) told_by,y.force,a.stance,s.subject,s.subject_ids,s.subject_group,s.relation,s.object,s.object_ids,s.object_group,s.kind,CASE WHEN s.kind IN('acts','undergoes','becomes') THEN 'does' WHEN s.kind IN('called','classed','tied','like') THEN 'is' ELSE s.kind END does_or_is,s.holds,s.norm,s.amount,s.ideas,a.words,(SELECT GROUP_CONCAT(m.effect||': '||m.words||CASE m.reach WHEN 'open' THEN ' (?)' ELSE '' END,'; ') FROM stance_markers m WHERE m.stance_id=a.id) markers,a.statement_id,a.saying_id,a.claim_id FROM stances a JOIN saying_texts t ON t.id=a.text_id JOIN sayings y ON y.id=a.saying_id JOIN statements s ON s.id=a.statement_id")
VIEWS['v_statement_voices']=('Statements on which more than one stance is taken: who affirms and who denies the same thing. One row for each stance.',
 "SELECT v.statement_id,v.subject,v.relation,v.object,v.speaker,v.force,v.stance,v.words,v.text_id,v.stance_id FROM v_stances v WHERE v.statement_id IN(SELECT statement_id FROM stances GROUP BY 1 HAVING COUNT(*)>1)")
VIEWS['v_questions_answers']=('Each thing said in an answer, beside the question or the words that it answers. brought_by_asker is 1 if whoever asked had already put the same statement: the idea is theirs, and the answer only takes it or refuses it. met: how the question was met, if somebody has looked. A silence has no answer, so it is only in v_questions_met.',
 "SELECT a.saying_id answer_id,y.answers_id question_id,a.source_id,a.edition_id,a.text_id,(SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=q.id AND r.role='speaker') asker,q.force asked_how,q.words question_words,a.speaker,a.stance,a.subject,a.subject_ids,a.subject_group,a.relation,a.object,a.object_group,a.words,EXISTS(SELECT 1 FROM stances c WHERE c.saying_id=q.id AND c.statement_id=a.statement_id) brought_by_asker,(SELECT m.met FROM question_replies m WHERE m.question_id=q.id AND m.answer_id=y.id) met,a.statement_id,a.stance_id FROM v_stances a JOIN sayings y ON y.id=a.saying_id JOIN sayings q ON q.id=y.answers_id")
VIEWS['v_questions_met']=('How each question was met, silences too: who asks whom, the words of both, and how the text or the reader says that it was met. question_id is empty if the document never writes the question. To count questions, use DISTINCT COALESCE(question_id,id): one question can have several answers. Only questions that somebody has looked at are here.',
 "SELECT m.id,t.source_id,t.edition_id,m.text_id,COALESCE(m.asker,(SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=q.id AND r.role='speaker')) asker,COALESCE(m.asked,(SELECT GROUP_CONCAT(r.who,'; ') FROM saying_roles r WHERE r.saying_id=q.id AND r.role='addressee')) asked,m.asked_en,q.force asked_how,q.words question_words,a.words answer_words,m.met,m.told_by,m.words met_words,m.note_en,m.reader,m.question_id,m.answer_id FROM question_replies m JOIN saying_texts t ON t.id=m.text_id LEFT JOIN sayings q ON q.id=m.question_id LEFT JOIN sayings a ON a.id=m.answer_id")
VIEWS['v_tellings']=('Each voice that tells an event, with its words: two rows of one event are two accounts of one deed. reality is that of the event, and stance is what this voice says. Only texts that have been broken down are here.',
 "SELECT k.record_id event_id,e.title_es,e.reality,v.source_id,v.edition_id,v.speaker,v.told_by,v.stance,v.subject,v.relation,v.object,v.words,v.markers,(SELECT COUNT(DISTINCT o.text_id) FROM stance_records o WHERE o.record_id=k.record_id AND o.how='tells') texts,v.text_id,v.stance_id FROM stance_records k JOIN v_stances v ON v.stance_id=k.stance_id JOIN events e ON e.id=k.record_id WHERE k.how='tells'")
VIEWS['v_name_beside_own_words']=('The name that somebody else gives a person, beside each thing that the person says of themselves in the same document. It only puts them side by side: it does not say that one answers the other. own_is_a_name is 1 if what they say of themselves is a name or a group too. If a person has only 0, that is what we recorded, and not proof that they said nothing about the name. speaker = self says whose words they are and not who wrote them down. words and passage are empty where no words have been joined to the claim yet. Each name is repeated for each thing said: count claims with DISTINCT.',
 "SELECT g.subject person_id,p.name,g.source_id,g.id name_claim_id,g.predicate name_kind,CASE g.predicate WHEN 'group' THEN g.value END group_code,COALESCE(g.term,g.term_unconfirmed,CASE g.predicate WHEN 'called' THEN g.value END) name_given,g.stance,g.speaker given_by,g.speaker_name given_by_name,(SELECT l.words FROM passage_links l WHERE l.claim_id=g.id AND l.relation='supports' ORDER BY l.words IS NULL,l.passage_id LIMIT 1) name_words,(SELECT l.passage_id FROM passage_links l WHERE l.claim_id=g.id AND l.relation='supports' ORDER BY l.words IS NULL,l.passage_id LIMIT 1) name_passage_id,s.id own_claim_id,s.predicate own_predicate,s.predicate IN('group','called') own_is_a_name,COALESCE(s.term,s.value) own_value,s.stance own_stance,(SELECT l.words FROM passage_links l WHERE l.claim_id=s.id AND l.relation='supports' ORDER BY l.words IS NULL,l.passage_id LIMIT 1) own_words,(SELECT l.passage_id FROM passage_links l WHERE l.claim_id=s.id AND l.relation='supports' ORDER BY l.words IS NULL,l.passage_id LIMIT 1) own_passage_id FROM claims g JOIN claims s ON s.subject=g.subject AND s.source_id=g.source_id JOIN persons p ON p.id=g.subject WHERE g.predicate IN('group','called') AND g.speaker NOT IN('self','researcher','scholar','cataloguer','not_recorded') AND g.standing=1 AND s.speaker='self' AND s.standing=1 AND s.predicate<>'takes_part_in'")
VIEWS['v_kept_twice']=('Every argument and every passage about a group in a literary work, with the number of stances that rest on the same words. stances = 0: that text has not been broken down yet, or a reader left it apart. To count what is said, take these or the stances, never both.',
 "SELECT a.id record_id,'argument' kept_as,a.source_id,NULL work_id,a.words,a.gist_en,COUNT(k.stance_id) stances FROM arguments a LEFT JOIN stance_records k ON k.record_id=a.id AND k.how='same' GROUP BY a.id UNION ALL SELECT p.id,'portrayal',(SELECT q.source_id FROM passages q WHERE q.id=p.passage_id),p.work_id,p.words,p.gist_en,COUNT(k.stance_id) FROM portrayals p LEFT JOIN stance_records k ON k.record_id=p.id AND k.how='same' GROUP BY p.id")
VIEWS['v_answers_to_rules']=('How somebody answers a rule, as a reader infers it, with the plain name and that of Jesús Ibáñez in 1994, a help for whoever reads him and not a verdict. honours_not_applied has none, on purpose. It belongs to those words and never to the person.',
 "SELECT i.id,t.source_id,t.edition_id,i.text_id,i.rule_en,i.response,CASE i.response WHEN 'accepts' THEN 'conversa' WHEN 'refuses' THEN 'perversa' WHEN 'questions_ground' THEN 'subversiva' WHEN 'shows_impossible' THEN 'reversiva' END ibanez,i.accepts_how,i.words,i.says_en,i.why_en,i.sure,i.reader,i.state FROM interpretations i JOIN saying_texts t ON t.id=i.text_id WHERE i.response IS NOT NULL")
VIEWS['v_idea_words']=('The words used for each idea, of whom they are said and with what stance. The stance is towards the statement. If against is 1, whoever denies the statement says the idea by it, and v_words_said gives the stance towards the idea.',
 "SELECT w.idea,w.word,v.subject,v.subject_ids,v.subject_group,v.stance,v.speaker,v.words,v.source_id,v.edition_id,v.text_id,v.stance_id,w.against FROM idea_words w JOIN v_stances v ON v.text_id=w.text_id AND v.statement_id=w.statement_id")
import reading_pass as RP_
_ask="(SELECT 'document' of_kind,NULL section WHERE 0"+''.join(f" UNION ALL SELECT '{o}','{x['code']}'" for x in RP_.SECTIONS for o in('document','work') if x['of'] in(o,'both'))+')'
VIEWS['v_reading_pass']=('For each document and each literary work whose words we hold, every question of the one pass and its answer: filled, nothing, not_done, or not_asked if nobody has answered. not_asked does not say that the table is empty for that text: it may have been filled before the question was put in the list. If two readings answer, the one that found something comes first.',
 "SELECT h.source_id,h.work_id,q.section,COALESCE((SELECT r.answer FROM reading_pass r WHERE r.section=q.section AND r.id IN(SELECT id FROM reading_pass WHERE source_id=h.source_id UNION ALL SELECT id FROM reading_pass WHERE work_id=h.work_id) ORDER BY CASE r.answer WHEN 'filled' THEN 0 WHEN 'nothing' THEN 1 ELSE 2 END LIMIT 1),'not_asked') answer FROM (SELECT DISTINCT source_id,NULL work_id,'document' of_kind FROM passages WHERE edition_id IS NULL UNION ALL SELECT NULL,id,'work' FROM works) h JOIN "+_ask+" q ON q.of_kind=h.of_kind")
VIEWS['v_sample_places']=('Each place of each sample, with our document and how far it was read: passages = how many passages of it we hold, questions_answered = 1 if a reader answered every question of the one pass. ready = 1 if the place counts as done: we hold words of its document, or it is empty and will stay so. A document may have been read before the draw: that changes nothing, because only the lot put it here.',
 "SELECT p.sample_id,p.position,p.how,p.classes,p.drawn_ref,p.read_ref,p.source_id,COALESCE(n.n,0) passages,CASE WHEN p.source_id IN(SELECT source_id FROM reading_pass WHERE source_id IS NOT NULL) THEN 1 ELSE 0 END questions_answered,CASE WHEN p.how='empty' OR n.n>0 THEN 1 ELSE 0 END ready FROM sample_places p LEFT JOIN (SELECT source_id,COUNT(*) n FROM passages GROUP BY source_id) n ON n.source_id=p.source_id")
VIEWS['v_samples']=('How far each sample has been read. unbroken = the last place up to which every place is done, from the first one on. ONLY THE PLACES FROM 1 TO unbroken GIVE SHARES OF THE WHOLE, and the ones read further on must be left out until the gap is closed. drawn, stand_ins and empty say what those places are: give them with every share, because a stand-in keeps the classes in proportion and nothing else, and an empty place is an unknown and not a no.',
 "WITH u AS (SELECT s.id,COALESCE((SELECT MIN(position) FROM v_sample_places v WHERE v.sample_id=s.id AND ready=0)-1,s.size) unbroken FROM samples s) SELECT s.id sample_id,s.name_en,s.name_es,s.population,s.size,u.unbroken,SUM(v.position<=u.unbroken AND v.how='drawn') drawn,SUM(v.position<=u.unbroken AND v.how IN('stand_in','stand_in_near')) stand_ins,SUM(v.position<=u.unbroken AND v.how='empty') empty,SUM(v.position<=u.unbroken AND v.questions_answered) questions_answered,SUM(v.position>u.unbroken AND v.ready AND v.how<>'empty') read_further_on FROM samples s JOIN u ON u.id=s.id JOIN v_sample_places v ON v.sample_id=s.id GROUP BY s.id")
VIEWS['v_passages_apart']=('How much of each document and each literary work has been taken apart into who says what: passages with words of the text, those taken apart, those left out with a reason, and those still to do. It says what is left of our work, and nothing about the past. The words of an archivist or a scholar are not counted.',
 "WITH p AS (SELECT id,source_id,NULL work_id FROM passages WHERE edition_id IS NULL AND words_by NOT IN('archive_staff','scholar') UNION ALL SELECT w.id,NULL,e.work_id FROM passages w JOIN work_editions e ON e.id=w.edition_id),a AS (SELECT DISTINCT j.value id FROM saying_texts t,json_each(COALESCE(t.passage_ids,t.work_passage_ids)) j) SELECT p.source_id,p.work_id,COUNT(*) passages,COUNT(a.id) taken_apart,SUM(a.id IS NULL AND l.passage_id IS NOT NULL) left_out,SUM(a.id IS NULL AND l.passage_id IS NULL) still_to_do FROM p LEFT JOIN a ON a.id=p.id LEFT JOIN passages_left_out l ON l.passage_id=p.id GROUP BY p.source_id,p.work_id")
VIEWS['v_words_said']=('THE NETWORK OF WORDS: who says what of whom, in the words of the document, under one plain idea. One row for each idea in each quotation. made_from = text (broken down into who says what) or trait (kept in group_attributes or in a portrayal). level tells documents from literature: never add them. stance: affirms, denies, and also mocked, reported, calls_for, forbids and others. The stance is towards the idea: if against is 1, the words say the contrary of the idea, and affirms and denies, or calls_for and forbids, have already been turned round. The other stances have not, so read them together with against. group_code is the group that the words name; if it is empty, they speak of the persons in subject_ids. told_by: inside whose saying the voice stands. voice_es and voice_en are the name to show, year when it spoke, and carried_by whose text brings the words to us: for a work of literature, its author. stands: own if one of those whom the document sets apart speaks, for_them if somebody speaks on their behalf, other, or unclear. An own voice in a novel is still the work of its author. If voice_en is empty, nobody has looked at that voice yet. who_id is the person, body or character that the voice is (voice_people, how = is). It is empty if several speak, or if nobody has joined it. stands_here: the side of the voice for the group in shown_under. side_judged is 1 if a reader judged that group apart (voice_sides), and 0 if stands_here only repeats stands, the side in the whole document, which may be another for this group. shown_under is the group to show it under: group_code, or if the words name none, the group where a reader put it (phrase_groups). It is empty if nobody has. about: whether the phrase speaks of the group, of these people or of one person, as a reader judged it. It is empty if nobody has, also when the words name the group: «Juan Perez su esclavo» names one and speaks of one person. What is said of one person is not said of the group. A phrase put under two groups has two rows. power: what the speaker is to those spoken of. favour: whether these words favour them, as two readers judged it (judgements). Both are empty if nobody has judged the phrase. The ideas are ours, the texts are chosen, and this is no count of anything.',
 "SELECT r.*,o.name_es voice_es,o.name_en voice_en,o.year,o.stands,COALESCE(o.through_es,(SELECT w.author FROM works w WHERE w.id=r.work_id)) carried_by_es,COALESCE(o.through_en,(SELECT w.author FROM works w WHERE w.id=r.work_id)) carried_by_en,(SELECT i.who_id FROM voice_people i WHERE i.voice_id=o.id AND i.how='is') who_id,COALESCE(r.group_code,p.group_code) shown_under,COALESCE(p.about,(SELECT CASE MAX(g.of_whom) WHEN 'these' THEN 'these' ELSE 'group' END FROM v_group_attributes g WHERE r.made_from='trait' AND g.ref_id=r.record_id AND g.words=r.words AND g.of_whom IS NOT NULL HAVING COUNT(*)>0)) about,(SELECT j.value FROM judgements j WHERE j.record_id=r.record_id AND COALESCE(j.words,r.words)=r.words AND j.matter='power') power,(SELECT j.value FROM judgements j WHERE j.record_id=r.record_id AND COALESCE(j.words,r.words)=r.words AND j.matter='favour') favour,COALESCE(z.stands,o.stands) stands_here,CASE WHEN o.id IS NOT NULL THEN z.voice_id IS NOT NULL END side_judged FROM (SELECT 'text' made_from,CASE WHEN w.edition_id IS NULL THEN 'documents' ELSE 'literature' END level,w.subject_group group_code,w.subject_ids,w.idea,w.word,w.words,CASE w.against WHEN 1 THEN CASE w.stance WHEN 'affirms' THEN 'denies' WHEN 'denies' THEN 'affirms' WHEN 'calls_for' THEN 'forbids' WHEN 'forbids' THEN 'calls_for' ELSE w.stance END ELSE w.stance END stance,w.speaker,v.told_by,w.source_id,(SELECT e.work_id FROM work_editions e WHERE e.id=w.edition_id) work_id,w.stance_id record_id,w.against FROM v_idea_words w JOIN v_stances v ON v.stance_id=w.stance_id WHERE instr(w.words,w.word) UNION ALL SELECT 'trait',g.level,g.group_code,NULL,i.idea,NULL,g.words,CASE g.stance WHEN 'affirmed' THEN CASE i.against WHEN 1 THEN 'denies' ELSE 'affirms' END WHEN 'denied' THEN CASE i.against WHEN 1 THEN 'affirms' ELSE 'denies' END ELSE g.stance END,COALESCE(g.speaker_name,g.speaker),NULL,g.source_id,g.work_id,i.record_id,i.against FROM trait_ideas i JOIN v_group_attributes g ON g.ref_id=i.record_id AND g.words=i.words WHERE NOT EXISTS(SELECT 1 FROM stance_records k JOIN stances c ON c.id=k.stance_id JOIN v_idea_words x ON x.stance_id=c.id WHERE k.record_id=i.record_id AND k.how='same' AND x.idea=i.idea AND instr(x.words,x.word) AND (x.subject_group IS NOT NULL OR EXISTS(SELECT 1 FROM phrase_groups q WHERE q.record_id=c.id AND q.words=x.words) OR (g.group_code IS NULL AND NOT EXISTS(SELECT 1 FROM phrase_groups q WHERE q.record_id=i.record_id AND q.words=i.words))))) r LEFT JOIN voices o ON o.speaker=r.speaker AND COALESCE(o.work_id,o.source_id)=COALESCE(r.work_id,r.source_id) LEFT JOIN phrase_groups p ON p.record_id=r.record_id AND p.words=r.words AND (r.group_code IS NULL OR r.group_code=p.group_code) LEFT JOIN voice_sides z ON z.voice_id=o.id AND z.group_code=COALESCE(r.group_code,p.group_code)")
VIEWS['v_voices']=('Each voice of the network of words, with what is known of whoever speaks: one row for each. A voice that is a character takes the values of the character. rank_at_end and living_at_end are filled only if they change in the story. rank_words and living_words are the words that show it: if they are empty, the value rests on our summary. not_stated means that somebody looked and the text does not say. An empty value means that nobody has looked. level tells documents from literature: never add them. The voices were chosen, and this is no count of anything.',
 "SELECT k.voice_id,k.level,k.source_id,k.work_id,k.name_es,k.name_en,k.who_id,k.stands,k.year,COALESCE(NULLIF((SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='sex' AND f.phase<>'at_end'),'not_stated'),(SELECT c.sex FROM characters c WHERE c.id=k.who_id),(SELECT p.sex FROM persons p WHERE p.id=k.who_id),(SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='sex')) sex,(SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='rank' AND f.phase<>'at_end') rank,(SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='rank' AND f.phase='at_end') rank_at_end,(SELECT f.words FROM profiles f WHERE f.about_id=k.held AND f.aspect='rank' AND f.phase<>'at_end') rank_words,(SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='living' AND f.phase<>'at_end') living,(SELECT f.value FROM profiles f WHERE f.about_id=k.held AND f.aspect='living' AND f.phase='at_end') living_at_end,(SELECT f.words FROM profiles f WHERE f.about_id=k.held AND f.aspect='living' AND f.phase<>'at_end') living_words,(SELECT j.value FROM judgements j WHERE j.record_id=k.who_id AND j.matter='treated') treated,(SELECT j.covers FROM judgements j WHERE j.record_id=k.who_id AND j.matter='treated') treated_covers FROM (SELECT v.id voice_id,CASE WHEN v.work_id IS NULL THEN 'documents' ELSE 'literature' END level,v.source_id,v.work_id,v.name_es,v.name_en,i.who_id,v.stands,v.year,CASE WHEN i.who_id LIKE 'CH-%' THEN i.who_id ELSE v.id END held FROM voices v LEFT JOIN voice_people i ON i.voice_id=v.id AND i.how='is') k")
VIEWS['v_characters_shown']=('How each character of a work is shown: sex, rank and living, and how the work treats them. Apart from that, how others and they themselves speak of them: the number of phrases that favour them or not. The two may disagree, and that is worth looking at. treated_covers says whether the work was read whole. The characters are nobody real, and the works were chosen: this is no count of anything.',
 "SELECT c.id character_id,c.work_id,c.name,c.kind,c.sex,(SELECT f.value FROM profiles f WHERE f.about_id=c.id AND f.aspect='rank' AND f.phase<>'at_end') rank,(SELECT f.value FROM profiles f WHERE f.about_id=c.id AND f.aspect='rank' AND f.phase='at_end') rank_at_end,(SELECT f.words FROM profiles f WHERE f.about_id=c.id AND f.aspect='rank' AND f.phase<>'at_end') rank_words,(SELECT f.value FROM profiles f WHERE f.about_id=c.id AND f.aspect='living' AND f.phase<>'at_end') living,(SELECT f.value FROM profiles f WHERE f.about_id=c.id AND f.aspect='living' AND f.phase='at_end') living_at_end,(SELECT f.words FROM profiles f WHERE f.about_id=c.id AND f.aspect='living' AND f.phase<>'at_end') living_words,(SELECT j.value FROM judgements j WHERE j.record_id=c.id AND j.matter='treated') treated,(SELECT j.covers FROM judgements j WHERE j.record_id=c.id AND j.matter='treated') treated_covers,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='good' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')<>c.id) others_good,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='bad' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')<>c.id) others_bad,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='mixed' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')<>c.id) others_mixed,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='neither' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')<>c.id) others_neither,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='cannot_tell' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')<>c.id) others_cannot_tell,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='good' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')=c.id) self_good,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='bad' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')=c.id) self_bad,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='mixed' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')=c.id) self_mixed,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='neither' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')=c.id) self_neither,(SELECT COUNT(*) FROM portrayals p JOIN judgements j ON j.record_id=p.id AND j.matter='favour' AND j.value='cannot_tell' WHERE instr(p.about_ids,c.id) AND COALESCE(p.speaker_id,'')=c.id) self_cannot_tell FROM characters c")
_out=lambda v,*L:(OLD_TABLES[v][0],_re.sub(r',(?:'+'|'.join(L)+r')(?=[, ])','',OLD_TABLES[v][1]))   # without the columns about how we work
PUBLIC_VIEWS={**{v:_out(v,'mentioned_until','story_to_check','note','type_disputed','batch','institution_batch batch') for v in OLD_TABLES},'v_evidence_profile':(   # only in the public copy, whose claims have the column voice and whose redirects are a table
'What each claim rests on: one row for each claim and six questions, each with its own answer. source_access: how near the reader came to the document. transcription: whether its words are copied, and compared. relation: whether somebody judged that the words support it. statement: who says it and with what force (stated, reported, contested, our_inference, modern_author, force_not_noted). identity: whether the person is one record. coordinates: where its point on the map comes from. There is no single score, on purpose. It does not say whether the claim is right. Filter by standing = 1',
 'WITH linked AS (SELECT l.claim_id,MAX(l.relation=\'supports\') AS supports,MAX(l.relation=\'contradicts\') AS contradicts,MAX(EXISTS(SELECT 1 FROM passage_checks c WHERE l.passage_id IN (c.passage_id,c.second_passage_id))) AS compared FROM passage_links l WHERE l.claim_id IS NOT NULL GROUP BY l.claim_id), joined AS (SELECT person_id,COUNT(*) AS records FROM redirects GROUP BY person_id), doubted AS (SELECT subject AS person_id FROM claims WHERE predicate=\'possibly_same\' AND standing=1 AND undermined IS NULL UNION SELECT object FROM claims WHERE predicate=\'possibly_same\' AND standing=1 AND undermined IS NULL) SELECT k.id AS claim_id,k.subject,k.predicate,k.standing,k.made_by, CASE WHEN k.method IN (\'image\',\'blind_rereading\') THEN \'image\' WHEN k.method IN (\'ocr\',\'htr\') THEN \'machine_text\' WHEN k.method IS NULL THEN \'not_stated\' ELSE k.method END AS source_access, CASE WHEN n.compared=1 THEN \'copied_and_compared\' WHEN n.claim_id IS NOT NULL THEN \'copied\' WHEN k.evidence=\'quote_unverified\' THEN \'quotation_not_confirmed\' WHEN k.method=\'blind_rereading\' THEN \'read_twice_not_copied\' ELSE \'not_copied\' END AS transcription, CASE WHEN n.contradicts=1 THEN \'contradicts\' WHEN n.supports=1 THEN \'supports\' WHEN n.claim_id IS NOT NULL THEN \'not_judged\' ELSE \'no_words\' END AS relation, CASE WHEN k.status=\'disputed\' OR k.stance IN (\'denies\',\'doubts\',\'disputes_grounds\') THEN \'contested\' WHEN k.evidence=\'inferred\' OR k.voice=\'ours\' OR k.basis=\'inferred\' THEN \'our_inference\' WHEN k.voice=\'modern\' THEN \'modern_author\' WHEN k.modality IN (\'alleged\',\'charged\') OR k.heard_from IS NOT NULL OR k.voice=\'period_as_reported\' THEN \'reported\' WHEN instr(COALESCE(k.assumed,\'\'),\'"modality"\') THEN \'force_not_noted\' ELSE \'stated\' END AS statement, CASE WHEN p.id IS NULL THEN \'not_a_person\' WHEN d.person_id IS NOT NULL OR p.life_id IS NOT NULL THEN \'perhaps_also_another_record\' WHEN j.records>1 THEN \'joined_by_us\' WHEN p.name IS NULL THEN \'without_a_name\' ELSE \'one_record\' END AS identity, CASE WHEN k.place_id IS NULL THEN \'no_place\' WHEN l.checked=1 THEN \'gazetteer\' ELSE \'estimated\' END AS coordinates FROM claims k LEFT JOIN linked n ON n.claim_id=k.id LEFT JOIN persons p ON p.id=k.subject LEFT JOIN joined j ON j.person_id=p.id LEFT JOIN doubted d ON d.person_id=p.id LEFT JOIN places l ON l.id=k.place_id')}
VIEWS['v_life_stops']=('SAVED also as the table life_stops. The stops of every joined life in one order: who_id is the life (V-…) and person_id says which of its persons each stop belongs to. The rest as in v_stops. Each person keeps the order of its own stops: one without a date stays right after the stop it follows there. On one same day, what had already happened by then (..date) comes before what happened on it. A person without a life is only in v_stops.',
 "WITH d AS (SELECT s.*,l.life_id,l.position person_position,CASE WHEN s.order_from<>'start_of_life' THEN COALESCE(c.sort_date,e.sort_date) END jd FROM stops s JOIN life_persons l ON l.person_id=s.who_id LEFT JOIN claims c ON c.id=s.claim_id LEFT JOIN events e ON e.id=s.event_id), o AS (SELECT d.*,d.who_id person_id,MAX(jd) OVER(PARTITION BY d.who_id ORDER BY d.position) day FROM d) SELECT life_id who_id,ROW_NUMBER() OVER(PARTITION BY life_id ORDER BY order_from<>'start_of_life',COALESCE(was_there,'')='after_death',day IS NULL,day,NOT(date_from IS NULL AND jd IS NOT NULL AND sequence IS NULL),person_position,position) position,"+','.join(_C)+",person_id FROM o")
_k='a.record_id=b.record_id same_record'; _q=_re.sub(r'\bstops\b','life_stops',VIEWS['v_route_steps'][1]); assert _q.count(_k)==1
VIEWS['v_life_route_steps']=('SAVED also as the table life_route_steps. The steps between the stops of a joined life, worked out as in v_route_steps. rests_on_join = 1 where the step goes from one person of the life to another: no source tells that stretch, it rests on our joining, so draw it differently.',
 _q.replace(_k,_k+',a.person_id from_person_id,b.person_id to_person_id,a.person_id<>b.person_id rests_on_join'))
