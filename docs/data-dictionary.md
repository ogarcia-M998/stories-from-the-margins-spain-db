# Data dictionary

> Written for the working database. This repository holds the public copy of it: the same people, events, claims and identifiers, without the tables about how we work. `data/DICTIONARY.md` lists what is here.

*Generated from the code by `tools/document.py`. Do not edit by hand.*

94 tables and 70 views, in `generated/marginalia.sqlite`. The same tables are in `generated/tables/` as JSON Lines.

## How to read it

- The centre is **`claims`**: one row says that one source says one thing about a person, an event or a collective. Read it as *subject, predicate, object or value*.
- **The sources are kept apart from everything we say about them.** `sources` lists the documents and `passages` holds words copied from them, never altered. What we say is in `claims` and the tables around it, and `passage_links` ties each statement to its words. `v_claim_evidence` shows a claim beside its words; `v_to_transcribe` lists what still lacks them.
- `actors` (people and collectives) and `events` are the things claims are about. `entities` lists them all, so that a claim can point to any of them. The old tables `persons`, `collectives` and `institutions` are views of `actors`.
- `money`, `measures`, `claim_codes`, `offences`, `outcomes`, `penalties` and `harms` hold the detail of a claim in columns that can be counted.
- **An empty field, or no row, means "not recorded". It never means "no" or zero.** Where a field is only for people, or only for collectives, its description says so, and there empty means that it does not apply.
- Names of tables, fields and codes are in English. Texts that end in `_es` are the Spanish original; `_en` holds a translation, when there is one, with its status. Quotations keep their own language.
- Counts say what has been read, not how common something was. Always look at the number of sources beside a count.

## Contents

**Sources.** The documents themselves.

- [`sources`](#sources): Every text that somebody opened or that we know of: a lawsuit, a letter, a newspaper, a novel, a play, a study, a catalogue.
- [`readings`](#readings): Which images of a source were read, which were not, and what was not found there.
- [`samples`](#samples): Lists of documents from which some were drawn by lot.
- [`sample_places`](#sample_places): Every place of a sample, in the order of the draw, with the document that fills it.

**Passages.** Words copied from the documents, never altered.

- [`passages`](#passages): Words copied from a document of any kind, from a lawsuit to a novel, and nothing else.
- [`passage_locations`](#passage_locations): Where in the document the words stand.

**Statements.** What we say that the sources say, each one tied to its source.

- [`records`](#records): One person as found in one batch of reading, before joining.
- [`names`](#names): Every form of a name, for searching: of people, and of the institutions that our records mention.
- [`versions`](#versions): One event or collective as told in one batch, before joining.
- [`event_impacts`](#event_impacts): What an event changed, for whom, and by what means.
- [`claims`](#claims): The centre of the database.
- [`claim_links`](#claim_links): How one claim depends on another.
- [`place_readings`](#place_readings): Several possible places for one claim, or a place that goes against the shared list of wordings.
- [`money`](#money): Sums, goods and prices, one row per entry, each the detail of a claim.
- [`measures`](#measures): Figures that size an event or a collective: people, households, places, time.
- [`claim_codes`](#claim_codes): Household, housing, tax status, literacy, hunger, what a speaker says about consent, and what a proof was.
- [`offences`](#offences): What a person was charged with or convicted of.
- [`outcomes`](#outcomes): How a case ended for one person.
- [`penalties`](#penalties): Punishments, one row each, so that they can be counted.
- [`harms`](#harms): What a person is said to have suffered, in an event or during a stay.
- [`group_bases`](#group_bases): On what basis somebody defines a group, or says that a person is one of it: blood, trade, way of life… One row for each basis, so one act can have several.
- [`basis_readings`](#basis_readings): Which mentions of a group were read to find on what basis it is defined, and what the reading gave, also when the words do not say.
- [`group_consequences`](#group_consequences): What a speaker says must follow, or orders, because somebody is called by the name of a group.
- [`group_attributes`](#group_attributes): A trait or a deed that a speaker ties to those who bear the name of a group: that they steal, that they are clean, that they dance.
- [`rules_invoked`](#rules_invoked): A rule that somebody leans on in a document: a law, a privilege, a statute, a custom.
- [`unverified_quotes`](#unverified_quotes): Text that a batch offered as a quotation and that could not be confirmed as the words of a source.
- [`place_names`](#place_names): The names that a place has had, each with the document that gives it and the date.
- [`place_relations`](#place_relations): What a place was part of, who ruled it, and which court or bishopric it belonged to, each with its source and its dates.
- [`institution_relations`](#institution_relations): Whom an institution answered to, where its appeals went, what it was a section of, where it sat, over what territory and in what matters it could act.
- [`institution_powers`](#institution_powers): What an institution could do to somebody, claimed that it could, or was told that it could not, each with its source.
- [`institution_acts`](#institution_acts): Which institution, through which office and which person, did what in an event or a claim.
- [`source_makers`](#source_makers): Which institution made a document, asked for it, published it or keeps it.
- [`argument_texts`](#argument_texts): One occasion on which somebody gives reasons: a claim, an answer, a ruling, a petition.
- [`arguments`](#arguments): One reason, claim, denial, request or order that turns on somebody belonging to a group, with the exact words.
- [`argument_links`](#argument_links): Which argument answers, settles or repeats which other.
- [`works`](#works): Novels, tales, plays, songs and the like that speak of a group.
- [`work_editions`](#work_editions): The copy of a work that was opened: which document carries which work.
- [`characters`](#characters): Those who appear in a work.
- [`episodes`](#episodes): What happens in a work, in order.
- [`portrayals`](#portrayals): One thing that a work says about somebody because of the group, or about the group, with the exact words and whoever says them.
- [`saying_texts`](#saying_texts): A text that a reader has broken down into who says what: one or more passages read together.
- [`sayings`](#sayings): Somebody says something to somebody.
- [`saying_roles`](#saying_roles): Who takes part in a saying, and how.
- [`statements`](#statements): One thing that can be said, apart from who says it and from whether they say yes or no.
- [`stances`](#stances): What a saying does with a statement: affirms it, denies it, puts it in an "if", orders it… One statement may have many, from different voices.
- [`stance_records`](#stance_records): What another table of the database already keeps of a stance: an argument, a passage of a literary work, or the event that it tells.
- [`stance_markers`](#stance_markers): A word such as "it seems" that weakens or strengthens a stance.
- [`idea_words`](#idea_words): The word with which a text says an idea, as written.
- [`trait_ideas`](#trait_ideas): The idea under which a reader puts a trait that another table keeps (group_attributes, or the attributes of portrayals), so that it can be set beside the words of the texts broken down.
- [`question_replies`](#question_replies): How a question was met.
- [`voices`](#voices): A name in both languages for each voice in the network of words, and where it stands: whether it is one of those whom the document sets apart, somebody who speaks for them, or somebody else.
- [`voice_sides`](#voice_sides): On which side a voice stands for one of the groups that it speaks of, when a reader has judged it for that group.
- [`voice_people`](#voice_people): Who a voice is, among the persons, the bodies and the characters that have a record.
- [`profiles`](#profiles): Sex, rank and living of a character or of a voice, as the text shows them: exactly one value for each, or two if it changes.
- [`judgements`](#judgements): What a reader judges of a phrase (the power of the speaker over those spoken of, and whether the words favour them) or of a character (how the work treats it).
- [`phrase_groups`](#phrase_groups): Under which group a phrase of the network of words is shown, and whether it speaks of the group or only of a person.

**Analysis.** What we add: joining, summaries, links, judgements, hypotheses.

- [`entities`](#entities): Every person, event and collective in one list, so that any claim can point to any of them.
- [`actors`](#actors): Everybody and every body that a claim can speak of, in one list: people, and collectives of every kind, from the women of a street to a royal council.
- [`lives`](#lives): A joined life: two or more persons that are probably one human being, below the 95 that merges records.
- [`life_persons`](#life_persons): Which persons a joined life holds.
- [`life_clashes`](#life_clashes): What does not fit between the persons of one joined life.
- [`events`](#events): One event, after joining versions judged to be the same event.
- [`event_groups`](#event_groups): Index of the groups that an event touches, for finding events.
- [`source_read_in`](#source_read_in): The study, edition or other work through which we know a document that we have not read ourselves.
- [`source_remarks`](#source_remarks): What somebody, or we, say about a document: that it is forged, misdated, a copy of another; notes from reading it.
- [`primary_sources`](#primary_sources): The document behind what we read, when we read a study, a web page or a catalogue entry that cites it: which document it is, and who says so.
- [`passage_checks`](#passage_checks): Each time a passage was read again AND the two readings were compared.
- [`passage_links`](#passage_links): Which passage each statement rests on.
- [`support_gaps`](#support_gaps): Why a statement has no words that support it, for those that somebody sorted when the search for pages stopped (28 December 2026).
- [`withdrawn`](#withdrawn): Everything taken out, with the reason.
- [`claim_trades`](#claim_trades): Trades that can be counted.
- [`institution_mentions`](#institution_mentions): Where our records already named an institution in words or by its identifier: the speaker of a claim, who decided, who caused an effect.
- [`page_numbers`](#page_numbers): What each page number counts: the page printed on the paper, the order of the page inside the file, an image, a leaf.
- [`corrections`](#corrections): Errors found and corrected, with their cause.
- [`novelty`](#novelty): How new a finding seems, and how far we searched.
- [`discarded`](#discarded): Findings considered and dropped.
- [`searches`](#searches): Searches made, also those that found nothing, and how much was read.
- [`leads`](#leads): Seen only in a search engine's results or named without a source.
- [`argument_readings`](#argument_readings): What an argument does, and not only what it says.
- [`interpretations`](#interpretations): What a reader infers and the words do not say: irony, what is hinted at, how somebody answers a rule.
- [`unknowns`](#unknowns): What the text leaves unanswered, and why.
- [`reading_pass`](#reading_pass): What a reader answered to each question of the one pass over a text (docs/READING_PASS.md): filled, nothing here, or not done and why.
- [`passages_left_out`](#passages_left_out): Passages of a text that a reader looked at and did not take apart into who says what, with the reason.
- [`hypotheses`](#hypotheses): Rival explanations.
- [`hypothesis_evidence`](#hypothesis_evidence): Evidence for and against each hypothesis.
- [`objections`](#objections): What a descendant, a community or anybody else objects to in a record.
- [`decisions`](#decisions): Reversible decisions: joining, refuting, withdrawing, inferring ties.

**Book-keeping.** Lists of codes, places and files.

- [`translations`](#translations): English for the free Spanish texts of the tables, by the Spanish text itself, so that it serves wherever that text stands.
- [`groups`](#groups): Names that sources apply to people.
- [`vocabulary`](#vocabulary): Every controlled code used in the tables, with its label in both languages.
- [`places`](#places): Places, located.
- [`place_wordings`](#place_wordings): Each name of a place used in the claims, and where it was located, unless a claim says otherwise in place_readings.
- [`batches`](#batches): Each file of extraction, with who made it and when.
- [`meta`](#meta): About this build: release, licence, how to cite, and what these data cannot show.

**Ready-made**

- [Views](#views)
- [Codes](#codes)

## Tables

### sources

Layer: sources. Every text that somebody opened or that we know of: a lawsuit, a letter, a newspaper, a novel, a play, a study, a catalogue. type says what sort of thing it is, and role what it is to us. One row for each copy, so a book that carries three plays is one row, and the plays are in works. Nothing here is a judgement of ours except where said. Rows today: 5,719.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier F-…. Given once and never changed, even if the reference is corrected |  | 100% | F-57b4a0949650 |
| `shelfmark` | text |  | Archive reference |  | 92% | AHN, Inquisición, 3725, Exp.177 |
| `title` | text |  | Title. Often a description given by the archive or by us, not the document's own |  | 14% | Gran Enciclopedia de Navarra, voz sobre los agotes |
| `type` | text |  | Kind of source | codes: [source_type](#codes-source_type) | 100% | gazette |
| `date` | text |  | Date; if readers date it differently, the range that holds them all |  | 94% | 1654 |
| `url` | text |  | Web address |  | 94% | https://dialnet.unirioja.es/descarga/articulo/144544.pdf |
| `pares_id` | text |  | Identifier in PARES, the portal of the Spanish archives |  | 23% | 2575125 |
| `variants` | JSON text |  | Other ways its reference has been written in our reports |  | 1% | ["AHN, INQUISICIÓN, 1711, Exp.15"] |
| `date_from` | date |  | Earliest date that the date allows. Worked out from it |  | 94% | 1654-01-01 |
| `date_to` | date |  | Latest date |  | 94% | 1658-07-12 |
| `reuse` | text | yes | On what terms its words may be published | codes: [reuse](#codes-reuse) | 100% | unknown |
| `credit` | text |  | The credit line the archive or publisher asks for |  | — | — |
| `found_by` | text |  | The search that led to it. Empty = nobody noted it | → [`searches`](#searches).`id` | 23% | quincalleros-gaceta-madrid |
| `role` | text |  | What it is to us: a document of the time, literature, a modern study, a finding aid or a report of ours. Empty = nobody has judged it, as with a book that may be old or modern | codes: [source_role](#codes-source_role) | 100% | of_the_time |
| `role_from` | text |  | Whether a rule took the role from the type, or a reader judged it | codes: [decided_how](#codes-decided_how) | 100% | rule |

### readings

Layer: sources. Which images of a source were read, which were not, and what was not found there. With this, a silence can count. Rows today: 4,512.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `source_id` | text | yes | Source | → [`sources`](#sources).`id` | 100% | F-5b328ea5096b |
| `images_read` | text |  | Images, folios or pages read |  | 46% | 1-94 |
| `images_not_read` | text |  | Those left unread |  | 9% | el resto del número |
| `not_found` | text |  | What was looked for and does not appear |  | 3% | — |
| `copied` | text |  | How much of the document we copied. It is not text_state, which only says whether the public copy shows the words. Empty = nobody noted it | codes: [extent_copied](#codes-extent_copied) | 58% | extract |
| `not_copied` | text |  | Which part was not copied, and what it holds |  | 54% | Only this piece of news is copied. |
| `reader` | text |  | Kind of reader | codes: [reader](#codes-reader) | 100% | ai_model |
| `read_on` | text |  | Date |  | 99% | 2026-12-26 |
| `report` | text |  | Report |  | 63% | gaceta-imagenes-requisitorias-01/report.md |
| `batch` | text |  | Batch | → [`batches`](#batches).`batch` | 100% | fuentes-menores-c-esclavizados-mallorca-granada-palabras-01 |

### samples

Layer: sources. Lists of documents from which some were drawn by lot. Only what was drawn by lot, and read in the order of the draw, lets us say how common something was in the whole list. Rows today: 1.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SA-… |  | 100% | SA-09993d32bdc0 |
| `batch` | text | yes | File it came in |  | 100% | toledo-muestra-01 |
| `name_en` | text | yes | Name, in English |  | 100% | Trials of the Inquisition of Toledo, drawn by lot |
| `name_es` | text | yes | The same, in Spanish |  | 100% | Procesos de la Inquisición de Toledo, sacados a suertes |
| `unit_en` | text | yes | What one unit is: a file of a trial, which may try several people, and not a person |  | 100% | — |
| `population` | whole number | yes | How many units the list had when the lots were drawn |  | 100% | 4267 |
| `size` | whole number | yes | How many places were drawn |  | 100% | 353 |
| `list_en` | text | yes | Which list it is |  | 100% | — |
| `list_url` | text | yes | Link to it |  | 100% | — |
| `list_taken_on` | date | yes | When it was copied |  | 100% | 2026-12-30 |
| `left_out_en` | text |  | What was taken out of the list before, and why |  | 100% | — |
| `rule_en` | text | yes | The rule, written before the draw |  | 100% | — |
| `rule_es` | text | yes | The same, in Spanish |  | 100% | — |
| `seed` | text | yes | What makes the draw repeatable |  | 100% | Toledo-2026-12-30\| |
| `drawn_on` | date | yes | When it was drawn |  | 100% | 2026-12-30 |
| `limits_en` | text | yes | What the sample cannot show |  | 100% | — |
| `limits_es` | text | yes | The same, in Spanish |  | 100% | — |

### sample_places

Layer: sources. Every place of a sample, in the order of the draw, with the document that fills it. A share is counted on the places, from the first one on and with no gap: v_samples says how far that goes. A stand-in keeps the classes in proportion and nothing else. Rows today: 353.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SP-… |  | 100% | SP-5122ecb483f1 |
| `batch` | text | yes | File it came in |  | 100% | toledo-muestra-01 |
| `sample_id` | text | yes | The sample | → [`samples`](#samples).`id` | 100% | SA-09993d32bdc0 |
| `position` | whole number | yes | Place in the order of the draw |  | 100% | 118 |
| `how` | text | yes | Whether the file drawn is read, another stands in for it, or nothing does | codes: [sample_how](#codes-sample_how) | 100% | empty |
| `classes` | JSON text | yes | What the file drawn is by the list, with the names that the sample uses: {"offence": "Bigamy", "period": "1551-1600"}. It is the sorting of the archive, and not ours |  | 100% | {"offence": "Indecency", "period": "1551-1600"} |
| `drawn_ref` | text | yes | Number that the archive gives to the file drawn |  | 100% | 4439726 |
| `drawn_shelfmark` | text |  | Its shelfmark |  | 100% | INQUISICIÓN,185,Exp.1 |
| `drawn_title` | text |  | Its title, as the archive writes it |  | 100% | Proceso de fe de Esteban Daganzo |
| `drawn_dates` | text |  | Its dates, as the archive writes them. Empty = none |  | 99% | 1554 |
| `read_ref` | text |  | Number of the file to read. Empty if the place is empty |  | 91% | 4435441 |
| `read_shelfmark` | text |  | Its shelfmark |  | 91% | INQUISICIÓN,189,Exp.26 |
| `read_title` | text |  | Its title |  | 91% | Proceso de fe de Diego de Baena |
| `read_dates` | text |  | Its dates |  | 91% | 1552 |
| `why_empty_en` | text |  | Why nothing can be read for this place |  | 9% | — |
| `source_id` | text |  | Our document, once it is here. The program finds it by read_ref. To be here is not to be read: v_sample_places says whether we hold words of it | → [`sources`](#sources).`id` | 15% | F-6ec879581f72 |

### passages

Layer: passages. Words copied from a document of any kind, from a lawsuit to a novel, and nothing else. If edition_id is filled, they are the words of a work, and no claim may rest on them if the work presents itself as invented: no summary, no score, no judgement. Never changed. A better reading is another passage; one that turns out to hold words of ours is withdrawn, with a reason, to the table withdrawn. Rows today: 77,649.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier T-…; depends on the source and the words, so any change of a letter would give another |  | 100% | T-5b3dfc108b2c |
| `source_id` | text | yes | The document the words belong to | → [`sources`](#sources).`id` | 100% | F-601da955328d |
| `read_in_source_id` | text |  | The edition, study, catalogue or later file where we read them, if it was not the document itself | → [`sources`](#sources).`id` | <1% | F-55dea66a8f8e |
| `text` | text | yes | The words, exactly as the reader wrote them down, with the reader's signs |  | 100% | Isabel uxor Gasparis Darnius |
| `languages` | JSON text |  | Languages (ISO codes); empty = not recorded |  | 46% | ["spa"] |
| `words_by` | text | yes | Whose words they are | codes: [words_by](#codes-words_by) | 100% | document |
| `words_by_basis` | text | yes | Whether a rule or a reader decided whose words they are | codes: [decided_how](#codes-decided_how) | 100% | reader |
| `read_from` | text |  | What was looked at to read them | codes: [read_from](#codes-read_from) | 100% | image |
| `report` | text |  | Report in which the reading was first written down |  | 93% | presos-visitas-carceles-1821-74/report.md |
| `report_hash` | text |  | Frozen copy of that report in data/frozen-reports/. Empty for the words of a work, whose report is in contributions/ |  | 93% | 499da52c34b8e06a |
| `recorded_on` | text |  | Date on which it entered this table |  | 100% | 2026-12-27 |
| `edition_id` | text |  | For the words of a novel, a play, a song and the like: the copy of the work that they belong to. Empty for any other document | → [`work_editions`](#work_editions).`id` | 7% | WE-44ca80b34eb4 |
| `file_order` | whole number |  | Order in the file it came in, for the words of a work |  | 7% | 19 |

### passage_locations

Layer: passages. Where in the document the words stand. The same words on two folios have two rows. Rows are only added. Rows today: 82,277.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `passage_id` | text | yes | Passage | → [`passages`](#passages).`id` | 100% | T-5a9e0e6d631f |
| `page` | text |  | Place as cited by the reader |  | 99% | img 29 |
| `folio` | text |  | Folio or page, taken from it |  | 37% | 223-224 |
| `image_from` | whole number |  | First image, taken from it |  | 60% | 22 |
| `image_to` | whole number |  | Last image |  | 60% | 23 |
| `position` | text |  | Where on the page: body, margin… | codes: [position](#codes-position) | 36% | body |
| `hand` | text |  | A different hand, as described by the reader |  | <1% | mano posterior |
| `image_hash` | text |  | Fingerprint of the image, to find it again |  | — | — |
| `transcription_rules` | JSON text | yes | How the words were copied, and what [...] stands for | codes: [transcription_rule](#codes-transcription_rule) | 92% | ["as_written"] |
| `reader` | text |  | What kind of reader wrote them down | codes: [reader](#codes-reader) | 95% | ai_model |
| `read_on` | text |  | Date of the reading, if recorded |  | 47% | 2026-12-29 |
| `added_on` | text |  | Date on which this row was added |  | 100% | 2026-12-27 |

### records

Layer: statements. One person as found in one batch of reading, before joining. Kept so that every join can be undone, and as the list that leads from any old identifier to today's person. Rows today: 34,705.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier P-… of the record. Never changes |  | 100% | P-553722893308 |
| `person_id` | text | yes | Person it belongs to today | → [`actors`](#actors).`id` | 100% | P-533fc2feacef |
| `batch` | text | yes | Batch it came in | → [`batches`](#batches).`batch` | 100% | gaceta-1900 |
| `local_key` | text | yes | Key inside the batch |  | 100% | escamilla |
| `name` | text |  | Name in this record. A decision never writes over it |  | 93% | María Miró |
| `descriptor` | text |  | Description used when there is no name |  | 7% | [Sacerdote chueta desterrado en Cabrera hacia 1812-1818] |
| `sex` | text |  | Sex as classed in this record | codes: [sex](#codes-sex) | 100% | male |
| `level` | text | yes | Level given in this record | codes: [level](#codes-level) | 100% | connected |
| `reason` | text |  | Why it was recorded |  | 12% | citado en la filiación o como cónyuge |
| `summary_es` | text |  | Summary in Spanish |  | 93% | General que compró a Manuel de San Juan por 130 pesos. |
| `life_story_es` | text |  | Life story in Spanish |  | 3% | — |
| `not_to_confuse_with` | text |  | Similar people who are someone else |  | 8% | criada, Topas 1577 |
| `note` | text |  | Free note |  | 11% | El segundo apellido es dudoso. |

### names

Layer: statements. Every form of a name, for searching: of people, and of the institutions that our records mention. Rows today: 48,948.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `actor_id` | text | yes | Whose name it is: a person or a collective | → [`actors`](#actors).`id` | 100% | P-535a538af3ee |
| `person_id` | text |  | The same if it is a person; empty for a collective | → [`actors`](#actors).`id` | 100% | P-53b09acfa716 |
| `record_id` | text |  | Record of a person that gives this form | → [`records`](#records).`id` | 100% | P-5572b52f427b |
| `wording` | text | yes | A form of the name. As the document writes it only when source_basis is stated or found_in_passage |  | 100% | María Miró |
| `type` | text | yes | What kind of name it is | codes: [name_type](#codes-name_type) | 100% | main |
| `source_id` | text |  | The document the form is taken from. Read it with source_basis: only with stated or found_in_passage is it known that the document writes it so | → [`sources`](#sources).`id` | 94% | F-5624443c0613 |
| `source_basis` | text | yes | How we know the source: stated, found_in_passage, only_source (the record rests on one document, but nobody has checked that it spells the name this way: the form may be ours) or not_recorded | codes: [name_basis](#codes-name_basis) | 100% | found_in_passage |
| `speaker` | text |  | Who calls the person so, if the reading says it; empty = not noted | codes: [speaker](#codes-speaker) | <1% | administration |
| `date_text` | text |  | When it was used, if the source says |  | <1% | ..1504-04-01 |
| `doubtful` | 0 or 1 | yes | 1 if the reading of the name is doubtful |  | 100% | 0 |
| `search_key` | text | yes | The same name without accents or capitals |  | 100% | maria miro |
| `loose_key` | text | yes | A looser key that puts common old spellings together (Joseph and José, x and j, b and v). It finds; it does not prove |  | 100% | fransisko ernandes charamonte |
| `batch` | text |  | Batch that gives the name of an institution | → [`batches`](#batches).`batch` | <1% | instituciones-01 |

### versions

Layer: statements. One event or collective as told in one batch, before joining. Kept so that every join can be undone. Rows today: 13,224.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier E-… or C-… of the version. Never changes |  | 100% | E-294676f68427 |
| `entity_id` | text | yes | Event or collective it belongs to today | → [`entities`](#entities).`id` | 100% | E-292bd8bfdc8a |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | gaceta-1890 |
| `local_key` | text | yes | Key inside the batch |  | 100% | earm |
| `title_es` | text | yes | Title of the event, or description of the collective |  | 100% | Hijos de la esclava Margarita Sarde, cuya libertad reclamó |
| `description_es` | text |  | What happened |  | 79% | Gaceta de Madrid, 1882/025. Asuntos recogidos: robo |
| `source_id` | text |  | Source | → [`sources`](#sources).`id` | 100% | F-5e43aebb2287 |
| `page` | text |  | Page |  | 84% | img 19 |
| `method` | text |  | How it was read | codes: [method](#codes-method) | 100% | image |
| `speaker` | text |  | Who tells it | codes: [speaker](#codes-speaker) | 22% | inquisition |
| `speaker_name` | text |  | Name or description of the speaker |  | 13% | bel |
| `reading_confidence` | number |  | 0 to 100: is the text read correctly? |  | 21% | 90.0 |
| `interpretation_confidence` | number |  | 0 to 100: is the meaning right? |  | 15% | 90.0 |
| `status` | text | yes | Whether it stands | codes: [status](#codes-status) | 100% | current |
| `note` | text |  | Free note |  | 16% | Esa declaración no está en el expediente. |

### event_impacts

Layer: statements. What an event changed, for whom, and by what means. Rows today: 5,282.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier |  | 100% | I-56e06b88bd60 |
| `event_id` | text | yes | Event | → [`events`](#events).`id` | 100% | E-55fdd56f0161 |
| `version_id` | text | yes | Version that says so |  | 100% | E-55fdd56f0161 |
| `group_code` | text |  | Group affected, if it was aimed at one | → [`groups`](#groups).`code` | 63% | COM.XUETA |
| `applies_to_sex` | text |  | Filled if a speaker says that the rule or harm falls on women, or on men, as such. Never our inference: that is a claim gender_reading | codes: [sex](#codes-sex) | <1% | female |
| `compared_with` | text |  | Who, in the words of the report, was treated otherwise in the same matter |  | <1% | El hábito y la cárcel de la sentencia |
| `domain` | text | yes | Side of life affected | codes: [domain](#codes-domain) | 100% | liberty |
| `direction` | text | yes | Better, worse or neither | codes: [direction](#codes-direction) | 100% | undetermined |
| `mechanism` | text |  | By what means | codes: [mechanism](#codes-mechanism) | 98% | confine |
| `grounds` | JSON text |  | Reasons a speaker gives | codes: [grounds](#codes-grounds) | <1% | ["residence"] |
| `speaker` | text |  | Who gives those reasons, or says on whom it falls | codes: [speaker](#codes-speaker) | <1% | inquisition |
| `scope_ordered` | text |  | Reach as ordered | codes: [scope](#codes-scope) | 9% | locality |
| `scope_documented` | text |  | Reach as documented | codes: [scope](#codes-scope) | 29% | locality |
| `basis` | text | yes | Text, documented consequence or inference | codes: [impact_basis](#codes-impact_basis) | 100% | text |
| `target` | text |  | Who or what was affected, in our words |  | 36% | Las personas buscadas |
| `agent` | text |  | Who did it, in our words |  | 28% | Juan de Escarramad |
| `agent_kind` | text |  | What kind of body or person did it, as the reader found it. Empty = nobody has entered it; not_stated = the source does not say. Never guessed from the type of event. Since release 6.0.45, so older effects are empty | codes: [agent_kind](#codes-agent_kind) | 23% | inquisition |
| `note` | text |  | Free note |  | 1% | Es lo que pide. No se hizo. |

### claims

Layer: statements. The centre of the database. One row = one source says one thing about a person, an event or a collective. Claims that turn out false stay, marked. Rows today: 210,942.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier H-…. Given once and never changed, even if the claim is corrected |  | 100% | H-557f74a0aa67 |
| `subject` | text | yes | Who or what the claim is about | → [`entities`](#entities).`id` | 100% | P-1ae0e08e27ef |
| `predicate` | text | yes | What is said: a property (age, occupation), a tie (mother_of), a part in an event, or a statement about an event or collective. Read it as: subject IS predicate object | codes: [predicate](#codes-predicate) | 100% | occupation |
| `object` | text |  | The other person, event or collective, if any | → [`entities`](#entities).`id` | 35% | E-78762431ad9d |
| `value` | text |  | The content: free text in Spanish, in our words, or a code (see each predicate) |  | 82% | Ocaña |
| `term` | text |  | The word of the source for it, found inside a quotation of the report |  | 12% | condemnatos |
| `term_unconfirmed` | text |  | A word offered as the source's that does not appear inside any quotation. Do not count it as vocabulary of the period |  | 2% | presa |
| `contrast` | text |  | The opposite word, when somebody denies a name: term "converso", contrast "cristiano viejo" |  | <1% | decendientes de Christianos Viejos |
| `tie_kind` | text |  | On tied_to: kind of tie. On father_of and mother_of: birth, adoptive, foster or step; empty = not stated | codes: [tie_kind](#codes-tie_kind) | 3% | birth |
| `date_text` | text |  | Date of the FACT, as entered |  | 50% | 1577-11-23 |
| `date_from` | date |  | Earliest date |  | 45% | 1615-04-30 |
| `date_to` | date |  | Latest date |  | 50% | 1611-12-31 |
| `date_kind` | text |  | What a range means | codes: [date_kind](#codes-date_kind) | 12% | within |
| `date_end` | text |  | End, as entered |  | <1% | 1611 |
| `date_end_to` | date |  | Latest end |  | <1% | 1612-12-31 |
| `date_said` | text |  | When it was said, if that is not the date of the fact |  | 18% | 1570-10-27 |
| `said_from` | date |  | Earliest date on which it was said |  | 18% | 1570-11-14 |
| `said_to` | date |  | Latest date |  | 18% | 1570-10-27 |
| `date_as_written` | text |  | The date as the document gives it, when it counts the year or the days otherwise. date is then the same day in OUR reckoning (year from 1 January) |  | <1% | abra como quatro mes(es) |
| `calendar` | text |  | How the document counts, when it is not the ordinary way. It explains date_as_written: date is already converted | codes: [calendar](#codes-calendar) | — | — |
| `date_basis` | text |  | How the date is known. Empty = whoever entered it did not say | codes: [date_basis](#codes-date_basis) | 3% | from_other_facts |
| `sequence` | whole number |  | Order in the speaker's own account, when the stays have no dates, or of the stops of a journey |  | <1% | 2 |
| `presence` | text |  | On was_in, resides_in and stays_in: what the source says about being there. Empty = simply that they were, or lived, there | codes: [presence](#codes-presence) | 8% | present |
| `journey` | text |  | Name shared by the stops of ONE journey that the source tells. Without it, two places are joined only by us, in order of date |  | <1% | De Málaga a Toledo, con su hermana |
| `why` | text |  | Why they moved, stayed or left, according to the speaker of the claim, in our words. Empty = nobody says it, or nobody noted it |  | <1% | La llevan presa |
| `duration` | text |  | How long, as told: "doce años" |  | <1% | medio año |
| `sort_date` | date |  | Middle of the range, or the sort_date of the event. Only for putting things in order |  | 65% | 1587-01-02 |
| `place_words` | text |  | The place as the document writes it |  | 2% | desta dha Villa |
| `place_text` | text |  | The place by its name today, or the clearest name we can give |  | 19% | Jijona (Alicante) |
| `place_id` | text |  | Place located. Empty if there are rival places: see place_readings | → [`places`](#places).`id` | 18% | L-huerta-de-valdecarabanos-toledo |
| `place_confidence` | number |  | 0 to 100: is it that place? Empty = no doubt was recorded. 50 = the reader marked the place as doubtful: it keeps its place_id, so show the doubt beside it |  | 12% | 97.0 |
| `source_id` | text |  | Source; empty only for ties we infer | → [`sources`](#sources).`id` | 100% | F-57fd8265abc5 |
| `page` | text |  | Page, folio or image |  | 90% | img 2-4 |
| `method` | text |  | How the source was read | codes: [method](#codes-method) | 100% | image |
| `reading_confidence` | number |  | 0 to 100: is the text read correctly? Empty = the reader did not say |  | 7% | 90.0 |
| `interpretation_confidence` | number |  | 0 to 100: is the meaning right? Empty = the reader did not say |  | 5% | 88.0 |
| `modality` | text | yes | With what force it is said | codes: [modality](#codes-modality) | 100% | recorded |
| `speaker` | text |  | Who says it | codes: [speaker](#codes-speaker) | 80% | family |
| `speaker_id` | text |  | The speaker, if in the database: a person, or an office | → [`entities`](#entities).`id` | 27% | P-4b054aba35bb |
| `speaker_name` | text |  | The speaker in words, if not. "not named in the report" = somebody looked |  | 7% | Esteban Mira Caballos |
| `on_behalf_of` | text |  | For whom the speaker speaks (a lawyer, a guardian): identifier or words |  | <1% | P-4786affd4abc |
| `coercion` | text |  | Whether the speaker was under duress. Empty = nobody noted it | codes: [coercion](#codes-coercion) | 1% | prisoner |
| `stance` | text |  | Whether the speaker affirms, denies, doubts… Where assumed names it, "affirms" was supplied by the program: show it as stance_shown of v_group_claims does | codes: [stance](#codes-stance) | 11% | affirms |
| `grounds` | JSON text |  | Reasons the speaker gives for the name or the charge | codes: [grounds](#codes-grounds) | <1% | ["descent"] |
| `said_in` | text |  | The act in which it was said: the hearing, the petition, the sentence | → [`events`](#events).`id` | <1% | E-373096378dcb |
| `decided_by` | text |  | Who decided or ordered it: identifier of an office or person, or words |  | <1% | C-4aff01bc30ba |
| `basis` | text |  | On ties: written in the source or inferred by us. Also "inferred" on other claims that we deduce | codes: [basis](#codes-basis) | 13% | written |
| `probability` | number |  | 0 to 100, for inferred ties and for doubts about identity. Empty = no estimate |  | 2% | 70.0 |
| `arguments` | JSON text |  | Arguments for and against |  | 2% | ["+ Es uno de los 29 lugares del censo"] |
| `status` | text | yes | Whether it stands, and if not, whose word or error it was | codes: [status](#codes-status) | 100% | current |
| `undermined` | text |  | Why its support has fallen, if it has | codes: [undermined](#codes-undermined) | <1% | joined_since |
| `standing` | 0 or 1 | yes | 1 if it can be counted. 0 if it was our error, was superseded or overruled, lost its support, or is only a question. USE THIS TO FILTER |  | 100% | 1 |
| `evidence` | text | yes | What the claim rests on in the source layer | codes: [evidence](#codes-evidence) | 100% | transcribed |
| `reason` | text |  | Why it was corrected, refuted, superseded or overruled |  | <1% | Error de catálogo; la imagen dice Fuente la Encina. |
| `exclude_from_dates` | 0 or 1 | yes | 1 if an age should not be used to compute a birth date |  | 100% | 0 |
| `heard_from` | text |  | From whom the speaker heard it: identifier or words |  | <1% | P-5290c30052ea |
| `alternative_reading` | text |  | Another possible reading |  | <1% | La maltrata |
| `assumed` | JSON text |  | Fields the reader left out and the program filled: modality, stance, place_role, speaker_id… A default, not a reading |  | 50% | ["modality"] |
| `note` | text |  | Free note, ours |  | 12% | El vicario dice que llevará los papeles. |
| `made_by` | text | yes | Reader, builder (from the block of an event or collective) or decision | codes: [made_by](#codes-made_by) | 100% | reader |
| `batch` | text | yes | Batch, or decision:… |  | 100% | gitanos-borrow-1826-1840-01 |
| `subject_record` | text | yes | Record or version the claim was first attached to |  | 100% | P-1ba719e36be3 |
| `object_record` | text |  | The same for the object |  | 35% | E-79731380a843 |

### claim_links

Layer: statements. How one claim depends on another. Rows today: 846.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim | → [`claims`](#claims).`id` | 100% | H-55fae0fd1230 |
| `relation` | text | yes | Superseded by, rests on, rival of, same statement | codes: [claim_relation](#codes-claim_relation) | 100% | rival_of |
| `other_id` | text | yes | The other claim |  | 100% | H-5416e04f94f9 |

### place_readings

Layer: statements. Several possible places for one claim, or a place that goes against the shared list of wordings. Rows today: 65.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim | → [`claims`](#claims).`id` | 100% | H-4718b55569ac |
| `place_text` | text | yes | Name |  | 100% | Luarca (Asturias) |
| `place_id` | text |  | Place located | → [`places`](#places).`id` | 94% | L-lorca-murcia |
| `confidence` | number |  | 0 to 100 |  | 20% | 40.0 |
| `reason` | text |  | Why |  | 20% | Es la más conocida con ese nombre |

### money

Layer: statements. Sums, goods and prices, one row per entry, each the detail of a claim. Rival sums are rival claims: read the speaker before adding. Rows today: 3,036.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier of the entry |  | 100% | M-56da9443e5bf |
| `claim_id` | text | yes | Claim it details: who says it, when, and whether it stands | → [`claims`](#claims).`id` | 100% | H-572b24066e87 |
| `counterpart` | text |  | The other party, if in the database | → [`entities`](#entities).`id` | 31% | P-0a1516f3c3f8 |
| `collected_by` | text |  | Who actually collected it, if neither party (a husband who takes his wife's wage) | → [`entities`](#entities).`id` | 1% | P-33b437d33aea |
| `paid_by` | text |  | Who paid; on freedom_price always | codes: [payer](#codes-payer) | 7% | owner |
| `kind` | text | yes | Kind | codes: [money_kind](#codes-money_kind) | 100% | loan |
| `direction` | text |  | Whether the subject receives or pays. Empty = the source does not settle it, or paid_by says it | codes: [money_direction](#codes-money_direction) | 91% | in |
| `amount` | text | yes | Amount as counted by the source. "?" = no figure given; "none" = the source says there was nothing |  | 100% | 200 sueldo |
| `quantity_min` | number |  | Lowest figure in the smallest unit of the system; empty if it cannot be computed safely |  | 77% | 136.0 |
| `quantity_max` | number |  | Highest figure in the same unit |  | 76% | 136.0 |
| `unit` | text |  | That unit: maravedi, dinero… or the good itself |  | 86% | lembus |
| `system` | text |  | Money of account. Never add across systems | codes: [money_system](#codes-money_system) | 64% | CAS |
| `system_inferred` | 0 or 1 | yes | 1 if we deduced the system from the place |  | 100% | 0 |
| `uncertain` | 0 or 1 | yes | 1 if the figure is approximate, the reading doubtful, or the ratio of the units unchecked |  | 100% | 0 |
| `per` | text |  | Rate: per day, year… Empty = a single sum | codes: [per](#codes-per) | 16% | day |
| `of_sex` | text |  | Filled when the sum is for the women, or for the men, of a mixed group | codes: [sex](#codes-sex) | 1% | male |
| `for_how_many` | number |  | How many people one sum pays for, or buys: 11 for eleven people sold together. Empty = one, or not stated: read words |  | 1% | 1.0 |
| `each` | 0 or 1 | yes | 1 if the sum is for each member of a collective |  | 100% | 0 |
| `times` | number |  | How many days or units were paid at that rate |  | 6% | 2.0 |
| `payment` | text |  | Claimed, ordered, owed, paid… Empty = not recorded | codes: [payment](#codes-payment) | 52% | paid |
| `asset` | text |  | What part of a total it is | codes: [asset](#codes-asset) | 14% | clothing_household |
| `part` | 0 or 1 | yes | 1 if it is a part of a total, or the balance left of a debt, given in the same claim; leave it out of sums |  | 100% | 0 |
| `joint` | text |  | Shared key when several claims quote one single sum for several people; count it once |  | 7% | cura-lirio-1625 |
| `words` | text |  | Words of the source, found inside a quotation |  | 28% | doze m(a)r(avedi)s |
| `our_words` | text |  | The same in our words, or words that could not be confirmed as a quotation |  | 13% | deudas de clientes |

### measures

Layer: statements. Figures that size an event or a collective: people, households, places, time. One row per figure, detail of a claim, so each has a speaker and a source. Rival figures are rival rows. Rows today: 1,014.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier of the entry |  | 100% | Z-544ffff41624 |
| `claim_id` | text | yes | Claim it details: who says it, where, and whether it still stands | → [`claims`](#claims).`id` | 100% | H-5634c4fa5af4 |
| `aspect` | text | yes | What was counted | codes: [aspect](#codes-aspect) | 100% | other |
| `amount` | text | yes | Figure as given: 88 person, 300..400 household, 1500.. person (more than), ..20 person (at most), 300~ person (about), 310\|400 person (two readings), ? person (many, no figure) |  | 100% | 2..3 day |
| `quantity_min` | number |  | Lowest figure; empty if there is none |  | 92% | 5.0 |
| `quantity_max` | number |  | Highest figure; empty if there is none or it is open |  | 89% | 6.0 |
| `unit` | text | yes | What one unit is. Never add or compare across units | codes: [measure_unit](#codes-measure_unit) | 100% | person |
| `uncertain` | 0 or 1 | yes | 1 if approximate or the reading doubtful |  | 100% | 0 |
| `origin` | text | yes | Stated by the speaker, calculated, or estimated | codes: [figure_origin](#codes-figure_origin) | 100% | stated |
| `formula` | text |  | How it was calculated or estimated, and from what |  | 7% | Cuenta de las cabezas de familia escritas en la hoja |
| `per` | text |  | Rate: per day, month, year | codes: [per](#codes-per) | — | — |
| `sex` | text |  | Filled if the figure counts only women or only men | codes: [sex](#codes-sex) | <1% | male |
| `part` | 0 or 1 | yes | 1 if it covers only a part (one kingdom, one day). Leave it out of totals |  | 100% | 0 |
| `out_of` | text |  | Whole it was taken from, if the speaker gives it: 177 house |  | <1% | 100 household |
| `out_of_min` | number |  | Lowest figure of that whole |  | <1% | 100.0 |
| `out_of_max` | number |  | Highest figure of that whole |  | <1% | 100.0 |
| `out_of_id` | text |  | Collective whose population is the whole. The pairing is our choice, not the speaker's. The share is worked out in v_event_share, for every rival figure | → [`entities`](#entities).`id` | — | — |
| `words` | text |  | Words of the source, found inside a quotation |  | 43% | dos |
| `our_words` | text |  | The same in our words, or words that could not be confirmed |  | 22% | Cuento 18 |

### claim_codes

Layer: statements. Household, housing, tax status, literacy, hunger, what a speaker says about consent, and what a proof was. No row means not recorded. Rows today: 2,925.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim it details | → [`claims`](#claims).`id` | 100% | H-56cd389e85dd |
| `code` | text | yes | Situation | codes: [code](#codes-code) | 100% | literacy.cannot_write |
| `figure` | number |  | Figure, for household.size |  | 3% | 3.0 |
| `words` | text |  | Words of the source, if given |  | 1% | es crita de su mano |

### offences

Layer: statements. What a person was charged with or convicted of. A charge, never an identity. Rows today: 9,110.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim that joins person and case. Its modality says if it is a charge or a ruling | → [`claims`](#claims).`id` | 100% | H-56ddba72a0ff |
| `code` | text | yes | Offence | codes: [offence](#codes-offence) | 100% | judaizing |
| `words` | text |  | The charge as worded, found inside a quotation |  | 46% | cartas dirigidas a algunos de los salteadores |
| `our_words` | text |  | The charge in our words, or words that could not be confirmed |  | 47% | hechizos |
| `act` | text |  | The act described, if any |  | 2% | frases sobre Mahoma y sobre su propio entierro |
| `degree` | text |  | Part taken | codes: [degree](#codes-degree) | 1% | accomplice |
| `derived` | 0 or 1 | yes | 1 if a program took it from existing text and nobody has checked it |  | 100% | 0 |

### outcomes

Layer: statements. How a case ended for one person. No row means not recorded, not that there was no ending. Rows today: 4,484.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim that joins person and case; decided_by there says who decided | → [`claims`](#claims).`id` | 100% | H-58550c01fc7d |
| `code` | text | yes | Outcome | codes: [outcome](#codes-outcome) | 100% | convicted |
| `date_text` | text |  | Date as entered |  | 48% | 1491-06-10 |
| `words` | text |  | Words of the source, found inside a quotation |  | 4% | dio liçençia |
| `our_words` | text |  | The same in our words |  | 6% | le avisan de que no diga más palabras así |
| `derived` | 0 or 1 | yes | 1 if a program took it from existing text and nobody has checked it |  | 100% | 0 |

### penalties

Layer: statements. Punishments, one row each, so that they can be counted. Rows today: 4,079.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim that joins person and case; decided_by there says who ordered it | → [`claims`](#claims).`id` | 100% | H-5249912afa75 |
| `kind` | text | yes | Kind of punishment | codes: [penalty](#codes-penalty) | 100% | effigy |
| `amount` | text |  | Amount or length: 200 lash, 10 year, 2000 maravedi, 1 life |  | 17% | 1000 maravedi |
| `quantity_min` | number |  | Lowest figure |  | 17% | 6.0 |
| `quantity_max` | number |  | Highest figure |  | 17% | 6.0 |
| `unit` | text |  | Unit | codes: [penalty_unit](#codes-penalty_unit) | 17% | lash |
| `each` | 0 or 1 | yes | 1 if it is for each of several people; 0 if for this person, or not stated |  | 100% | 0 |
| `joint` | text |  | Shared key when one punishment (a fine, the costs) falls on several people together |  | <1% | fine-8500 |
| `state` | text | yes | Whether it was carried out | codes: [penalty_state](#codes-penalty_state) | 100% | changed |
| `condition` | text |  | For state conditional: only if what |  | 3% | si no cumplía lo mandado |
| `words` | text |  | Words of the source, found inside a quotation |  | 33% | confiscados todos sus bienes |
| `our_words` | text |  | The same in our words: from where they were banished, under what threat |  | 59% | entregaron su estatua al tribunal seglar |
| `derived` | 0 or 1 | yes | 1 if a program took it from existing text and nobody has checked it |  | 100% | 0 |

### harms

Layer: statements. What a person is said to have suffered, in an event or during a stay. Rows today: 2,715.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text | yes | Claim that joins person and event or place. Its speaker says who tells it | → [`claims`](#claims).`id` | 100% | H-537317f8b45b |
| `code` | text | yes | Harm | codes: [harm](#codes-harm) | 100% | confinement |
| `words` | text |  | Words of the source, found inside a quotation |  | 29% | fue cautiuo de Raxamora |
| `our_words` | text |  | The same in our words, or words that could not be confirmed |  | 47% | embargo de los bienes |

### group_bases

Layer: statements. On what basis somebody defines a group, or says that a person is one of it: blood, trade, way of life… One row for each basis, so one act can have several. It is what that speaker says, never what the group was. What WE conclude is not here: it stays in claims.grounds, with the speaker researcher. Rows today: 1,422.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | The claim in which it is said | → [`claims`](#claims).`id` | 70% | H-4fb2af3d162e |
| `event_id` | text |  | The event in which it is said, such as a law | → [`events`](#events).`id` | 7% | E-5bda19559a4c |
| `argument_id` | text |  | The argument in which it is said | → [`arguments`](#arguments).`id` | 22% | AG-47ed5b3483c4 |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-54715705423b |
| `page` | text |  | Where in the document |  | 91% | img 315 |
| `group_code` | text |  | The group, by our code. Empty if our list has none for the name, such as "castellano" | → [`groups`](#groups).`code` | 100% | LEG.ENSLAVED |
| `group_named` | text |  | The name that the speaker uses, as written. Empty if they use none |  | 50% | de religion Judio |
| `basis` | text | yes | What the definition rests on | codes: [grounds](#codes-grounds) | 100% | conduct |
| `words` | text | yes | The exact words |  | 100% | el dicho luis era a la saçon mayor de doçe años |
| `told` | text | yes | Whether the words say it, the name carries it, or a reader deduced it | codes: [basis_told](#codes-basis_told) | 100% | stated |
| `use` | text | yes | What the speaker does with it: it defines, it is a sign, it proves, or it is rejected | codes: [basis_use](#codes-basis_use) | 100% | defines |
| `speaker` | text | yes | Who says it | codes: [speaker](#codes-speaker) | 100% | lawyer |
| `speaker_name` | text |  | Name or description of whoever says it |  | 62% | El rey |
| `sure` | whole number | yes | 1 to 3: how clear it is that the words say this |  | 100% | 3 |
| `found_by` | whole number | yes | How many independent readers found it |  | 100% | 1 |
| `note` | text |  | Note |  | 52% | It tells which beggars must leave. All are beggars. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | base-de-cada-nombre-03 |

### basis_readings

Layer: statements. Which mentions of a group were read to find on what basis it is defined, and what the reading gave, also when the words do not say. One row for each mention. It is the total against which group_bases can be counted: a mention without a row here has not been read for this. Rows today: 7,144.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | The claim in which the group is named | → [`claims`](#claims).`id` | 93% | H-54fc0667a8e4 |
| `event_id` | text |  | The event in which it is named, such as a law | → [`events`](#events).`id` | 1% | E-5c13953c4ef5 |
| `argument_id` | text |  | The argument in which it is named | → [`arguments`](#arguments).`id` | 6% | AG-48ed5de5abbf |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-62a9cb70090c |
| `group_code` | text |  | The group, by our code | → [`groups`](#groups).`code` | 100% | LEG.FOREIGNER |
| `group_named` | text |  | The name that the speaker uses, as written |  | 30% | cristiano nuevo de moro |
| `result` | text | yes | said, silent or unclear | codes: [basis_reading](#codes-basis_reading) | 100% | silent |
| `words_seen` | text | yes | How much was read to say so | codes: [words_seen](#codes-words_seen) | 100% | all_we_hold |
| `same_words_as` | text |  | Another claim resting on the same words, where the rows of group_bases stand. Several people named in one line share one ground: count it once | → [`claims`](#claims).`id` | 41% | H-01a57477ee0f |
| `found_by` | whole number | yes | How many independent readers read it |  | 100% | 1 |
| `note` | text |  | Note |  | 1% | El mismo testigo no da razón. Pedro y ella dicen «lora». |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | base-de-cada-nombre-03 |

### group_consequences

Layer: statements. What a speaker says must follow, or orders, because somebody is called by the name of a group. It is the second half of group_bases: basis to name, and name to consequence. No row means that nobody noted one, not that there was none. Rows today: 416.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier GC-… |  | 100% | GC-58fc40bf4bee |
| `claim_id` | text |  | The claim in which it is said | → [`claims`](#claims).`id` | 61% | H-5896bb690ad0 |
| `event_id` | text |  | The event in which it is said, such as a law | → [`events`](#events).`id` | 18% | E-4f612e52376f |
| `argument_id` | text |  | The argument in which it is said | → [`arguments`](#arguments).`id` | 21% | AG-54640d494fb7 |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-567052e078fc |
| `page` | text |  | Where in the document |  | 84% | img 32 |
| `group_code` | text |  | The group, by our code. Empty if our list has none, or if a joined name ("xitano e bagabundo") takes two | → [`groups`](#groups).`code` | 97% | HEA.DISABILITY |
| `group_named` | text |  | The name that the speaker uses, as written |  | 55% | falta de Juicio |
| `domain` | text |  | What part of life it touches. Empty if the words do not say: "castigado" | codes: [domain](#codes-domain) | 98% | liberty |
| `direction` | text | yes | Whether the consequence itself is for worse or for better, also when it is contested or undone | codes: [direction](#codes-direction) | 100% | worsens |
| `words` | text | yes | The exact words |  | 100% | heran moriscos del dicho rreino de granada |
| `told` | text | yes | Whether the words tie it to the name, or a reader does | codes: [basis_told](#codes-basis_told) | 100% | stated |
| `stance` | text | yes | Asserted, contested or undone | codes: [consequence_stance](#codes-consequence_stance) | 100% | asserted |
| `even_if` | 0 or 1 | yes | 1 if the name is granted only for the sake of argument. Never an admission |  | 100% | 0 |
| `undoes_id` | text |  | The consequence that this one takes back | → [`group_consequences`](#group_consequences).`id` | 2% | GC-8562e083ba6b |
| `basis_words` | text |  | The words of the ground to which the document itself ties it, if it does |  | 14% | negra tullida |
| `speaker` | text | yes | Who says it here | codes: [speaker](#codes-speaker) | 100% | inquisition |
| `speaker_name` | text |  | Name or description of whoever says it |  | 70% | El síndico de los Estados de Navarra |
| `act_by` | text |  | Who did the act, when the speaker only tells it |  | 44% | La Inquisición de Toledo |
| `only_known_from_this_side` | 0 or 1 | yes | 1 if we know it only through a party with an interest in it |  | 100% | 0 |
| `sure` | whole number | yes | 1 to 3: how clear it is that the words say this |  | 100% | 3 |
| `found_by` | whole number | yes | How many independent readers found it |  | 100% | 1 |
| `note` | text |  | Note |  | 68% | Le embargan el dinero de las curas. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | bases-rasgos-y-consecuencias-argumentos-01 |

### group_attributes

Layer: statements. A trait or a deed that a speaker ties to those who bear the name of a group: that they steal, that they are clean, that they dance. It is neither what makes somebody one of them (group_bases) nor what should be done with them (group_consequences). To deny a trait is not to deny the name. Rows today: 240.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | The claim in which it is said | → [`claims`](#claims).`id` | 56% | H-44f36f655430 |
| `event_id` | text |  | The event in which it is said, such as a law | → [`events`](#events).`id` | 14% | E-4c6e2d60e2b7 |
| `argument_id` | text |  | The argument in which it is said | → [`arguments`](#arguments).`id` | 30% | AG-529bbe5c8814 |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-3eab2dd92f39 |
| `page` | text |  | Where in the document |  | 97% | img 315 |
| `group_code` | text |  | The group, by our code. Empty if our list has none | → [`groups`](#groups).`code` | 100% | COM.VAQUEIRO |
| `group_named` | text |  | The name that the speaker uses, as written. Empty if they use none |  | 65% | de su tierra |
| `what_es` | text | yes | The trait, in a few plain words, in Spanish. Ours |  | 100% | Que son vasallos honrados y hombres buenos, como los demás |
| `what_en` | text | yes | The same, in English |  | 100% | That they will live by their work |
| `words` | text | yes | The exact words |  | 100% | es berberisca adonde se usa mucho |
| `told` | text | yes | Whether the words tie it to the name, or a reader does | codes: [basis_told](#codes-basis_told) | 100% | stated |
| `stance` | text | yes | What the speaker does with it: affirms, denies, mocks or reports it | codes: [attribute_stance](#codes-attribute_stance) | 100% | affirmed |
| `of_whom` | text |  | Of the whole group, not of all, or only of these people. Always there when it is denied | codes: [attribute_of](#codes-attribute_of) | 76% | all |
| `speaker` | text | yes | Who says it | codes: [speaker](#codes-speaker) | 100% | lawyer |
| `speaker_name` | text |  | Name or description of whoever says it |  | 92% | El promotor fiscal Diego Ortiz de Angulo |
| `sure` | whole number | yes | 1 to 3: how clear it is that the words say this |  | 100% | 3 |
| `found_by` | whole number | yes | How many independent readers found it |  | 100% | 1 |
| `note` | text |  | Note |  | 56% | Habla de una sola gitana, que no conocía. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | bases-rasgos-y-consecuencias-argumentos-01 |

### rules_invoked

Layer: statements. A rule that somebody leans on in a document: a law, a privilege, a statute, a custom. What it orders is told as the one who invokes it tells it. That somebody invokes a rule does not show that it existed, that it said so, or that it was obeyed. Rows today: 515.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | The claim in which it is invoked | → [`claims`](#claims).`id` | — | — |
| `event_id` | text |  | The event in which it is invoked, if it is not in a claim | → [`events`](#events).`id` | 100% | E-520247c93964 |
| `source_id` | text | yes | The document in which it is invoked | → [`sources`](#sources).`id` | 100% | F-62ad69920e0f |
| `page` | text |  | Where in the document |  | 100% | img 230 |
| `rule` | text | yes | Which rule: kind, who gave it, date, as far as the document says |  | 100% | El rigor del derecho pedía más castigo |
| `rule_event_id` | text |  | The rule itself, if it is one of our events | → [`events`](#events).`id` | — | — |
| `rule_source_id` | text |  | The document or edition of the rule itself, if we have it | → [`sources`](#sources).`id` | — | — |
| `given_as` | text | yes | How the document gives it: copied, summarised, only named | codes: [rule_given](#codes-rule_given) | 100% | summarised |
| `rule_read` | text | yes | Whether we have read the rule itself | codes: [rule_read](#codes-rule_read) | 100% | not_read |
| `words` | text |  | What it orders, in the words of the document that invokes it |  | 99% | en publica forma |
| `our_words` | text |  | What it orders, in our words |  | — | — |
| `invoked_by` | text | yes | Who invokes it | codes: [speaker](#codes-speaker) | 100% | inquisition |
| `invoked_by_name` | text |  | Name or description of whoever invokes it |  | 100% | El letrado Juan Díaz Suelto |
| `only_known_from_this_side` | 0 or 1 | yes | 1 if we know the rule only because this party, with an interest in the case, cites it |  | 100% | 0 |
| `note` | text |  | Note |  | 63% | Es lo que él sostiene. Al final paga. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | toledo-diego-ruiz-abarca-almagro-1783-01 |

### unverified_quotes

Layer: statements. Text that a batch offered as a quotation and that could not be confirmed as the words of a source. Not evidence until a reader confirms it. Rows today: 1,949.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | Claim | → [`claims`](#claims).`id` | 78% | H-559e14cacfeb |
| `event_id` | text |  | Event | → [`events`](#events).`id` | 22% | E-58077d7509d4 |
| `source_id` | text | yes | Source it is attributed to | → [`sources`](#sources).`id` | 100% | F-5f2f0ba3e84f |
| `page` | text |  | Page |  | 73% | img 1096 |
| `text` | text | yes | The text |  | 100% | desia la Pobre viuda que la Justicia podia quanto queria |
| `why` | text | yes | Why it was not accepted | codes: [unverified](#codes-unverified) | 100% | not_literal |

### place_names

Layer: statements. The names that a place has had, each with the document that gives it and the date. The name of today is in places. Rows today: 117.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier PN-… |  | 100% | PN-6591687d60aa |
| `place_id` | text |  | Place. Empty if it is not located yet | → [`places`](#places).`id` | 79% | L-el-escorial-madrid |
| `place_text` | text | yes | The place, as entered |  | 100% | Conflent (Francia) |
| `name` | text | yes | The name, letter by letter as the source gives it |  | 100% | biruiesca |
| `language` | text |  | Language of the name (ISO 639-3) |  | 100% | spa |
| `kind` | text | yes | What kind of name it is | codes: [place_name_kind](#codes-place_name_kind) | 100% | in_a_document |
| `date_text` | text |  | When it was used, as entered. 1512 = it is found in 1512, and says nothing of the years around it |  | 100% | 1560 |
| `date_from` | date |  | Earliest date |  | 100% | 1560-01-01 |
| `date_to` | date |  | Latest date |  | 100% | 1560-12-31 |
| `date_kind` | text |  | What a range means | codes: [date_kind](#codes-date_kind) | — | — |
| `date_end` | text |  | End, as entered |  | — | — |
| `date_end_to` | date |  | Latest end |  | — | — |
| `source_id` | text | yes | Who says so | → [`sources`](#sources).`id` | 100% | F-4dd2a99adb1d |
| `page` | text |  | Where in the source |  | 100% | img 202 |
| `words` | text |  | The words of the source |  | 91% | en ball(adol)id le tubieron preso |
| `note` | text |  | Note |  | 15% | Hoy Villarrubia de Santiago. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | toledo-eleno-cespedes-1587-02 |

### place_relations

Layer: statements. What a place was part of, who ruled it, and which court or bishopric it belonged to, each with its source and its dates. province, region and country in the table places are those of today: these are those of the time. Rows today: 31.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier PR-… |  | 100% | PR-670c515876cd |
| `place_id` | text |  | Place. Empty if it is not located yet | → [`places`](#places).`id` | 97% | L-cerdana-girona |
| `place_text` | text | yes | The place, as entered |  | 100% | Cerdaña (Girona) |
| `relation` | text | yes | What it is to the other | codes: [place_relation](#codes-place_relation) | 100% | ruled_by |
| `other_place_id` | text |  | The larger territory, the earlier site, the other place | → [`places`](#places).`id` | 42% | L-francia-francia |
| `other_text` | text |  | The other place, as entered |  | 90% | Corona de Aragón |
| `collective_id` | text |  | Or the court, lord, chapter or other body | → [`actors`](#actors).`id` | 10% | C-a2e6ea217c98 |
| `date_text` | text |  | When it was so, as entered. 1659-11-07.. = from that day on; 1512 = it was so in 1512, and nothing more |  | 100% | 1527-12-20 |
| `date_from` | date |  | Earliest date |  | 100% | 1527-12-20 |
| `date_to` | date |  | Latest date. Empty with a date_from = nothing here says when it ended |  | 87% | 1511-05-20 |
| `date_kind` | text |  | What a range means | codes: [date_kind](#codes-date_kind) | — | — |
| `date_end` | text |  | End, as entered |  | — | — |
| `date_end_to` | date |  | Latest end |  | — | — |
| `event_id` | text |  | The event that brought it about: a treaty, a sale, a division | → [`events`](#events).`id` | 16% | E-4917778a92a7 |
| `source_id` | text | yes | Who says so | → [`sources`](#sources).`id` | 100% | F-5b328ea5096b |
| `page` | text |  | Where in the source |  | 100% | img 3 |
| `words` | text |  | The words of the source |  | 90% | In recuperacione comitatuum predictorum |
| `our_words` | text |  | What the source says, in our words, if they cannot be copied |  | 68% | El documento dice que la villa es de la orden de Calatrava |
| `sure` | whole number | yes | 3 the source says it outright, 2 it follows from what it says, 1 doubtful |  | 100% | 3 |
| `note` | text |  | Note |  | 16% | El impreso repite «de». |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | rosellon-soberania-1493-1659-01 |

### institution_relations

Layer: statements. Whom an institution answered to, where its appeals went, what it was a section of, where it sat, over what territory and in what matters it could act. Each with its source and its dates. Rows today: 42.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier IR-… |  | 100% | IR-53c83008fa14 |
| `institution_id` | text | yes | The institution | → [`actors`](#actors).`id` | 100% | C-62deaf6a11b4 |
| `relation` | text | yes | What it is to the other | codes: [institution_relation](#codes-institution_relation) | 100% | appeals_go_to |
| `other_id` | text |  | The other institution | → [`actors`](#actors).`id` | 93% | C-bd2b692ed72a |
| `place_id` | text |  | The town of its seat, or its territory | → [`places`](#places).`id` | 7% | L-valladolid-valladolid |
| `place_text` | text |  | The place, as entered |  | 7% | Valladolid |
| `matter` | text |  | The matters or persons it could act on |  | — | — |
| `date_text` | text |  | When it was so, as entered |  | 100% | 1569 |
| `date_from` | date |  | Earliest date |  | 100% | 1569-01-01 |
| `date_to` | date |  | Latest date |  | 100% | 1569-12-31 |
| `date_kind` | text |  | What a range means | codes: [date_kind](#codes-date_kind) | — | — |
| `date_end` | text |  | End, as entered |  | — | — |
| `date_end_to` | date |  | Latest end |  | — | — |
| `event_id` | text |  | The event that brought it about | → [`events`](#events).`id` | — | — |
| `source_id` | text | yes | Who says so | → [`sources`](#sources).`id` | 100% | F-5306522c4cd1 |
| `page` | text |  | Where in the source |  | 83% | imagen 2 |
| `words` | text |  | The words of the source |  | 83% | el licenciado Aguilar, nuestro corregidor de Vizcaya |
| `our_words` | text |  | What the source says, in our words |  | 17% | La Suprema desautoriza varias condenas del inquisidor Gual. |
| `sure` | whole number | yes | 3 the source says it outright, 2 it follows from what it says, 1 doubtful |  | 100% | 3 |
| `note` | text |  | Note |  | 2% | El papel dice «cibdad é obispado». |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | instituciones-01 |

### institution_powers

Layer: statements. What an institution could do to somebody, claimed that it could, or was told that it could not, each with its source. It is not a list of what it did: that is in v_institution_effects. Rows today: 663.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier IP-… |  | 100% | IP-5b35885ce5fe |
| `institution_id` | text | yes | The institution | → [`actors`](#actors).`id` | 100% | C-4aff01bc30ba |
| `power` | text | yes | What it could do | codes: [power](#codes-power) | 100% | hold_in_prison |
| `stance` | text | yes | Whether it has it, claims it or is denied it | codes: [power_stance](#codes-power_stance) | 100% | has |
| `over_whom` | text |  | To whom |  | 98% | Los bienes de un preso, por delante de los acreedores |
| `limits` | text |  | With what limit |  | — | — |
| `date_text` | text |  | When, as entered |  | 100% | 1562 |
| `date_from` | date |  | Earliest date |  | 100% | 1562-01-01 |
| `date_to` | date |  | Latest date |  | 100% | 1562-12-31 |
| `date_kind` | text |  | What a range means | codes: [date_kind](#codes-date_kind) | — | — |
| `date_end` | text |  | End, as entered |  | — | — |
| `date_end_to` | date |  | Latest end |  | — | — |
| `rule_event_id` | text |  | The rule that it rests on | → [`events`](#events).`id` | — | — |
| `source_id` | text | yes | Who says so | → [`sources`](#sources).`id` | 100% | F-62ad69920e0f |
| `page` | text |  | Where in the source |  | 100% | img 203 |
| `words` | text |  | The words of the source |  | 100% | entro pressa en estas carceles |
| `our_words` | text |  | What the source says, in our words |  | — | — |
| `sure` | whole number | yes | 3 the source says it outright, 2 it follows, 1 doubtful |  | 100% | 3 |
| `note` | text |  | Note |  | 2% | Le da el convento por cárcel. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | toledo-eleno-cespedes-1587-01 |

### institution_acts

Layer: statements. Which institution, through which office and which person, did what in an event or a claim. basis says how we know that it was that body: its words, the case, only the town, or a guess from the shelfmark. Rows today: 2,916.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier IA-… |  | 100% | IA-5691a0b60a25 |
| `claim_id` | text |  | The claim it is about | → [`claims`](#claims).`id` | — | — |
| `event_id` | text |  | Or the event | → [`events`](#events).`id` | 100% | E-5329a7815d10 |
| `institution_id` | text |  | The institution. Empty if only its officer is named | → [`actors`](#actors).`id` | 98% | C-4aff01bc30ba |
| `body_named` | text |  | The body, as the source writes it |  | 1% | La gobernación de Ocaña |
| `office` | text |  | The office of whoever acted, as written: juez de instrucción interino |  | 74% | Inquisidor |
| `person_id` | text |  | Whoever acted for it, if in persons | → [`actors`](#actors).`id` | 47% | P-5e568a197884 |
| `person_named` | text |  | Or the name, as written |  | 25% | Franco |
| `role` | text | yes | What it did | codes: [institution_role](#codes-institution_role) | 100% | investigated |
| `basis` | text | yes | How we know that it was this body | codes: [act_basis](#codes-act_basis) | 100% | in_the_words |
| `source_id` | text | yes | Source | → [`sources`](#sources).`id` | 100% | F-5abfcf7507f6 |
| `page` | text |  | Where in the source |  | 86% | img 30 |
| `words` | text |  | The words of the source |  | 83% | ante mi el pres(en)te. Secreta(ri)o. de la Ynq(uisici)on. |
| `our_words` | text |  | What the source says, in our words |  | 30% | El señor multa a los vaqueros que riñen. |
| `sure` | whole number | yes | 3 the source says it outright, 2 it follows, 1 doubtful |  | 100% | 3 |
| `note` | text |  | Note |  | 2% | Lo cuentan los arrendatarios de las aduanas. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | instituciones-01 |

### source_makers

Layer: statements. Which institution made a document, asked for it, published it or keeps it. It is not who speaks in it: the writ of a court carries the words of both sides. Rows today: 4,150.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-59d119bee843 |
| `institution_id` | text |  | The institution | → [`actors`](#actors).`id` | 87% | C-798a201b7039 |
| `kind` | text |  | Only its kind, if we do not know which one | codes: [institution_kind](#codes-institution_kind) | 13% | parish |
| `role` | text | yes | What it had to do with the document | codes: [maker_role](#codes-maker_role) | 100% | made |
| `basis` | text | yes | How we know | codes: [act_basis](#codes-act_basis) | 100% | from_the_shelfmark |
| `words` | text |  | The words that say it |  | 6% | Tribunal de la Inquisición de Toledo |
| `sure` | whole number | yes | 3 the document says it, 2 it follows, 1 doubtful |  | 100% | 2 |
| `note` | text |  | Note |  | 3% | Lo dice la página del archivo. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | instituciones-01 |

### argument_texts

Layer: statements. One occasion on which somebody gives reasons: a claim, an answer, a ruling, a petition. docs/ARGUMENTS.md explains how the four tables of arguments are made and what they cannot show. Rows today: 1,667.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier AT-… |  | 100% | AT-55fe37fc85ee |
| `batch` | text | yes | File it came in |  | 100% | toledo-ambrosio-montes-saludador-1655-04 |
| `position` | whole number | yes | Order in the file: the order in which the document gives them |  | 100% | 6 |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-5624443c0613 |
| `images` | JSON text | yes | The images of the document where the text is |  | 100% | [244, 245] |
| `speaker_label` | text | yes | Who speaks, as a name or a description |  | 100% | El licenciado don Pedro Hurtado Martínez, letrado de Isabel |
| `speaker_persons` | JSON text |  | Identifiers of the speakers who have a record |  | 88% | ["P-559bdefd81ad"] |
| `composed_by` | text | yes | Who chose the words | codes: [composed_by](#codes-composed_by) | 100% | not_stated |
| `reaches_us` | text | yes | Whether the text itself is there, or somebody else reports it | codes: [reaches_us](#codes-reaches_us) | 100% | not_stated |
| `kind` | text | yes | Kind of text | codes: [argument_text_kind](#codes-argument_text_kind) | 100% | order |
| `for_whom` | text |  | On whose behalf |  | 25% | Luis García |
| `to_whom` | text |  | To whom |  | 98% | La Inquisición de Toledo |
| `date_text` | text |  | When, as we write it |  | 100% | 1572-07-30 |
| `date_from` | date |  | Earliest date |  | 99% | 1573-06-11 |
| `date_to` | date |  | Latest date |  | 100% | 1573-09-14 |
| `place` | text |  | Where, in words |  | 95% | Tineo |
| `place_id` | text |  | Where, if the place is in our list | → [`places`](#places).`id` | 91% | L-segovia-segovia |
| `answers` | JSON text |  | Identifiers of the texts that it replies to or decides on |  | 22% | ["AT-60ebf96a89d5", "AT-5384fb011bbc"] |
| `reasons` | text |  | Only for decisions read whole: whether they give reasons. Nobody guesses a reason that is not given | codes: [reasons_given](#codes-reasons_given) | 81% | given |
| `discourse` | text |  | In what setting the words were used: not the trade of the speaker, nor the kind of book where we read them. Empty until somebody has read the text for it | codes: [discourse](#codes-discourse) | 100% | legal |
| `discourse_sure` | whole number |  | How clear the setting is, 1 to 3 |  | 100% | 3 |
| `discourse_why_es` | text |  | Why this setting, in Spanish |  | 100% | Se dijo ante la Inquisición |
| `discourse_why_en` | text |  | The same, in English |  | 100% | Said or written for the Inquisition |
| `asks_es` | text |  | What the speaker wants, in Spanish |  | 47% | Que la den por libre y la suelten |
| `asks_en` | text |  | The same, in English |  | 47% | That he be declared free. |
| `note_es` | text |  | Note, in Spanish |  | 5% | El día se lee con duda. |
| `note_en` | text |  | Its English translation |  | — | — |

### arguments

Layer: statements. One reason, claim, denial, request or order that turns on somebody belonging to a group, with the exact words. It is always somebody's, and never a fact about a person or a group. It gives nobody a name, and their number measures nothing. Rows today: 3,446.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier AG-… |  | 100% | AG-5459ab707079 |
| `batch` | text | yes | File it came in |  | 100% | toledo-ambrosio-montes-saludador-1648-01 |
| `position` | whole number | yes | Order in the file: the order in which the document gives them |  | 100% | 12 |
| `text_id` | text | yes | The occasion on which it was said | → [`argument_texts`](#argument_texts).`id` | 100% | AT-510d8e39e612 |
| `source_id` | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-50a9bce87867 |
| `image` | whole number | yes | The image of the document |  | 100% | 11 |
| `words` | text | yes | The exact words, letter by letter |  | 100% | estaua sana al t(iem)po q(ue) comya la Carne |
| `gist_es` | text | yes | A paraphrase in one plain sentence. It only helps to read the words |  | 100% | Hay que castigar a quien lo marcó como esclavo. |
| `gist_en` | text |  | The same, in English |  | 100% | He swore falsely out of fear of torture. |
| `group_named` | text |  | The name that the text uses for the group, as it writes it. Empty if it names none |  | 25% | gitanos |
| `kind` | text | yes | What the reason rests on | codes: [argument_kind](#codes-argument_kind) | 100% | measure |
| `side` | text | yes | For or against those to whom the name is applied, in this dispute | codes: [argument_side](#codes-argument_side) | 100% | against |
| `act` | text | yes | What the speaker does with it | codes: [argument_act](#codes-argument_act) | 100% | states |
| `even_if` | 0 or 1 | yes | 1 if it is said only for the sake of argument ("even if he were a gitano"). Never an admission |  | 100% | 0 |
| `sure` | whole number | yes | 1 to 3: how clear it is that the words say this |  | 100% | 3 |
| `found_by` | whole number | yes | How many independent readers found it, 1 or 2 |  | 100% | 1 |
| `differences` | text |  | Where two readers did not agree, both answers |  | 1% | kind: comparison \| status or right |
| `note_es` | text |  | Note, in Spanish |  | <1% | — |

### argument_links

Layer: statements. Which argument answers, settles or repeats which other. Rows today: 1,973.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier AL-… |  | 100% | AL-55cb1025600e |
| `batch` | text | yes | File it came in |  | 100% | argumentos-ocho-documentos-01 |
| `from_id` | text | yes | The later argument | → [`arguments`](#arguments).`id` | 100% | AG-4f08fb6e1785 |
| `to_id` | text | yes | The argument that it answers, decides on or takes up | → [`arguments`](#arguments).`id` | 100% | AG-51353b684eb3 |
| `kind` | text | yes | What it does with the other | codes: [argument_link_kind](#codes-argument_link_kind) | 100% | answers |
| `basis` | text | yes | Whether the document itself ties them, or a reader did | codes: [argument_link_basis](#codes-argument_link_basis) | 100% | inferred |
| `found_by` | whole number | yes | How many independent readers found it, 1 or 2 |  | 100% | 1 |
| `note_es` | text |  | Note, in Spanish |  | <1% | — |

### works

Layer: statements. Novels, tales, plays, songs and the like that speak of a group. A work shows what was written, and not what happened. The book that carries it is one of the documents (sources), and its words are among the passages. Its characters and scenes are not persons or events of the database, and no figure or network may mix them. Rows today: 141.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier WK-… |  | 100% | WK-4f9ca164a843 |
| `batch` | text | yes | File it came in |  | 100% | literatura-gitanos-lorca-01 |
| `position` | whole number | yes | Order in the file |  | 100% | 1 |
| `title` | text | yes | Title |  | 100% | El negro mas prodigioso |
| `part_of` | text |  | The book it belongs to |  | 13% | Novelas exemplares |
| `author` | text | yes | Author, as we write the name |  | 100% | Francisco de Rojas Zorrilla |
| `form` | text | yes | Kind of work | codes: [work_form](#codes-work_form) | 100% | play |
| `language` | text | yes | Language |  | 100% | es |
| `written` | text |  | When it was written, as we write the date |  | 38% | ..1813 |
| `first_printed` | text |  | When it was first printed |  | 43% | 1615 |
| `dates_note_es` | text |  | Note about the dates, in Spanish |  | 96% | La portada dice 1613. No se ha visto si hay otra impresión. |
| `truth` | text | yes | Whether the work presents what it tells as invented or as true | codes: [work_truth](#codes-work_truth) | 100% | fiction |
| `discourse` | text | yes | In what setting the words were used | codes: [discourse](#codes-discourse) | 100% | literary |
| `read` | text | yes | How much of it was read | codes: [work_read](#codes-work_read) | 100% | whole |
| `read_note_es` | text | yes | Exactly what was read, in Spanish |  | 100% | Leída entera en imagen, los tres actos, ff. 128r-151r. |
| `groups` | JSON text |  | Groups that the work speaks of | codes: [groups](#groups) | 91% | ["DIS.SORCERY", "ORI.INDIGENOUS"] |
| `summary_es` | text | yes | Summary, in Spanish. Ours |  | 100% | — |
| `summary_en` | text | yes | The same, in English |  | 100% | — |
| `refers_to` | JSON text |  | Records of the database that the work is about, each with its reason: {id, why_es} |  | 4% | — |

### work_editions

Layer: statements. The copy of a work that was opened: which document carries which work. A book with three plays has three rows with one source_id, and a work read in two books has two rows. Rows today: 149.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier WE-… |  | 100% | WE-46643adab282 |
| `batch` | text | yes | File it came in |  | 100% | literatura-gitanos-maragatos-01 |
| `position` | whole number | yes | Order in the file |  | 100% | 1 |
| `work_id` | text | yes | The work | → [`works`](#works).`id` | 100% | WK-506a12e4b309 |
| `title` | text | yes | Title of the book, as printed |  | 100% | Gloria, 7.ª edición, dos partes |
| `place` | text | yes | Place of printing |  | 100% | Madrid |
| `printer` | text | yes | Printer or publisher |  | 100% | Imprenta de Domingo y Mompié |
| `year` | text | yes | Year printed on it |  | 100% | 1813 |
| `edition_kind` | text | yes | First, later, collected, facsimile, modern | codes: [edition_kind](#codes-edition_kind) | 100% | later |
| `url` | text | yes | Link that opens it |  | 100% | https://archive.org/details/discursosforens00valdgoog |
| `page_images_es` | text | yes | How a page is found among the images, in Spanish |  | 100% | p. 36 = imagen 42; siempre seis más |
| `opened_on` | date | yes | When it was opened |  | 100% | 2026-12-28 |
| `read_from` | text | yes | Image, or text read by a machine | codes: [work_read_from](#codes-work_read_from) | 100% | image |
| `reuse` | text | yes | Whether its text may be copied |  | 100% | free |
| `holder` | text |  | Who keeps the copy |  | 95% | Boston Public Library |
| `source_id` | text | yes | The document: the book, among all the others | → [`sources`](#sources).`id` | 100% | F-5552451af345 |
| `note_es` | text |  | Note, in Spanish |  | 90% | La portada dice «correjida». Lleva grabados. |

### characters

Layer: statements. Those who appear in a work. Never persons of the database. Rows today: 1,798.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier CH-… |  | 100% | CH-5404e1e5e318 |
| `batch` | text | yes | File it came in |  | 100% | literatura-gonzalez-del-castillo-01 |
| `position` | whole number | yes | Order in the file |  | 100% | 7 |
| `work_id` | text | yes | The work | → [`works`](#works).`id` | 100% | WK-6a893a48a480 |
| `name` | text | yes | Name as the work gives it, or a description |  | 100% | El pregonero |
| `other_names` | JSON text |  | Other names in the work |  | 15% | ["Filey"] |
| `kind` | text | yes | Invented, or a real person put into a fiction | codes: [character_kind](#codes-character_kind) | 100% | fictional |
| `sex` | text | yes | As the work presents them | codes: [character_sex](#codes-character_sex) | 100% | group |
| `age` | text |  | Age, in the words of the work |  | 5% | de mas de cinquenta |
| `groups` | JSON text |  | The groups that the work gives them: {code, word, said_by, passage_id} |  | 45% | — |
| `summary_es` | text | yes | Who they are in the work, in Spanish. Ours |  | 100% | El rey premia a Estela. La reina la echa por celos. |
| `summary_en` | text | yes | The same, in English |  | 100% | Commoners and soldiers who demand Raquel's death. |
| `pages` | text | yes | Where they appear |  | 100% | pp. 1-32 |
| `turns_out_es` | text |  | What the work reveals at the end, in Spanish |  | 4% | Es el padre de Carlitos. |
| `turns_out_en` | text |  | The same, in English |  | 4% | He is not a gitano. |
| `real_actor_id` | text |  | The person or the one particular collective of the database that they are taken from. Only a pointer: what the work tells never enters that record, and a pointer to a collective says nothing about any of its members. A whole people is not a collective: it goes in groups | → [`actors`](#actors).`id` | <1% | P-240e977f3356 |
| `real_person_id` | text |  | The same if it is a person; empty for a collective | → [`actors`](#actors).`id` | <1% | P-240e977f3356 |
| `real_person_basis_es` | text |  | Who makes the identification, and how sure it is |  | <1% | — |

### episodes

Layer: statements. What happens in a work, in order. Never events of the database. Rows today: 1,151.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier EP-… |  | 100% | EP-5cb0229565ac |
| `batch` | text | yes | File it came in |  | 100% | literatura-guanches-01 |
| `position` | whole number | yes | Order in the file |  | 100% | 5 |
| `work_id` | text | yes | The work | → [`works`](#works).`id` | 100% | WK-712e693c87da |
| `story_order` | whole number | yes | Order in the story |  | 100% | 4 |
| `title_es` | text | yes | Title, in Spanish. Ours |  | 100% | El rechazo a la vuelta |
| `title_en` | text | yes | The same, in English |  | 100% | Rehearsing without rest |
| `what_es` | text | yes | What happens, in Spanish. Ours |  | 100% | La Reyna lo declara sin culpa y lo deja ir. |
| `what_en` | text | yes | The same, in English |  | 100% | He leaves them property in his will. |
| `by_ids` | JSON text |  | Characters who do it |  | 91% | ["CH-4e393c4d3dd5"] |
| `to_ids` | JSON text |  | Characters to whom it is done |  | 91% | ["CH-4c7cb41e178d", "CH-b62201787031"] |
| `acts` | JSON text |  | What kind of act, with the codes used for real events, so that both can be compared and never added | codes: [mechanism](#codes-mechanism) | 76% | ["attack"] |
| `place` | text | yes | Place, as the work gives it |  | 100% | La isla de la Guadalupe |
| `place_kind` | text | yes | Whether the place exists | codes: [work_place_kind](#codes-work_place_kind) | 100% | not_located |
| `place_role` | text | yes | Whether the scene happens there or is only told | codes: [work_place_role](#codes-work_place_role) | 100% | set_there |
| `place_id` | text |  | The place in our list, only if it is real. For a map of its own | → [`places`](#places).`id` | 45% | L-madrid-madrid |
| `story_time` | text |  | Time inside the story. Never a date of history |  | 1% | día de la Ascensión de 1595 |
| `pages` | text | yes | Where in the edition |  | 100% | parte 2, p. [4] |
| `passage_ids` | JSON text |  | Passages that tell it |  | 98% | ["WP-51234d61d43f", "WP-5cf5f7afa18f"] |

### portrayals

Layer: statements. One thing that a work says about somebody because of the group, or about the group, with the exact words and whoever says them. Rows today: 8,158.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier PO-… |  | 100% | PO-5503d830d7ff |
| `batch` | text | yes | File it came in |  | 100% | literatura-guzman-02 |
| `position` | whole number | yes | Order in the file |  | 100% | 30 |
| `work_id` | text | yes | The work | → [`works`](#works).`id` | 100% | WK-67d42e1f1f26 |
| `passage_id` | text | yes | Where the words stand | → [`passages`](#passages).`id` | 100% | WP-557a4b3be3f1 |
| `words` | text | yes | The exact words |  | 100% | Y yo, que nada tenía, Me decidí por aquel |
| `voice_in_work` | text | yes | Author, narrator or character: three different voices | codes: [voice_in_work](#codes-voice_in_work) | 100% | character |
| `speaker_id` | text |  | The character who speaks | → [`characters`](#characters).`id` | 77% | CH-4e393c4d3dd5 |
| `speaker_es` | text |  | Who speaks, if they have no record |  | 5% | Los turcos de la galeota, según el falso cautivo |
| `about_ids` | JSON text |  | Characters of whom it is said |  | 82% | ["CH-4e2924f5b506", "CH-522d36b2c022"] |
| `groups` | JSON text |  | Groups of whom it is said | codes: [groups](#groups) | 88% | ["LEG.ENSLAVED"] |
| `group_named` | text |  | The name used, as written. Empty if none is there |  | 43% | comadre |
| `race_word` | text |  | The word raza or its forms, as written. Empty if it is not there |  | 2% | raza |
| `name_use` | text | yes | What the speaker does with the name | codes: [name_use](#codes-name_use) | 100% | applied |
| `attributes` | JSON text |  | What is tied to the name: what_es, what_en, words, stance (attribute_stance), of_whom (attribute_of), note_es |  | 64% | — |
| `bases` | JSON text |  | On what basis these words define the group: basis (grounds), words, told (basis_told), use (basis_use), sure, note_es |  | 42% | — |
| `gist_es` | text | yes | One plain sentence, in Spanish. Ours |  | 100% | El viejo pide piedad por su pobreza. |
| `gist_en` | text | yes | The same, in English |  | 100% | He repeats the name back to front to mock him. |
| `sure` | whole number | yes | 1 to 3: how clear it is that the words say this |  | 100% | 3 |
| `found_by` | whole number | yes | How many independent readers found it, 1 or 2 |  | 100% | 1 |
| `note_es` | text |  | Note, in Spanish |  | 36% | Es un favor personal. Nadie dice que la ley la proteja. |

### saying_texts

Layer: statements. A text that a reader has broken down into who says what: one or more passages read together. docs/SAYINGS.md explains these tables. Nothing here is a claim of the database, and no count of claims, people or events may read it: it is another reading of words that are already there. Rows today: 11,205.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier ST-… |  | 100% | ST-546ea955142d |
| `batch` | text | yes | File it came in |  | 100% | dichos-registros-05 |
| `position` | whole number | yes | Order in the file |  | 100% | 18 |
| `source_id` | text | yes | The document, of any kind. For a literary work, the book that carries it | → [`sources`](#sources).`id` | 100% | F-578686abc041 |
| `edition_id` | text |  | The copy of a literary work. Empty for any other document: this, and not source_id, tells them apart | → [`work_editions`](#work_editions).`id` | 26% | WE-461c41574dd7 |
| `passage_ids` | JSON text |  | Passages of the document, in order |  | 74% | ["T-3ae387ebaec2"] |
| `work_passage_ids` | JSON text |  | Passages of the edition, in order |  | 26% | ["WP-533c77326aec"] |
| `readers` | whole number | yes | How many readers broke it down separately before it was agreed |  | 100% | 1 |
| `reader` | text | yes | Who signs the agreed reading |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `note_en` | text |  | What was hard, what is left out, and what was decided by whom |  | 100% | Don Diego explains why he will not marry her. |

### sayings

Layer: statements. Somebody says something to somebody. A new saying begins when the voice, the listener or the force changes. Rows today: 38,565.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SY-… |  | 100% | SY-54f6f9f82268 |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-54d62ab864d4 |
| `position` | whole number | yes | Order in the text |  | 100% | 2 |
| `inside_id` | text |  | The saying that tells this one. Empty only for the outermost voice, and each text has one | → [`sayings`](#sayings).`id` | 71% | SY-51eb57f2695d |
| `words` | text |  | Exact words that open it. Empty if the voice shows only in the heading of the document |  | 83% | dice haver oido al reo ^preso tambien en la misma Carcel^ |
| `force` | text | yes | What the speaker does by saying it | codes: [saying_force](#codes-saying_force) | 100% | requests |
| `obtained` | text |  | How these words were got from the speaker. On the main saying only | codes: [obtained](#codes-obtained) | 15% | examination |
| `grammatical_voice` | text |  | Who says I or we. On the outermost saying only | codes: [grammatical_voice](#codes-grammatical_voice) | 10% | nobody |
| `answers_id` | text |  | The question, or the words, that this saying answers. Empty if it answers nothing, or if what it answers is not in the text | → [`sayings`](#sayings).`id` | 14% | SY-568870a5d93d |

### saying_roles

Layer: statements. Who takes part in a saying, and how. Rows today: 75,105.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `saying_id` 🔑 | text | yes | The saying | → [`sayings`](#sayings).`id` | 100% | SY-54ed7054438b |
| `role` 🔑 | text | yes | What they do in it | codes: [saying_role](#codes-saying_role) | 100% | addressee |
| `position` 🔑 | whole number | yes | Order among those with the same role |  | 100% | 1 |
| `who` | text | yes | As the reader names them, in English, with the names as written |  | 100% | Juan de la Peña y Nisso, commissary |
| `who_id` | text |  | A person, a collective or an event of the database, or a character of a work (CH-…), who is nobody real |  | 65% | P-175c35972cdb |
| `who_group` | text |  | The group, if the words speak of it as a whole | → [`groups`](#groups).`code` | 4% | MOV.VAGRANT |

### statements

Layer: statements. One thing that can be said, apart from who says it and from whether they say yes or no. Two sayings about the same thing meet here. The main denial is never here: it is the stance. A statement is not true because it is in this table. Rows today: 85,805.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SM-…, made from what it says: equal parts give one statement. Each belongs to its document or edition, unless it speaks of somebody identified and says something that can be compared: only those can be shared by several documents |  | 100% | SM-5546b6d0dbe2 |
| `scope` | text |  | The document or edition that it belongs to. Empty if it can be shared |  | 78% | F-71f01fa8f72d |
| `subject` | text |  | Of whom or what, in English. Names, and words that class people, as written |  | 95% | Juan el Renegado |
| `subject_ids` | JSON text |  | Persons, collectives or events of the database, or characters (CH-…) |  | 55% | ["P-1aed8dcf424e"] |
| `subject_group` | text |  | The group that the words name as a whole. It puts nobody in it | → [`groups`](#groups).`code` | 25% | MOV.ITINERANT |
| `subject_statement_id` | text |  | If the subject is another statement | → [`statements`](#statements).`id` | <1% | SM-18580253e79d |
| `relation` | text | yes | The verb or the tie. In a link, a code of statement_link |  | 100% | has to |
| `object` | text |  | What is said, or the other end of the tie |  | 94% | fixed or known home |
| `object_ids` | JSON text |  | As subject_ids |  | 5% | ["P-45b120aa3975"] |
| `object_group` | text |  | As subject_group | → [`groups`](#groups).`code` | 7% | LEG.ENSLAVED |
| `object_statement_id` | text |  | If the object is another statement: she said that… | → [`statements`](#statements).`id` | <1% | SM-751146dfe6d8 |
| `kind` | text | yes | What kind of thing is said. DOES is acts, undergoes or becomes. IS is called, tied or like | codes: [statement_kind](#codes-statement_kind) | 100% | acts |
| `holds` | text |  | How long or how firmly the words say that it holds. Empty in a link | codes: [holds](#codes-holds) | 95% | not_said |
| `norm` | text |  | Only if the text tells of a rule, a permission, a power or a capacity. Empty in a link | codes: [norm](#codes-norm) | 95% | none |
| `amount` | text |  | How many of the subject: a code of statement_amount, or a number. Empty in a link |  | 95% | none |
| `pieces` | JSON text |  | When, where, how, with what, for what, except |  | 2% | {"when": "within 10 days"} |
| `ideas` | JSON text |  | Ideas that it uses, such as thief or poor. The word as written is in idea_words | codes: [idea](#codes-idea) | 17% | ["free"] |
| `from_id` | text |  | A link: its first end. Empty if the text asks for it | → [`statements`](#statements).`id` | 5% | SM-560df857e6de |
| `from_denied` | 0 or 1 |  | A link: 1 if the first end is taken as denied |  | 5% | 0 |
| `to_id` | text |  | A link: its second end. Empty if the text asks for it | → [`statements`](#statements).`id` | 5% | SM-56b1d74b5b9f |
| `to_denied` | 0 or 1 |  | A link: 1 if the second end is taken as denied |  | 5% | 0 |

### stances

Layer: statements. What a saying does with a statement: affirms it, denies it, puts it in an "if", orders it… One statement may have many, from different voices. Different voices that disagree both stay. Rows today: 97,879.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SC-… |  | 100% | SC-5545179c6072 |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-555b6640afdd |
| `position` | whole number | yes | Order in the text |  | 100% | 4 |
| `saying_id` | text | yes | Who says it, and to whom | → [`sayings`](#sayings).`id` | 100% | SY-55a2335e79f1 |
| `statement_id` | text | yes | What is said | → [`statements`](#statements).`id` | 100% | SM-55224b9a1036 |
| `stance` | text | yes | Yes, no, inside an if, asked, left open, or let it be so. calls_for and forbids direct somebody: they are not truth values | codes: [statement_stance](#codes-statement_stance) | 100% | affirms |
| `words` | text | yes | The exact words. They stand letter by letter in one of the passages |  | 100% | era Capellan de la Duquesa |
| `claim_id` | text |  | The claim of the database that rests on the same words and says the same, if somebody has compared them. The two are one thing said once: never add them | → [`claims`](#claims).`id` | 2% | H-58ea28b8ccc6 |

### stance_records

Layer: statements. What another table of the database already keeps of a stance: an argument, a passage of a literary work, or the event that it tells. Nothing is said twice: it is one thing, kept twice. Rows today: 14,297.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `stance_id` 🔑 | text | yes | The stance | → [`stances`](#stances).`id` | 100% | SC-55b4b88c19c4 |
| `record_id` 🔑 | text | yes | Identifier of the other record: AG-… (arguments), PO-… (portrayals) or E-… (events) |  | 100% | PO-21feb0442fdd |
| `how` 🔑 | text | yes | same: the two rest on the same words, so never add them. tells: this voice tells that event, and other voices may tell it otherwise | codes: [stance_record_how](#codes-stance_record_how) | 100% | same |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-53fda575f66d |

### stance_markers

Layer: statements. A word such as "it seems" that weakens or strengthens a stance. Rows today: 1,545.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SK-…: one word that reaches several stances has several rows |  | 100% | SK-5923c1519f42 |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-5c09b6822197 |
| `words` | text | yes | The word, exact |  | 100% | dezian q(ue) |
| `effect` | text | yes | What it does | codes: [marker_effect](#codes-marker_effect) | 100% | hearsay |
| `stance_id` 🔑 | text | yes | The stance that it touches | → [`stances`](#stances).`id` | 100% | SC-52cf2ec89760 |
| `reach` | text | yes | Whether it surely touches it | codes: [marker_reach](#codes-marker_reach) | 100% | stated |

### idea_words

Layer: statements. The word with which a text says an idea, as written. Rows today: 16,919.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `text_id` 🔑 | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-5605761e3653 |
| `statement_id` 🔑 | text | yes | The statement | → [`statements`](#statements).`id` | 100% | SM-57217c4ed00f |
| `idea` 🔑 | text | yes | The idea | codes: [idea](#codes-idea) | 100% | free |
| `word` 🔑 | text | yes | The word, as written |  | 100% | esclauo |
| `against` | 0 or 1 | yes | 1 if whoever denies the statement says the idea by it: «no tuue dineros», which denies that somebody had money, under poor. Usually the statement is the contrary of the idea |  | 100% | 0 |

### trait_ideas

Layer: statements. The idea under which a reader puts a trait that another table keeps (group_attributes, or the attributes of portrayals), so that it can be set beside the words of the texts broken down. The trait stays where it is. Rows today: 4,847.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `record_id` 🔑 | text | yes | The claim, event, argument or portrayal that keeps the trait |  | 100% | PO-52bb967323d2 |
| `words` 🔑 | text |  | The exact words of the trait, as kept there. Together with record_id they say which trait |  | 100% | exhalan mal olor |
| `idea` 🔑 | text | yes | The idea. Ours | codes: [idea](#codes-idea) | 100% | devilish |
| `against` | 0 or 1 | yes | 1 if the trait says the contrary of the idea: "they do not live cleanly", under honest |  | 100% | 0 |
| `reader` | text | yes | Who chose the idea |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | literatura-haz-de-lena-01 |

### question_replies

Layer: statements. How a question was met. One row for each question and each answer to it. A silence has a question and no answer, so it can be found here and nowhere else. A question without a row has not been looked at: it says nothing about the reply. Rows today: 5,176.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SQ-… |  | 100% | SQ-53ec10ac990b |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-536e9ac39947 |
| `position` | whole number | yes | Order in the text |  | 100% | 1 |
| `question_id` | text |  | The question, or the words with which somebody is pressed to speak. Empty if the document tells how a question was met and never writes the question: then asked_en says what was asked | → [`sayings`](#sayings).`id` | 98% | SY-573e4c7cffbc |
| `asked_en` | text |  | What was asked, in English and as far as the words show. Never empty if question_id is |  | 2% | Whether they know Isabel, from what and since when |
| `asker` | text |  | Who asked, if the text says so. Only if question_id is empty: otherwise the roles of the question say it |  | 2% | Ju(an) diaz suelto, lawyer |
| `asked` | text |  | Who was asked. As asker, and never empty if question_id is |  | 2% | Ju(an) bap(tis)ta de Leon, chaplain |
| `asked_who_id` | text |  | The person or collective of the database who was asked, or a character of a work (CH-…). As asker |  | 2% | P-6e8206817962 |
| `answer_id` | text |  | The saying that answers it. Empty if no words of an answer are in the text | → [`sayings`](#sayings).`id` | 95% | SY-53671fb076c4 |
| `met` | text | yes | How it was met, about the main thing asked | codes: [question_met](#codes-question_met) | 100% | answered |
| `told_by` | text | yes | Whether the text says how it was met, or only the reader sees it | codes: [met_told_by](#codes-met_told_by) | 100% | reader |
| `words` | text |  | The exact words that say how it was met. Never empty if told_by is text |  | 14% | Por Privado à latere tuyo |
| `reader` | text | yes | Who judges it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `note_en` | text |  | Any doubt, and what the judge made of the reply |  | 15% | He promises to do it well, and he does it all. |

### voices

Layer: statements. A name in both languages for each voice in the network of words, and where it stands: whether it is one of those whom the document sets apart, somebody who speaks for them, or somebody else. It belongs to one speaker in one document or work. The name as the reader or the document has it stays in its own table. Nothing here puts anybody in a group. Rows today: 8,846.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier VO-… |  | 100% | VO-55f381f12977 |
| `source_id` | text |  | The document. Empty for a literary work | → [`sources`](#sources).`id` | 80% | F-58a862f65294 |
| `work_id` | text |  | The literary work. Empty for a document | → [`works`](#works).`id` | 20% | WK-712e693c87da |
| `speaker` | text | yes | Who speaks, letter by letter as v_words_said has it |  | 100% | King Ferdinand, March 1491 |
| `name_es` | text | yes | The name to show, in Spanish |  | 100% | El músico primero |
| `name_en` | text | yes | The same, in English |  | 100% | Juan Gómez de Rebollar, secretary of the Inquisition |
| `stands` | text | yes | Where the voice stands with respect to those whom the document or the work sets apart | codes: [voice_stands](#codes-voice_stands) | 100% | other |
| `year` | whole number |  | The year of the words, if it is known. Empty for a literary work |  | 77% | 1573 |
| `through_es` | text |  | Whose text carries these words to us, if it is not their own: a royal writ that copies the lawsuit. In Spanish |  | 10% | según Eugenia de la Torre, beata de Los Santos de la Humosa |
| `through_en` | text |  | The same, in English |  | 10% | as told by Juan Mayoral |
| `why_en` | text |  | Why it stands there, if it is not plain |  | <1% | — |
| `reader` | text | yes | Who judges it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | quien-habla-18 |

### voice_sides

Layer: statements. On which side a voice stands for one of the groups that it speaks of, when a reader has judged it for that group. voices.stands is one value for the whole document, and one voice may be an own voice for one group and somebody else for another: Christian captives who speak of Muslims. Without a row, nobody has judged that group apart, and voices.stands is all that there is. It says who speaks and puts nobody in a group. Rows today: 907.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `voice_id` 🔑 | text | yes | The voice | → [`voices`](#voices).`id` | 100% | VO-4ffb2dba8542 |
| `group_code` 🔑 | text | yes | The group of which it speaks | → [`groups`](#groups).`code` | 100% | LEG.FOUNDLING |
| `stands` | text | yes | Where it stands with respect to that group | codes: [voice_stands](#codes-voice_stands) | 100% | other |
| `why_en` | text | yes | Why |  | 100% | He jokes that the judges are not sane |
| `reader` | text | yes | Who judges it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | literatura-la-mestiza-01 |

### voice_people

Layer: statements. Who a voice is, among the persons, the bodies and the characters that have a record. What is true of somebody (sex, living, rank) is kept once, on that record, and all the voices joined to it share it: «Daniel» and «Daniel Morton» are two voices and one character. Without a row, nobody has joined the voice, or it is nobody in particular, such as a narrator. Rows today: 4,754.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `voice_id` 🔑 | text | yes | The voice | → [`voices`](#voices).`id` | 100% | VO-54f0e0970d2d |
| `who_id` 🔑 | text | yes | The person (P-…) or body (C-…), or the character of the same work (CH-…) |  | 100% | P-16ca53966088 |
| `how` | text | yes | Whether it is they who speak, one of several, whoever carries the words, or the one they speak for | codes: [voice_person](#codes-voice_person) | 100% | is |
| `why_en` | text |  | Why we hold them to be the same, if it is not plain |  | <1% | The king, named in the law |
| `reader` | text | yes | Who decides it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | quien-habla-23 |

### profiles

Layer: statements. Sex, rank and living of a character or of a voice, as the text shows them: exactly one value for each, or two if it changes. A literary voice that is a character has none of its own: it shares that of the character. In a document it belongs to the voice in that document, because the same person may be enslaved in one document and free in another. A name never gives a rank or a living. Rows today: 26,853.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier PF-… |  | 100% | PF-557e296824c4 |
| `about_id` | text | yes | The character (CH-…) or the voice (VO-…) |  | 100% | VO-3960e93f6804 |
| `aspect` | text | yes | Which of the three. The sex of a character is in characters | codes: [profile_aspect](#codes-profile_aspect) | 100% | living |
| `phase` | text | yes | Whether the value holds all through, when they first appear, or at the end | codes: [profile_phase](#codes-profile_phase) | 100% | all_through |
| `value` | text | yes | One code of the list of that aspect: profile_sex, profile_rank or profile_living |  | 100% | male |
| `words` | text |  | The exact words that show it. If it is empty and a value is given, it rests on our summary of the work or the document |  | 3% | calderero |
| `why_en` | text |  | Why, if it is not plain |  | 4% | He is one of the band |
| `reader` | text | yes | Who judges it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | quien-habla-18 |

### judgements

Layer: statements. What a reader judges of a phrase (the power of the speaker over those spoken of, and whether the words favour them) or of a character (how the work treats it). It is our judgement and not a fact of the text, so each matter has one value, the readings it comes from, and the reason if they differ. What other characters say of somebody is in the phrases, apart from how the work treats them. Rows today: 45,644.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier JD-… |  | 100% | JD-5628e9afc285 |
| `record_id` | text | yes | The stance (SC-…), portrayal (PO-…), claim, event or argument that keeps the phrase, or the character (CH-…) |  | 100% | PO-cf6cfeb01391 |
| `words` | text |  | The phrase, as v_words_said has it, if the record may keep several. Empty for a stance, a portrayal and a character |  | <1% | fingidamente se hazen vecinos del dicho valle de Somyedo |
| `matter` | text | yes | What is judged | codes: [judgement_matter](#codes-judgement_matter) | 100% | favour |
| `value` | text | yes | One code of the list of that matter: judgement_power, judgement_favour or judgement_treated |  | 100% | beside |
| `reading_1` | text | yes | What the first reader answered |  | 100% | beside |
| `reading_2` | text |  | What the second answered, without seeing the first. Both are automatic readers so far |  | 100% | beside |
| `covers` | text |  | Only for treated: whether the work was read whole | codes: [judgement_covers](#codes-judgement_covers) | 4% | whole |
| `why_en` | text |  | Why it was settled so, if they differ |  | 8% | He says it in a prayer, to ask God to free Bernardino. |
| `reader` | text | yes | Who settles it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | literatura-quijote-primera-01 |

### phrase_groups

Layer: statements. Under which group a phrase of the network of words is shown, and whether it speaks of the group or only of a person. A reader decides it, because many phrases speak of somebody without naming a group. It is for showing and finding: it puts nobody in a group, and what a person is called is in the claims. Rows today: 17,690.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier PG-… |  | 100% | PG-5509eea5e7d5 |
| `record_id` | text | yes | The stance, claim, event, argument or portrayal that keeps the phrase: record_id of v_words_said |  | 100% | SC-42f7fc5d5fe9 |
| `words` | text | yes | The words of the phrase, as v_words_said has them |  | 100% | es christiano bautiçado |
| `group_code` | text | yes | The group under which it is shown. A phrase may be under more than one | → [`groups`](#groups).`code` | 100% | LEG.CAPTIVE |
| `about` | text | yes | Whether it speaks of the group or of a person | codes: [phrase_about](#codes-phrase_about) | 100% | person |
| `why_en` | text |  | Why, if it is not plain |  | <1% | The letter calls Joan Lombart «negre». |
| `reader` | text | yes | Who decides it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | frases-colocadas-02 |

### entities

Layer: analysis. Every person, event and collective in one list, so that any claim can point to any of them. Rows today: 46,269.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier: P- person, E- event, C- collective. If two are joined, the one that was public first stays, and records or versions says where the other went |  | 100% | P-10c5382ad381 |
| `kind` | text | yes | person, event or collective |  | 100% | person |
| `label` | text | yes | Name, title or description to show |  | 100% | María Miró |

### actors

Layer: analysis. Everybody and every body that a claim can speak of, in one list: people, and collectives of every kind, from the women of a street to a royal council. An actor is whoever can do something, suffer something, own something or be spoken of. The word is that of the study of networks, and not the trade of the stage. A summary worked out from the claims. kind and form say what each one is. Some fields are only for people, or only for collectives: there, empty means that it does not apply, and never that it is unknown. Never add the two kinds: a parish is not one more human being. Rows today: 35,818.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier: P-… for a person, C-… for a collective | → [`entities`](#entities).`id` | 100% | P-464f605044fb |
| `kind` | text | yes | person or collective | codes: [actor_kind](#codes-actor_kind) | 100% | person |
| `form` | text | yes | What sort of actor it is. A program works it out from kind, from type and from whether the body is described as an institution | codes: [actor_form](#codes-actor_form) | 100% | person |
| `label` | text | yes | What to show. Of a person, the name, or a description in square brackets for people without a name. Of a collective, its description in Spanish, ours |  | 100% | María Miró |
| `label_en` | text |  | The same in English, if it is not only a name. Empty = show label |  | 19% | Hospital of San Juan de Dios of Madrid |
| `label_status` | text |  | How the English label was made: machine or reviewed. Empty = there is none, or we do not know who wrote it |  | 19% | machine |
| `name` | text |  | Name as best known; empty if the source gives none. Only for people: empty for a collective, because it does not apply |  | 86% | María Miró |
| `sex` | text |  | Of a person, the working index of sex, taken from how sources class them; "disputed" when claims with predicate sex disagree or say that it changed. Of a collective, male, female or mixed. Empty = not recorded | codes: [sex](#codes-sex) | 94% | male |
| `level` | text |  | Why we follow it: as a main subject, as somebody connected, or as background. It says nothing about being marginalised | codes: [level](#codes-level) | 96% | connected |
| `study` | JSON text |  | Reading campaigns through which it came in. It says what we were reading, never what the person or the group was. Empty for background | codes: [study](#codes-study) | 73% | ["indies"] |
| `groups` | JSON text | yes | Names of groups applied to it and how: affirmed_by_self, self_under_coercion (only under duress), attributed, reported_only, compared (only likened to them), disputed, overruled, denied, doubted, analytical (only we or modern scholars say it) |  | 45% | {"ORI.NEGRO": "attributed"} |
| `active_from` | date |  | First date at which a source places it in life, or shows the collective acting |  | 79% | 1580-01-01 |
| `active_to` | date |  | Last date at which a source does so. Never after death_to |  | 83% | 1579-08-31 |
| `mentioned_until` | date |  | Last date in any document about it, also after a death |  | 89% | 1578-07-31 |
| `verification` | text | yes | Best reading behind it: reread (a comparison is recorded), image, htr_ocr or indirect |  | 100% | image |
| `n_sources` | whole number | yes | Different sources behind the claims about it |  | 100% | 1 |
| `disputed` | 0 or 1 | yes | 1 if some claim about it is disputed |  | 100% | 0 |
| `summary_es` | text |  | Short summary in Spanish (the original). Written by us |  | 87% | Gabriela Jiménez. Pareja documentada en 1897/306. |
| `summary_en` | text |  | Its English translation |  | 87% | He sold the slave as attorney of Miquel Díez de Armendáriz. |
| `life_story_es` | text |  | Life story in Spanish (the original). Written by us from the claims |  | 3% | — |
| `life_story_en` | text |  | Its English translation |  | 3% | — |
| `translation_status` | text |  | Of the summary and the story: machine or reviewed; empty if there is no translation |  | 87% | machine |
| `not_to_confuse_with` | text |  | Similar people or bodies that are another |  | 7% | cantero de Ronda, 1565 |
| `note` | text |  | Free note, ours |  | 11% | El papel no dice si era esclava. Dice que sirve en la casa. |
| `birth_from` | date |  | Earliest possible birth date. Only for people: empty for a collective, because it does not apply |  | 11% | 1702-01-01 |
| `birth_to` | date |  | Latest possible birth date. Only for people: empty for a collective, because it does not apply |  | 12% | 1693-12-31 |
| `birth_basis` | text |  | documented, baptism, computed (from stated ages), computed_ages_disagree, before_baptism. Only for people: empty for a collective, because it does not apply |  | 12% | computed |
| `death_from` | date |  | Earliest possible date of death. Only for people: empty for a collective, because it does not apply |  | 2% | 1652-01-01 |
| `death_to` | date |  | Latest possible date of death. Only for people: empty for a collective, because it does not apply |  | 4% | 1570-11-10 |
| `death_basis` | text |  | Force of the claim that gives the death: recorded, alleged…. Only for people: empty for a collective, because it does not apply | codes: [modality](#codes-modality) | 4% | alleged |
| `story_to_check` | 0 or 1 | yes | 1 if something said about the person was refuted, or lost its support, after the texts were written. Only for people: empty for a collective, because it does not apply |  | 92% | 0 |
| `life_id` | text |  | The joined life this record belongs to, if any. To count human beings, count COALESCE(life_id, id) where kind is person: the records of one life are then one. Only for people: empty for a collective, because it does not apply | → [`lives`](#lives).`id` | <1% | V-911d131bd402 |
| `type` | text |  | Kind of collective, as our records class it. Only for collectives: empty for a person, because it does not apply | codes: [collective_type](#codes-collective_type) | 8% | office |
| `type_disputed` | 0 or 1 | yes | 1 if sources disagree about the kind. Only for collectives: empty for a person, because it does not apply |  | 8% | 0 |
| `place` | text |  | Where the collective is or was, by its name today. The places of a person are in stops. Only for collectives: empty for a person, because it does not apply |  | 7% | Guadalajara |
| `place_id` | text |  | Place located. Only for collectives: empty for a person, because it does not apply | → [`places`](#places).`id` | 6% | L-granada-granada |
| `date_text` | text |  | When the collective is described, as entered. When it is seen acting is in active_from and active_to. Only for collectives: empty for a person, because it does not apply |  | 5% | 1546-08-14 |
| `date_from` | date |  | Earliest date of the description. Only for collectives: empty for a person, because it does not apply |  | 5% | 1559-01-01 |
| `date_to` | date |  | Latest date of the description. Only for collectives: empty for a person, because it does not apply |  | 5% | 1555-12-31 |
| `source_id` | text |  | Source of the description. Only for collectives: empty for a person, because it does not apply | → [`sources`](#sources).`id` | 7% | F-56a18cd8f003 |
| `standing` | 0 or 1 | yes | 1 if it can be counted. Only for collectives: empty for a person, because it does not apply |  | 8% | 1 |
| `batch` | text | yes | Batch of the description. Only for collectives: empty for a person, because it does not apply | → [`batches`](#batches).`batch` | 8% | gitanos-navarra-1549-1802-01 |
| `institution_kind` | text |  | What kind of institution. Empty = nobody has described it as one. Only for collectives: empty for a person, because it does not apply | codes: [institution_kind](#codes-institution_kind) | 1% | town_council |
| `institution_unit` | text | yes | One body, or a whole that we cannot tell apart. Only for institutions: empty for the rest, because it does not apply | codes: [institution_unit](#codes-institution_unit) | 1% | one_body |
| `institution_note_es` | text |  | Note about the institution, in Spanish. Only for institutions: empty for the rest, because it does not apply |  | <1% | — |
| `institution_note_en` | text |  | Its English translation. Only for institutions: empty for the rest, because it does not apply |  | — | — |
| `institution_batch` | text | yes | Batch that describes it as an institution. Only for institutions: empty for the rest, because it does not apply | → [`batches`](#batches).`batch` | 1% | instituciones-01 |

### lives

Layer: analysis. A joined life: two or more persons that are probably one human being, below the 95 that merges records. The persons stay apart, each with its identifier, sources and words, and undoing the life changes nothing else. Rows today: 13.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier V-… |  | 100% | V-8865f9be2064 |
| `main_person_id` | text | yes | The person whose name and summary stand for the life | → [`actors`](#actors).`id` | 100% | P-51856120b140 |
| `name` | text | yes | Name to show |  | 100% | Jacobo |
| `probability` | number | yes | From 80 to 100: the chance that ALL its persons are one, and not only each pair |  | 100% | 85.0 |
| `reason` | text | yes | Why, in Spanish. There is always something beyond the name and the title |  | 100% | — |
| `n_persons` | whole number | yes | How many persons it joins |  | 100% | 2 |
| `decided_on` | text | yes | Date of the decision |  | 100% | 2026-12-25 |
| `author` | text | yes | Who decided |  | 100% | claude-opus-5-6, anomalies of 6.0.49 |

### life_persons

Layer: analysis. Which persons a joined life holds. Rows today: 39.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `life_id` 🔑 | text | yes | The life | → [`lives`](#lives).`id` | 100% | V-911d131bd402 |
| `person_id` 🔑 | text | yes | The person. In one life at most | → [`actors`](#actors).`id` | 100% | P-33d24c68787d |
| `position` | whole number | yes | Order in time, by the first date of each |  | 100% | 2 |
| `is_main` | 0 or 1 | yes | 1 for the person whose name stands for the life |  | 100% | 0 |
| `probability` | number | yes | The chance that this person is the main person of the life. 100 for the main one |  | 100% | 90.0 |
| `linked_to` | text |  | The person of the same life with whom the link is argued. Empty for the main one | → [`actors`](#actors).`id` | 67% | P-43c4be265b51 |
| `link_probability` | number |  | The chance that these two alone are one person |  | 67% | 88.0 |
| `arguments` | JSON text |  | For (+) and against (-), in Spanish |  | 67% | — |

### life_clashes

Layer: analysis. What does not fit between the persons of one joined life. Both statements stay in claims: neither is corrected. Rows today: 1.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `life_id` | text | yes | The life | → [`lives`](#lives).`id` | 100% | V-d4926fc4776a |
| `kind` | text | yes | What clashes | codes: [life_clash](#codes-life_clash) | 100% | date |
| `person_id` | text |  | One of the persons | → [`actors`](#actors).`id` | — | — |
| `other_person_id` | text |  | The other | → [`actors`](#actors).`id` | — | — |
| `claim_id` | text |  | One statement | → [`claims`](#claims).`id` | — | — |
| `other_claim_id` | text |  | The other | → [`claims`](#claims).`id` | — | — |
| `note` | text |  | In words, in Spanish |  | 100% | — |
| `found_by` | text | yes | reader, or builder when the program found it by itself |  | 100% | reader |

### events

Layer: analysis. One event, after joining versions judged to be the same event. A SUMMARY: date, place, reality and size are claims, each with its source (occurred_on, occurred_at, reality_is, size). Rows today: 10,451.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier E-… | → [`entities`](#entities).`id` | 100% | E-55042fa4d8c3 |
| `title_es` | text | yes | Title in Spanish. Ours |  | 100% | La Inquisición de Toledo prende a Flora y registra su casa |
| `title_en` | text |  | Title in English |  | 100% | Licence to Juan de León to continue in Granada |
| `type` | text | yes | Kind of event | codes: [event_type](#codes-event_type) | 100% | MEASURE |
| `subtype` | text |  | Free detail of the kind; "requisitoria" marks a wanted notice in a gazette |  | 33% | orden de prisión |
| `freedom` | text |  | In what way somebody gets out of slavery or captivity here, or is refused it. Also on a lawsuit, a rule or a sale, whose type stays. Empty if the event decides nothing about that. Being let out of prison or the galleys is not entered here. Since release 6.0.100 | codes: [freedom](#codes-freedom) | 2% | paid_for |
| `date_text` | text | yes | Date as entered. If versions disagree, all of them, separated by / |  | 100% | 1567-09-15..1569-04-20 |
| `date_from` | date |  | Earliest date in any standing version |  | 92% | 1577-09-16 |
| `date_to` | date |  | Latest date in any standing version |  | 100% | 1572-12-31 |
| `date_end_to` | date |  | Latest end |  | 2% | 1597-12-31 |
| `date_kind` | text |  | What a range of dates means; empty if the date is not a range | codes: [date_kind](#codes-date_kind) | 25% | unknown |
| `date_disputed` | 0 or 1 | yes | 1 if versions give dates that cannot both be true |  | 100% | 0 |
| `sort_date` | date |  | Middle of the range, moved where needed so that an event never comes before what it follows or answers. Only for putting things in order |  | 100% | 1572-03-22 |
| `place` | text |  | Place, by its name today |  | 98% | Madrid |
| `place_id` | text |  | Place located | → [`places`](#places).`id` | 95% | L-lugo-lugo |
| `place_role` | text |  | What that place is: where it happened, where it was decided… | codes: [place_role](#codes-place_role) | 98% | decided |
| `place_affected` | text |  | Place where it took effect, if another. If there are several, all of them, and each has its own row in v_event_places |  | 26% | Dolores (Alicante) |
| `place_affected_id` | text |  | That place, located. Empty if there are several | → [`places`](#places).`id` | 21% | L-esparreguera-barcelona |
| `place_disputed` | 0 or 1 | yes | 1 if versions give different places for the same role. See v_event_places |  | 100% | 0 |
| `reality` | text | yes | Whether it happened, was only ordered, alleged… | codes: [reality](#codes-reality) | 100% | established |
| `concerns` | text | yes | marginalisation = a group name, a measure against a group, or one of the 17 charges for what people believed, were or how they lived (vagrancy, sodomy, bigamy, concubinage, adultery, procuring, prostitution, cross-dressing, sorcery, witchcraft, false sanctity, judaizing, secret Islam, Protestantism, propositions, blasphemy, other heresy) stands behind the event; life = none of those is recorded, though there may be another charge, such as theft or killing. Worked out by the program from what is entered, the same way for everybody. A group name counts wherever it comes from: a reader put it on the event, a measure names it, or the documents of the event use it (event_groups.basis = named_in_its_papers). So a wanted notice for a theft counts when it calls the person itinerant, and not when it only gives a trade. Until release 6.0.35 names found only in the documents did not count. Harm done to somebody is not marginalisation by itself. To find every event with a charge use offences, not this column | codes: [concerns](#codes-concerns) | 100% | marginalisation |
| `concerns_because` | JSON text |  | Which reasons put the event under marginalisation, worked out by the program and never entered. A list; no value when concerns = life. A group at which a measure is aimed counts as measure and not again as a name. An event with only a name is not thereby ordinary: in a lawsuit for freedom the name is the whole matter. Since release 6.0.45 | codes: [concerns_because](#codes-concerns_because) | 78% | ["measure"] |
| `offences` | JSON text |  | What a case, rule or measure is about, in our coding. It names nobody: who was charged is in the claims | codes: [offence](#codes-offence) | 15% | ["homicide"] |
| `speaker` | text |  | Who tells it | codes: [speaker](#codes-speaker) | 26% | inquisition |
| `speaker_name` | text |  | Name or description of the speaker |  | 16% | Fernando Ximénez |
| `level` | text | yes | Why we follow it | codes: [level](#codes-level) | 100% | main |
| `description_es` | text | yes | What happened, in Spanish. Ours |  | 100% | Gaceta de Madrid, 1882/025. Asuntos recogidos: robo |
| `description_en` | text |  | The same in English |  | 100% | Gaceta de Madrid, 1903/124. Matters recorded: homicide |
| `translation_status` | text |  | machine or reviewed; empty if there is no translation |  | 100% | machine |
| `source_id` | text | yes | Source of the main version | → [`sources`](#sources).`id` | 100% | F-60fb36209d1c |
| `page` | text |  | Page, folio or image |  | 91% | img 165, f. 160r |
| `method` | text |  | How the source was read | codes: [method](#codes-method) | 100% | image |
| `status` | text | yes | Whether it stands | codes: [status](#codes-status) | 100% | current |
| `undermined` | text |  | Why its support has fallen, if it has | codes: [undermined](#codes-undermined) | — | — |
| `standing` | 0 or 1 | yes | 1 if it can be counted. 0 if it was our error, was superseded, or lost its support |  | 100% | 1 |
| `n_versions` | whole number | yes | Versions joined |  | 100% | 1 |
| `response` | text |  | Answer to a petition, if known | codes: [response](#codes-response) | 10% | granted |
| `note` | text |  | Free note, ours |  | 15% | Fiabilidad: el informe leyó solo parte del estudio [PARTE]. |
| `batch` | text | yes | Batch of the main version | → [`batches`](#batches).`batch` | 100% | gaceta-1880 |

### event_groups

Layer: analysis. Index of the groups that an event touches, for finding events. It is not a statement by a source: for who applied a name to whom, use v_group_claims. Rows today: 19,662.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `event_id` 🔑 | text | yes | Event | → [`events`](#events).`id` | 100% | E-53cff3144c03 |
| `group_code` 🔑 | text | yes | Group | → [`groups`](#groups).`code` | 100% | LEG.GALLEY_CONVICT |
| `basis` | text | yes | participant (somebody who takes part carries the name), impact (the event is aimed at the group), absence (the source says they were NOT there), our_reading, or named_in_its_papers (nobody put the group on the event: the program took it from a document of this event that gives the name to somebody it is about; never from a surname, from a scholar, from us, from a name denied or doubted, nor from what another document calls them) |  | 100% | named_in_its_papers |
| `named_by` | text | yes | Whose word the name is, at best, for this event: period, period_as_reported, modern, ours, not_recorded, in_the_passage (a passage copied from the document of this event has the word, but nobody has noted who says it nor of whom) or only_in_another_paper (the period does call one of them so, but not in the documents of this event: it may be years later). ours = nobody recorded in this event says it and no copied passage has the word: the code is our reading. Show it beside every count of events by group |  | 100% | period |

### source_read_in

Layer: analysis. The study, edition or other work through which we know a document that we have not read ourselves. source_id is the document, and read_in_source_id is the work that we opened. A document may have several. Without a row, nobody has said it, or we read the document. Rows today: 0.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `source_id` 🔑 | text | yes | The document | → [`sources`](#sources).`id` | — | — |
| `read_in_source_id` 🔑 | text | yes | The study or other work in which we read of it | → [`sources`](#sources).`id` | — | — |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | — | — |

### source_remarks

Layer: analysis. What somebody, or we, say about a document: that it is forged, misdated, a copy of another; notes from reading it. Rows today: 3,000.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `source_id` | text | yes | Document | → [`sources`](#sources).`id` | 100% | F-58c342c0ff88 |
| `kind` | text | yes | What is said of it | codes: [remark](#codes-remark) | 100% | note |
| `value` | text |  | Detail |  | 100% | La fecha de la primera junta no cuadra |
| `other_source_id` | text |  | The document it is a copy of | → [`sources`](#sources).`id` | <1% | F-50a9bce87867 |
| `words` | text |  | Words of whoever says it |  | 22% | a 12 de feb(rer)o de 1704 |
| `speaker` | text |  | Who says it. Empty = a note of ours | codes: [speaker](#codes-speaker) | <1% | researcher |
| `reason` | text |  | Reasons |  | 22% | Es la última de la causa por su fecha. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | esclavizados-tierra-de-barros-madres-1558-1750-01 |

### primary_sources

Layer: analysis. The document behind what we read, when we read a study, a web page or a catalogue entry that cites it: which document it is, and who says so. With a claim or an event, it backs that one; with neither, everything that rests on the source. It is a reference, not a reading: nobody of ours has seen that document unless primary_source_id has claims read in its image. Rows today: 1,040.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` | text |  | The claim it backs | → [`claims`](#claims).`id` | 1% | H-78e9e52ac53f |
| `event_id` | text |  | The event it backs | → [`events`](#events).`id` | 24% | E-607f36474243 |
| `source_id` | text | yes | What we read, which cites the document | → [`sources`](#sources).`id` | 100% | F-46d90164b879 |
| `primary_source_id` | text |  | The document, if it is one of our sources | → [`sources`](#sources).`id` | 1% | F-466aa6925503 |
| `reference` | text |  | The document as it is cited: archive, shelfmark, folio. Empty if primary_source_id says it all |  | 99% | ARM, P-2172, testamento de Tarongí Tarongí, Catalina (1782) |
| `page` | text |  | Where in the document |  | 17% | img 74 |
| `url` | text |  | Its address, if it has one that opens the document or its record |  | <1% | — |
| `stated_by` | text | yes | Who gives the reference: scholar, cataloguer, press, or researcher when it is us who found it | codes: [speaker](#codes-speaker) | 100% | scholar |
| `note` | text |  | How far it was checked, or what is missing in the reference |  | 62% | No hemos visto el libro |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | esclavizados-tierra-de-barros-madres-1558-1750-01 |

### passage_checks

Layer: analysis. Each time a passage was read again AND the two readings were compared. Rows are only added. Rows today: 24.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `passage_id` | text | yes | First reading | → [`passages`](#passages).`id` | 100% | T-6a215b7ca080 |
| `second_passage_id` | text |  | Second reading, if it differs | → [`passages`](#passages).`id` | 100% | T-4a8a07cba771 |
| `blind` | 0 or 1 |  | 1 if the second reader did not see the first reading |  | 100% | 0 |
| `result` | text | yes | Outcome | codes: [check_result](#codes-check_result) | 100% | agrees |
| `differing_words` | text |  | Where the readings differ, and how |  | 38% | «de mano [?], a los pechos» / «de un ano, a los pechos» |
| `preferred_passage_id` | text |  | Reading preferred after comparing | → [`passages`](#passages).`id` | 21% | T-329115fe4024 |
| `reason` | text |  | Why |  | 100% | La misma frase. |
| `reader` | text | yes | Kind of reader | codes: [reader](#codes-reader) | 100% | ai_model |
| `checked_on` | text |  | Date |  | 100% | 2026-12-25 |

### passage_links

Layer: analysis. Which passage each statement rests on. The link is our judgement; the passage is not. Rows today: 264,232.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `passage_id` | text | yes | Passage | → [`passages`](#passages).`id` | 100% | T-53d52d7fe277 |
| `claim_id` | text |  | Claim that rests on it | → [`claims`](#claims).`id` | 98% | H-55b87be3736f |
| `event_id` | text |  | Event that rests on it, if it is not a claim | → [`events`](#events).`id` | 2% | E-532183552cf1 |
| `impact` | 0 or 1 | yes | 1 if it supports an impact of the event |  | 100% | 0 |
| `relation` | text | yes | Supports or contradicts | codes: [relation](#codes-relation) | 100% | supports |
| `words` | text |  | The part of the passage that matters here |  | 46% | ad regnum de fez ducti |
| `words_en` | text |  | English translation of that part, ours |  | — | — |
| `page` | text |  | Page as cited with the claim |  | 45% | img 27 |
| `names_person` | text |  | Whether those words name the person the claim is about: in_words, in_passage (they do not, but the rest of the passage does) or not_named (the name stands elsewhere in the document, or only in our report). Worked out by a program from the names we know, so an odd spelling can pass for not_named. Empty if the claim is not about a person. It is no judgement on the claim | codes: [names_person](#codes-names_person) | 83% | in_words |
| `decided_by` | text | yes | rule: a program matched the quotation of the claim; reader: somebody made the link | codes: [decided_how](#codes-decided_how) | 100% | reader |
| `reason` | text |  | Why, if a reader made it |  | 54% | The paper gives the trade. |

### support_gaps

Layer: analysis. Why a statement has no words that support it, for those that somebody sorted when the search for pages stopped (28 December 2026). A claim without a row here is not thereby supported: look for a passage_links row with relation supports. Rows today: 9,842.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` 🔑 | text | yes | Claim, always one that stands | → [`claims`](#claims).`id` | 100% | H-527e62de85a0 |
| `code` | text | yes | Why. When a passage that supports the claim is linked, its row leaves, except page_says_otherwise, which only a reader closes. own_deduction is given only where evidence is inferred | codes: [support_gap](#codes-support_gap) | 100% | own_deduction |
| `decided_by` | text | yes | reader: the reason was read line by line; rule: a program sorted it from the reports, checked only on samples, so some rows can be under the wrong code | codes: [decided_how](#codes-decided_how) | 100% | rule |
| `report` | text |  | Folder in contributions/ whose report.md tells more, where there is one |  | 41% | gaceta-menores-1724-1874-palabras-01 |

### withdrawn

Layer: analysis. Everything taken out, with the reason. The identifiers stay here for ever, so that nothing disappears in silence. Rows today: 818.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier of what was withdrawn: H-, P-, E-, C-, F- or T-, or the two letters of a reading (SC-, PG-, VO- and the like) |  | 100% | T-337236893cc9 |
| `kind` | text | yes | claim, person, event, collective, source, passage, or reading (a row that says how a text or a work was read, such as the group under which a phrase was put) |  | 100% | passage |
| `code` | text |  | Kind of reason, for passages | codes: [withdrawal](#codes-withdrawal) | 82% | not_in_quotation_marks |
| `reason` | text | yes | Why |  | 100% | It holds a percentage of ours between brackets |
| `text` | text |  | The words, for passages |  | 82% | de oficio quinquillero ambulante y tratante en caballerías |
| `by_decision` | text |  | Decision that withdrew it |  | 18% | quijote-don-fernando-una-voz |
| `withdrawn_on` | text |  | Date |  | 100% | 2026-12-24 |

### claim_trades

Layer: analysis. Trades that can be counted. The wording of the source stays in claims.value; this is our sorting of it, and one wording can give several. A trade with no row here is one that no rule knows: it is not "no trade". Rows today: 13,392.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `claim_id` 🔑 | text | yes | Claim of predicate occupation | → [`claims`](#claims).`id` | 100% | H-563377cea9d8 |
| `code` 🔑 | text | yes | Kind of trade, ours | codes: [trade](#codes-trade) | 100% | inquisition_office |
| `basis` | text | yes | Who sorted it | codes: [trade_basis](#codes-trade_basis) | 100% | rule |

### institution_mentions

Layer: analysis. Where our records already named an institution in words or by its identifier: the speaker of a claim, who decided, who caused an effect. The program writes it, by comparing those words with institution_names, letter by letter without accents. Rows today: 7,391.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `institution_id` 🔑 | text | yes | The institution | → [`actors`](#actors).`id` | 100% | C-4aff01bc30ba |
| `field` 🔑 | text | yes | In which field | codes: [mention_field](#codes-mention_field) | 100% | speaker |
| `record_id` 🔑 | text | yes | The claim, or the effect (event_impacts) |  | 100% | H-5d3ff49595c5 |
| `words` | text |  | The words that named it. Empty if it was the identifier |  | 48% | Inquisición de Mallorca |

### page_numbers

Layer: analysis. What each page number counts: the page printed on the paper, the order of the page inside the file, an image, a leaf. The program works it out for every page of every document that any table names, and joins it by source_id and page. It changes no page and nobody enters it. Rows today: 21,578.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `source_id` 🔑 | text | yes | The document | → [`sources`](#sources).`id` | 100% | F-60470f3e2d8d |
| `page` 🔑 | text | yes | The page, as it is written in the other tables |  | 100% | img 20 |
| `counts` | text | yes | What the number counts | codes: [page_counts](#codes-page_counts) | 100% | image |
| `how` | text |  | How we know. Empty if we do not | codes: [page_how](#codes-page_how) | 80% | words |
| `printed` | whole number |  | The number printed on the paper, if it is known. The first one if the page names several |  | 9% | 224 |
| `in_file` | whole number |  | The order of that page inside the file, counting from 1, to open it there: the link of the document, and #page= with this number |  | 9% | 1 |

### corrections

Layer: analysis. Errors found and corrected, with their cause. Rows today: 10,335.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `about` | text | yes | What it corrects: a person, event, collective, source (F-) or claim (H-) |  | 100% | H-1093567cbf02 |
| `what` | text |  | What was wrong |  | 100% | name |
| `before` | text |  | Before |  | 61% | Documento real sobre los tejeros de Cazalla |
| `after` | text |  | After |  | 100% | Pamplona |
| `cause` | text | yes | Cause | codes: [correction_cause](#codes-correction_cause) | 100% | omitted_context |
| `reason` | text |  | Reason |  | 100% | What the event tells shows them there |
| `file` | text |  | File corrected |  | 4% | esclavitud-africanos/rgs.md |
| `corrected_on` | text |  | Date |  | 32% | 2026-12-24 |
| `batch` | text |  | Batch |  | 100% | correcciones-enlaces-12 |

### novelty

Layer: analysis. How new a finding seems, and how far we searched. Rows today: 1,078.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `about` | text | yes | Person, event or collective | → [`entities`](#entities).`id` | 100% | E-6ea30217188c |
| `probability` | number |  | 0 to 100 that nobody has published it |  | 99% | 32.0 |
| `scope` | text |  | What is new |  | 99% | caso |
| `note` | text |  | Note |  | 96% | Las partidas; pendiente de López Torrijos |
| `published_in` | text |  | Where it was already published |  | 36% | Fay (1910), pp. 258-259 y 670 |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | conversos-castilla-02 |

### discarded

Layer: analysis. Findings considered and dropped. Rows today: 386.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `what` | text | yes | What |  | 100% | Hermanos Pedro de San Blas y Andrés de San Alejo |
| `reason` | text |  | Why |  | 100% | cifra o dato de estudio sin relato; otra área |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | conversos-castilla-03 |

### searches

Layer: analysis. Searches made, also those that found nothing, and how much was read. Without them a blank area looks like an absence, and a wave of reading looks like a wave of persecution. Rows today: 65.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier |  | 100% | quincalleros-gaceta-muestra-2026 |
| `question` | text | yes | What was sought |  | 100% | Jerga o acento atribuidos a los quinquilleros |
| `where_searched` | text |  | Where |  | 100% | Esta base de datos: personas |
| `series` | text |  | The series read, if it was one: Gaceta de Madrid |  | 3% | Gaceta de Madrid |
| `territory` | JSON text |  | Places it covers, by name; empty = not recorded |  | — | — |
| `date_from` | date |  | First date covered |  | 100% | 1530-01-01 |
| `date_to` | date |  | Last date covered |  | 100% | 1616-12-31 |
| `route` | text |  | How |  | 34% | htr |
| `terms` | JSON text |  | Words searched |  | 85% | ["Portilla", "gitano", "Hermandad"] |
| `units_total` | whole number |  | Units in that series and period (issues, files, folios); empty = unknown |  | 6% | 80 |
| `units_read` | whole number |  | Units read; empty = unknown |  | 63% | 0 |
| `units_with_findings` | whole number |  | Units in which something was found; empty = unknown |  | 63% | 0 |
| `chosen_by` | text |  | How what was looked at was chosen: by a word, in order, at random, because something pointed there. Empty = nobody has said yet; not_known = asked, and nobody noted it | codes: [chosen_by](#codes-chosen_by) | 98% | word |
| `unit` | text |  | What one unit is in the three counts: an issue, an image, a file |  | 63% | expediente |
| `count_note` | text |  | What is not known of the counts, and why |  | 97% | No se anotó cuántas unidades había ni cuántas se leyeron |
| `status` | text |  | How it ended | codes: [search_status](#codes-search_status) | 100% | searched_found |
| `limits` | text |  | Limits of the search |  | 38% | Es silencio del catálogo, no de los papeles |
| `groups` | JSON text |  | Group codes |  | 97% | ["DIS.SORCERY"] |
| `report` | text |  | Report |  | 100% | quincalleros-gitanos/informe-sello-aragon.md |

### leads

Layer: analysis. Seen only in a search engine's results or named without a source. Not data: something to open and check. Rows today: 1,061.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `what` | text | yes | What is said |  | 100% | Diario de Jovellanos, otras entradas sobre vaqueiros |
| `groups` | JSON text |  | Group codes it may concern |  | 84% | ["DIS.SORCERY"] |
| `date_text` | text |  | Date, as entered |  | 63% | 1560..1564 |
| `place` | text |  | Place |  | 83% | Madrid |
| `seen_in` | text | yes | Where it was seen |  | 100% | AHN, Inquisición, 27, Exp.3, img 30 a 34 |
| `cited_work` | text |  | Work or shelfmark it points to |  | 4% | Beldad Corral |
| `note` | text |  | Note |  | 60% | No se ha buscado. |
| `batch` | text | yes | Batch | → [`batches`](#batches).`batch` | 100% | presas-valladolid-25 |

### argument_readings

Layer: analysis. What an argument does, and not only what it says. A proposal of a reader, with what speaks against it. Only a person can accept it. Rows today: 18.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier AR-… |  | 100% | AR-2b7330f04b40 |
| `batch` | text | yes | File it came in |  | 100% | argumentos-ocho-documentos-01 |
| `argument_ids` | JSON text | yes | The arguments that it rests on |  | 100% | ["AG-a96ec8e19cb3", "AG-6d3631452d18"] |
| `level` | text | yes | What the reading can lean on | codes: [reading_level](#codes-reading_level) | 100% | words_show |
| `does_es` | text | yes | What it does, in Spanish |  | 100% | — |
| `does_en` | text |  | The same, in English |  | 100% | — |
| `against_es` | text | yes | What speaks against the reading |  | 100% | — |
| `against_en` | text |  | The same, in English |  | — | — |
| `would_disprove_es` | text | yes | What would show that it is wrong |  | 100% | Nada en este documento puede decidirlo. |
| `would_disprove_en` | text |  | The same, in English |  | — | — |
| `reader` | text | yes | Who proposes it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-25 |
| `state` | text | yes | Whether a person has accepted it | codes: [reading_state](#codes-reading_state) | 100% | accepted |
| `checked_by` | text |  | The person who accepted or rejected it |  | 83% | ogarcia-M998 |
| `checked_on` | date |  | When |  | 83% | 2026-12-25 |

### interpretations

Layer: analysis. What a reader infers and the words do not say: irony, what is hinted at, how somebody answers a rule. It is signed, it is never a stance, and another reader may say the opposite in another row. Rows today: 5,971.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SI-… |  | 100% | SI-54bde0ea3838 |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-52399e045391 |
| `position` | whole number | yes | Order in the text |  | 100% | 1 |
| `about_id` | text | yes | The saying, statement or stance that it speaks of |  | 100% | SC-9c6ddf8d1403 |
| `says_en` | text | yes | What the reader thinks |  | 100% | He thinks that so far she has not been good |
| `why_en` | text | yes | What in the words leads to it |  | 100% | He goes back to it after saying that a free man would do |
| `sure` | whole number | yes | 1 a guess, 2 likely, 3 almost sure |  | 100% | 2 |
| `rule_en` | text |  | If it says how somebody answers a rule: which rule |  | <1% | The royal commission against gitanos |
| `response` | text |  | How they answer it. It belongs to these words and never to the person | codes: [rule_response](#codes-rule_response) | <1% | accepts |
| `accepts_how` | JSON text |  | Only if response is accepts: in what way they leave the rule standing. One answer can do two of them. Empty if nobody has looked | codes: [rule_accepts](#codes-rule_accepts) | <1% | ["carries_out"] |
| `words` | text |  | The exact words that show the answer |  | <1% | en su Cumpli/mi.to D.n Domingo de Yun Alde. |
| `reader` | text | yes | Who infers it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-28 |
| `state` | text | yes | Whether a person has accepted it | codes: [reading_state](#codes-reading_state) | 100% | proposal |
| `checked_by` | text |  | The person who accepted or rejected it |  | — | — |
| `checked_on` | date |  | When |  | — | — |

### unknowns

Layer: analysis. What the text leaves unanswered, and why. An empty field says nothing: this table says that somebody looked. Rows today: 1,824.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier SU-… |  | 100% | SU-56372c675b73 |
| `text_id` | text | yes | The text | → [`saying_texts`](#saying_texts).`id` | 100% | ST-54d62ab864d4 |
| `position` | whole number | yes | Order in the text |  | 100% | 1 |
| `about_id` | text | yes | The text, saying, statement or stance |  | 100% | SM-cb78aa855e75 |
| `what_en` | text | yes | What is not known |  | 100% | Why doctor David and Pedro de Ortega are noted here |
| `mark` | text | yes | Why | codes: [unknown_mark](#codes-unknown_mark) | 100% | not_stated |
| `note_en` | text |  | More on it |  | 16% | The copied lines give only the sums. |

### reading_pass

Layer: analysis. What a reader answered to each question of the one pass over a text (docs/READING_PASS.md): filled, nothing here, or not done and why. So an empty table can be told from one that nobody looked at. A text without a row was read before the question was asked, or is still to be read again for it: v_reading_pass shows it as not_asked. Rows today: 4,304.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier RP-… |  | 100% | RP-53b6481a9a12 |
| `source_id` | text |  | The document | → [`sources`](#sources).`id` | 82% | F-62ad69920e0f |
| `work_id` | text |  | Or the literary work | → [`works`](#works).`id` | 18% | WK-6c98f5571201 |
| `section` | text | yes | The question | codes: [pass_section](#codes-pass_section) | 100% | group_traits |
| `answer` | text | yes | filled, nothing or not_done | codes: [pass_answer](#codes-pass_answer) | 100% | filled |
| `why_en` | text |  | Why it was not done |  | 3% | It needs two readers who have not seen each other's answers |
| `reader` | text | yes | Who read it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | toledo-antonio-de-torres-musico-madrid-1570-01 |

### passages_left_out

Layer: analysis. Passages of a text that a reader looked at and did not take apart into who says what, with the reason. Those that are neither here nor in saying_texts are still to do: v_passages_apart counts them. Rows today: 6,457.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `passage_id` 🔑 | text | yes | The passage, of a document (T-…) or of a literary work (WP-…) |  | 100% | T-57f088818bf3 |
| `why` | text | yes | The reason | codes: [left_out](#codes-left_out) | 100% | no_statement |
| `like_id` | text |  | The passage that was taken apart in its place: one line of the same list, or the same words |  | 16% | T-348e6b283dae |
| `note_en` | text |  | More on it |  | — | — |
| `reader` | text | yes | Who decides it |  | 100% | claude-opus-5-6 |
| `read_on` | date | yes | When |  | 100% | 2026-12-29 |
| `batch` | text | yes | File it came in |  | 100% | toledo-diego-ruiz-abarca-almagro-1783-01 |

### hypotheses

Layer: analysis. Rival explanations. Our reasoning, written by an AI model and not reviewed, kept apart from the sources. Rows today: 27.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier |  | 100% | conversos-linaje-b-inquisicion |
| `topic` | text | yes | Question they compete on |  | 100% | conversos-cuando-pesa-el-linaje |
| `kind` | text |  | phase, integration, continuity, or machinery (several measures that worked as one) |  | 100% | phase |
| `thesis` | text | yes | Thesis |  | 100% | — |
| `period` | text |  | Years |  | 100% | 1400..1800 |
| `rivals` | JSON text |  | Rival hypotheses |  | 100% | ["vaqueiros-linaje-a-cambio", "vaqueiros-linaje-c-generos"] |
| `what_would_change_it` | text |  | What would change it |  | 100% | — |
| `status` | text | yes | open, weakened or abandoned |  | 100% | open |

### hypothesis_evidence

Layer: analysis. Evidence for and against each hypothesis. Rows today: 109.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `hypothesis_id` | text | yes | Hypothesis | → [`hypotheses`](#hypotheses).`id` | 100% | conversos-linaje-b-inquisicion |
| `side` | text | yes | For or against | codes: [hypothesis_side](#codes-hypothesis_side) | 100% | against |
| `target_id` | text |  | Claim or event it rests on; empty = only a report is cited, nobody has tied it to a claim yet |  | 33% | E-6a98a7a01589 |
| `text` | text |  | What it says |  | 100% | — |
| `fallen` | 0 or 1 | yes | 1 if that claim or event no longer stands |  | 100% | 0 |

### objections

Layer: analysis. What a descendant, a community or anybody else objects to in a record. It is kept beside the record, and hides nothing. Rows today: 0.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier |  | — | — |
| `about` | text | yes | Identifier of the record |  | — | — |
| `kind` | text | yes | What they say is wrong with it | codes: [objection](#codes-objection) | — | — |
| `raised_by` | text |  | Who, in general terms, never their name |  | — | — |
| `raised_on` | text |  | Date |  | — | — |
| `text` | text |  | What they say |  | — | — |
| `answer` | text |  | Our answer |  | — | — |
| `state` | text | yes | State | codes: [objection_state](#codes-objection_state) | — | — |

### decisions

Layer: analysis. Reversible decisions: joining, refuting, withdrawing, inferring ties. Those that a rule makes at each build start with auto: and lapse with what they rest on. A cancelled one stays here with in_force = 0. Rows today: 2,266.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier |  | 100% | id-chuetas-no-513d-0258 |
| `type` | text | yes | Type | codes: [decision_type](#codes-decision_type) | 100% | same_person |
| `decided_on` | text | yes | Date |  | 100% | 2026-12-23 |
| `author` | text | yes | Who decided |  | 100% | detector de redes |
| `probability` | number |  | 0 to 100 |  | 83% | 96.0 |
| `reason` | text |  | Reason |  | 100% | el mismo edicto de Briviesca |
| `data` | JSON text | yes | The decision in full |  | 100% |  |
| `in_force` | 0 or 1 | yes | 0: it was cancelled by another decision, which says why |  | 100% | 1 |

### translations

Layer: book-keeping. English for the free Spanish texts of the tables, by the Spanish text itself, so that it serves wherever that text stands. What is not here has not been translated: show the Spanish, marked as Spanish. Titles and summaries have their own columns _en, which win. Rows today: 173,667.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `text_es` 🔑 | text | yes | Text in Spanish, exactly as in the table |  | 100% | Obispo en Italia, antes fraile francisco |
| `text_en` | text | yes | English |  | 100% | Public prison of Maqueda |
| `status` | text | yes | Who has read it | codes: [text_status](#codes-text_status) | 100% | machine |
| `kind` 🔑 | text | yes | Whose words the first column holds: ours, or those of a document, which may be in another language than Spanish. Join by the text and by kind, because the same word may be ours in one place and of a document in another | codes: [translation_kind](#codes-translation_kind) | 100% | ours |

### groups

Layer: book-keeping. Names that sources apply to people. A name applied, never an essence. Rows today: 89.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `code` 🔑 | text | yes | Code. Its first part is in the list group_axis |  | 100% | LEG.BANISHED |
| `name_en` | text | yes | Label in English |  | 100% | Called twice married |
| `name_es` | text | yes | Label in Spanish |  | 100% | Expósitos |
| `definition_en` | text |  | Definition in English |  | 100% | People walled in beside a church by their own vow. |
| `definition_es` | text |  | Definition in Spanish |  | 100% | Personas a las que una fuente llama mulatas. |
| `not_included_en` | text |  | What it does not mean, in English |  | 87% | Not every pedlar or wet nurse from the north. |
| `not_included_es` | text |  | What it does not mean, in Spanish |  | 87% | No es un diagnóstico nuestro. |
| `who_uses_the_word_en` | text |  | Who uses the word in what we have read, in English |  | 16% | Judges (95), administration (11), clergy (5). |
| `who_uses_the_word_es` | text |  | The same in Spanish |  | 16% | Jueces (95), administración (11), clero (5). |
| `reviewed` | 0 or 1 | yes | 1 if a person has reviewed the definition; 0 if only an AI model wrote it |  | 100% | 0 |

### vocabulary

Layer: book-keeping. Every controlled code used in the tables, with its label in both languages. Rows today: 1,887.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `vocabulary` 🔑 | text | yes | Name of the list |  | 100% | maker_role |
| `code` 🔑 | text | yes | Code |  | 100% | expulsion |
| `label_en` | text | yes | Label in English |  | 100% | honour |
| `label_es` | text | yes | Label in Spanish |  | 100% | disputado |
| `definition_en` | text |  | Definition, where the label is not enough |  | 60% | No document says it: we deduce it |
| `family` | text |  | The wider heading under which a list shows this code: a code of the list named <vocabulary>_family. Empty if the list has no families |  | 3% | crime |

### places

Layer: book-keeping. Places, located. All coordinates come from the memory of an AI model unless checked = 1. Rows today: 2,856.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `id` 🔑 | text | yes | Identifier L-… |  | 100% | L-el-provencio-cuenca |
| `name` | text | yes | Name today |  | 100% | Erandio |
| `name_en` | text |  | The usual name of today in English, if it is another. Empty: the same as name |  | 7% | Greece |
| `type` | text |  | Kind | codes: [place_type](#codes-place_type) | 100% | other |
| `province` | text |  | Province |  | 85% | Gers |
| `province_en` | text |  | The same in English, if it is another |  | 7% | Navarre |
| `region` | text |  | Region |  | 79% | Castilla y León |
| `region_en` | text |  | The same in English, if it is another |  | 68% | Balearic Islands |
| `country` | text |  | Country |  | 100% | España |
| `country_en` | text |  | The same in English, if it is another |  | 93% | Spain |
| `lat` | number |  | Latitude |  | 100% | 39.6 |
| `lon` | number |  | Longitude |  | 100% | -5.08095 |
| `radius_km` | number |  | How far the point may be from the truth, or from the edge of a large place |  | 100% | 2.0 |
| `checked` | 0 or 1 |  | 1 if checked against a gazetteer |  | 100% | 0 |
| `note` | text |  | Note |  | 85% | Coordenadas de GeoNames, paquete cities.json 1.1.67. |

### place_wordings

Layer: book-keeping. Each name of a place used in the claims, and where it was located, unless a claim says otherwise in place_readings. Rows today: 4,539.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `wording` | text | yes | As entered |  | 100% | Extremadura |
| `n` | whole number | yes | Times used |  | 100% | 1 |
| `place_id` | text |  | Place | → [`places`](#places).`id` | 87% | L-entrambosrios-ourense |
| `confidence` | number |  | 0 to 100; empty = no doubt was recorded |  | 35% | 90.0 |
| `reason` | text |  | Why it could not be located, or why there is doubt |  | 3% | No es un lugar: juzgado no leído |

### batches

Layer: book-keeping. Each file of extraction, with who made it and when. Rows today: 1,571.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `batch` 🔑 | text | yes | Name of the batch |  | 100% | gaceta-menores-1900-1904-palabras-01 |
| `study` | text |  | What was being read | codes: [study](#codes-study) | 100% | inquisition |
| `created_on` | text | yes | Date it was made |  | 100% | 2026-12-26 |
| `created_by` | text | yes | Who made it |  | 100% | Claude, project thread "Close the transcription gap" |
| `model` | text |  | Model, if a program read the reports |  | 100% | claude-opus-5-6 |
| `reports` | JSON text |  | Project reports it comes from |  | 100% | ["gitanos-jaca-1435-palabras-02/report.md"] |
| `notes` | text |  | Notes |  | 30% | Importado de origen-quinquis/fichas/parejas.csv |

### meta

Layer: book-keeping. About this build: release, licence, how to cite, and what these data cannot show. Rows today: 13.

| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |
|---|---|---|---|---|---|---|
| `key` 🔑 | text | yes | Key |  | 100% | release |
| `value` | text |  | Value |  | 100% | 6.0.100 |

## Views

Ready-made questions. They hold no data of their own.

### persons

The people of actors: one row per person. It was a table until people and collectives were put together, and keeps its columns.

Fields: `id`, `name`, `label`, `sex`, `level`, `study`, `birth_from`, `birth_to`, `birth_basis`, `death_from`, `death_to`, `death_basis`, `active_from`, `active_to`, `mentioned_until`, `groups`, `summary_es`, `summary_en`, `life_story_es`, `life_story_en`, `translation_status`, `story_to_check`, `not_to_confuse_with`, `verification`, `n_sources`, `disputed`, `note`, `life_id`.

### collectives

The collectives of actors: a confraternity, a gang, a tribunal, "the women of the town". It was a table until people and collectives were put together, and keeps its columns: description_es and description_en are label and label_en.

Fields: `id`, `description_es`, `description_en`, `type`, `type_disputed`, `sex`, `place`, `place_id`, `date_text`, `date_from`, `date_to`, `level`, `source_id`, `standing`, `note`, `batch`.

### institutions

The collectives of actors that are described as an institution: a court, a council, a tribunal, a parish. It was a table, and keeps its columns. Whom it answered to, where it sat and what it could do are in institution_relations and institution_powers.

Fields: `collective_id`, `kind`, `unit`, `note`, `batch`.

### institution_names

The names under which our records mention an institution: the rows of names that belong to a collective. It was a table, and keeps its columns.

Fields: `collective_id`, `name`, `search_key`, `batch`.

### work_passages

The words copied from literary works, with their page: the rows of passages that have an edition_id. It was a table until all documents were put together, and keeps its columns.

Fields: `id`, `batch`, `position`, `edition_id`, `page`, `image`, `text`, `read_from`.

### v_life

One person, everything in order: what, when, where, who says it and from which source. ORDER BY position. Rows with standing = 0 are shown so that nobody is surprised; leave them out to count. (denied) before what means that the speaker says it is NOT so. A place where nobody says they were is named for what it was: barred_from, sent_to, bound_for, sought_in or not_there, never was_in; was_there says it for every place, as in v_stops.

Fields: `person_id`, `position`, `what`, `presence`, `was_there`, `stance`, `value`, `other`, `other_id`, `event`, `date_text`, `date_from`, `date_to`, `date_kind`, `date_said`, `sequence`, `duration`, `place_words`, `place`, `place_id`, `kind_of_place`, `place_confidence`, `rival_places`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `undermined`, `evidence`.

### v_stops

SAVED also as the table stops, the same rows: use that one to count over everybody. EVERY PLACE in the record of a person, a collective or an event, one row each, for drawing it on a map and following it through time. meaning says what the place was for them; was_there says whether that puts them there: stated, implied (nobody says it in so many words, but something shows it: they married or took part in something that happened there, the text of the event shows them there, or we deduce it from what the source tells), origin, legal (a domicile in law), after_death, unknown or no. The seat of a court, the town where a notice was printed, a destination nobody says was reached and a place of banishment are "no"; so are a place somebody denies, an event held after the person had died or in their absence, and any place where another claim says that they were not_there on those dates (a wedding by proxy). The steps of one journey keep their own order, whatever document tells each of them. The seat of a court is implied only for somebody whom the text brings before it, in an event with no other place. When only a program worked out what the place was (meaning_assumed = 1), was_there is unknown and no line is drawn. ORDER BY position; order_from says where the order comes from. began_by = the latest day on which it can have begun; for somebody who took part in a long event on an unknown day, its last day. A stop that WE deduced has no source_id: place_claim_id leads to the source of the place.

Fields: `who_id`, `who_kind`, `position`, `order_from`, `meaning`, `was_there`, `stance`, `date_text`, `date_from`, `date_to`, `began_by`, `date_kind`, `date_said`, `sequence`, `duration`, `journey`, `place_words`, `place_text`, `place_id`, `place`, `place_type`, `lat`, `lon`, `radius_km`, `place_confidence`, `is_one_of_rival_places`, `meaning_assumed`, `event_id`, `place_claim_id`, `record_id`, `batch`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `stands`, `undermined`.

### v_route_steps

From one stop to the next, for drawing lines. how says what joins them: recorded_journey (the source tells the journey), told_order (one speaker, or one document whose voices agree, gives the order), from_origin (from the only birthplace anybody states to the stop that is certainly the first of all we know), date_order (joined only by us, because one is known to have begun before the other, or they had left the one by the day they were in the other), maybe_not_first (from the birthplace to a stop that may not be the first) or order_unknown. draw = 0 where no line should be drawn: the last two, or an end with no place on the map. another_stop_may_fall_between = 1: the order of these two is known, but another recorded stop, dated less closely or not at all, may belong between them: draw it as a broken line. No line leaves a place of death, and none leaves a birthplace when two are stated. Witnesses or documents that tell the same journey differently have a track each. A line is never the road they took. track keeps apart where they were (dated) and where they were domiciled in law (domicile): being a vecino of a town does not prove being in it. SAVED also as the table route_steps, the same rows: use that one to count over everybody. Rival places and stops where nobody puts them there are left out: see v_stops.

Fields: `who_id`, `who_kind`, `track`, `from_position`, `to_position`, `from_place`, `to_place`, `from_place_id`, `to_place_id`, `from_lat`, `from_lon`, `to_lat`, `to_lon`, `from_meaning`, `to_meaning`, `from_date`, `to_date`, `from_date_from`, `from_date_to`, `to_date_from`, `to_date_to`, `how`, `draw`, `another_stop_may_fall_between`, `weakest_presence`, `lowest_place_confidence`, `meaning_assumed`, `same_record`, `from_claim_id`, `to_claim_id`, `from_source_id`, `to_source_id`, `from_modality`, `to_modality`.

### v_group_moves

How the people of a group moved, between which places and in which decade of arrival. people is the number the answer rests on: those recorded here, never the size of a movement. A name is an attribution: named_by says whether the period or we gave it.

Fields: `group_code`, `named_by`, `how`, `from_place_id`, `from_place`, `to_place_id`, `to_place`, `decade`, `people`, `collectives`, `rests_on`, `claims`, `who_ids`.

### v_same_place

POSSIBLE coincidence of two people: same place, dates that overlap. It does not say that they met. same_event = 1 when both took part in one event. Look at place_type (a country is not a meeting place) and at the width of the dates.

Fields: `who_id`, `other_id`, `other`, `place_id`, `place`, `place_type`, `was_there`, `other_was_there`, `overlap_from`, `overlap_to`, `date_text`, `other_date_text`, `same_event`, `claim_id`, `other_claim_id`, `source_id`, `other_source_id`.

### v_claims_short

START HERE to read claims: the same rows as the table claims, one for each, with the names in place of the identifiers and only the columns that nearly every claim has. told_by is the speaker by name, or else by kind. words are those of the document that support the claim, where we have them. also_filled names the other columns of claims that say something in this row, such as coercion or said_in: look them up there by claim_id. What the program supplied by default is not named there. A group is shown by its code: the table groups gives its name. standing = 1 for what can be counted.

Fields: `claim_id`, `about_id`, `about`, `predicate`, `what`, `object_id`, `detail`, `term`, `words`, `date_text`, `place_text`, `told_by`, `voice`, `modality`, `standing`, `document`, `page`, `also_filled`.

### v_testimony

Who said what about whom: every claim whose speaker is known by name, and every accusation. "not named in the report" means that somebody looked.

Fields: `speaker_id`, `speaker_name`, `about_id`, `about`, `predicate`, `value`, `object`, `object_label`, `said_in`, `on_behalf_of`, `heard_from`, `coercion`, `stance`, `stance_shown`, `date_text`, `date_said`, `words`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_event_persons

Who took part in each event, and in what role. The number of rows is the number of people NAMED HERE, never the size of the event.

Fields: `event_id`, `title_es`, `date_text`, `who_id`, `who_kind`, `label`, `role`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_event_places

Every place of every event, with what the place is and who says so.

Fields: `event_id`, `title_es`, `reality`, `place_role`, `place_words`, `place_text`, `place_id`, `place`, `lat`, `lon`, `radius_km`, `place_confidence`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_event_reach

Where each event reached: the places that its own record gives (reach = the place role: decided, took_effect, happened…) and, apart, the homes of the people it touched (reach = home_of_person). A home is not a claim about the event: it says where the people judged, helped or punished lived, as their sources give it. Use it to draw a decision on the land it fell on and not only on the seat of the court.

Fields: `event_id`, `reach`, `place_id`, `place`, `place_text`, `lat`, `lon`, `radius_km`, `person_id`, `role`, `claim_id`, `standing`.

### v_event_versions

Date, place and reality of each event as each source gives them. Look here when date_disputed, place_disputed or versions_differ is set.

Fields: `event_id`, `title_es`, `attribute`, `value`, `date_from`, `date_to`, `date_kind`, `n_versions`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `version_id`.

### v_sizes

Every figure that sizes an event or a collective, one row each, with who says it. The last rows are durations worked out from the dates. The number of people named in the database is not here on purpose: it is never the size of an event.

Fields: `event_id`, `collective_id`, `label`, `aspect`, `unit`, `per`, `sex`, `part`, `reach`, `quantity_min`, `quantity_max`, `uncertain`, `origin`, `formula`, `amount`, `words`, `our_words`, `measure_id`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_event_size_range

For the map and the timeline: one row per event, aspect, unit and reach, from the lowest to the highest figure still standing. state says how to draw it. Every event is here; no_figure means that nobody has ENTERED one: the text of the event may still give a number, and it does not mean that it was small. size_of_a_group_in_it = the recorded size of a collective that took part, one row per role: never add them.

Fields: `event_id`, `aspect`, `unit`, `per`, `sex`, `reach`, `lowest`, `highest`, `open_below`, `open_above`, `approximate`, `different_figures`, `speakers`, `sources`, `origins`, `state`.

### v_event_share

Share of a whole, worked out here and never stored: the figure against the whole its speaker gives, or against every figure for the population of the group. Both sides keep their speaker. Same unit only. years_apart is the distance between the event and the population figure: a share over many years apart means little.

Fields: `event_id`, `claim_id`, `aspect`, `unit`, `part`, `sex`, `figure_by`, `figure_name`, `amount`, `whole_by`, `whole_name`, `whole`, `share_low`, `share_high`, `years_apart`, `figure_source`, `whole_source`, `status`.

### v_ties

Ties between people and collectives, with both names. basis_assumed = 1: the reader did not say how the tie is known, and the program put "written", because readers are told to say it when a tie is inferred; it is so for nearly all of them, so "written" means that nobody declared an inference. possibly_same is left out: it is a doubt about identity, not a tie. A tie that somebody denies is left out too: see v_testimony. kin_only_in_words = 1 when the record of either person names relatives in words that are not entered as people: they are not alone because this list is short.

Fields: `subject`, `subject_kind`, `subject_label`, `predicate`, `object`, `object_kind`, `object_label`, `value`, `term`, `tie_kind`, `basis`, `basis_assumed`, `probability`, `date_text`, `date_from`, `date_to`, `date_end_to`, `attested_on`, `kin_only_in_words`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `undermined`.

### v_parentage

Parent and child. probability is empty when nobody estimated it: "written" is not "certain". rivals = how many different people are given for the same place of father or mother, this one included.

Fields: `parent`, `parent_label`, `child`, `child_label`, `predicate`, `tie_kind`, `basis`, `basis_assumed`, `probability`, `estimate`, `rivals`, `modality`, `status`, `standing`, `speaker`, `speaker_label`, `voice`, `claim_id`, `source_id`, `page`.

### v_group_claims

Every time somebody applies a group name to a person or collective: who says it, when, with what force and why. voice: period, period_as_reported (we have it through a catalogue or study), modern, ours, not_recorded. words_by says who wrote the words we have: archive_staff beside a speaker of the period means that an indexer reports what that person wrote. stance_shown is the stance to show and to count: not_stated = no reader said whether the speaker affirms the name, and the affirms kept in stance was supplied by the program; our_filing = nobody says it, it is where we file one of our own collectives.

Fields: `who_id`, `who_kind`, `label`, `group_code`, `term`, `term_unconfirmed`, `contrast`, `stance`, `stance_shown`, `assumed`, `date_text`, `date_from`, `date_said`, `coercion`, `grounds`, `heard_from`, `alternative_reading`, `probability`, `basis`, `said_in`, `words`, `words_by`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `undermined`, `evidence`.

### v_terms

Words used for each group, by whose word it is. Rows with no group_code are the other words that class a person (called): Old Christian, neighbour of good name, of sound mind. Only words found inside a quotation, and only from speakers who do not deny them; what they oppose to it is in contrast. first_applied_here is the first time the word is APPLIED TO SOMEBODY in this database; the word may stand earlier in a passage or a law: look for it in passages.text too (example query "First time a word is seen"). stances are the ones to show, as in stance_shown of v_group_claims: not_stated = the program had supplied affirms.

Fields: `term`, `group_code`, `voice`, `n`, `sources`, `first_applied_here`, `last_applied_here`, `speakers`, `stances`.

### v_group_counts

People behind each group name, by who applies it. word_not_copied = somebody of the period says it, but the word itself has not been copied: do not quote it. Counts say what was read, not how common anything was. One person can be in several columns.

Fields: `group_code`, `name_en`, `name_es`, `people_named_here`, `named_by_the_period_with_its_word`, `by_the_period_word_not_copied`, `period_as_reported_with_its_word`, `period_as_reported_word_not_copied`, `named_by_scholars_or_catalogues`, `named_by_us`, `speaker_not_recorded`, `only_by_us_or_scholars`, `sources`, `batches`, `claims`, `stance_assumed`.

### v_cases

Charges, endings, punishments and harms in one list, one row each: who, sex, office, date, who says it. measure = offence, outcome, penalty or harm; denied_offence and the like are what somebody says did NOT happen: never count them as charges. office comes from decided_by or, if empty, from whoever judged the case (office_basis says which: stated, judge_in_the_case or seat_only, where all we know is the town of the court). threatened_penalty is what a law or order says will be done, to nobody in particular. conditional_penalty was ordered against somebody only if something happens, such as breaking the banishment: count it apart, because nothing here says that it was carried out. Saved also as the table cases, the same rows and faster. papers_of is the archive series that tells it: it is not the court that decided, but it is known for nearly every row. event_found_by_us = 1: the claim names no event, and it is the only case of that person in that document.

Fields: `measure`, `code`, `amount`, `quantity_min`, `quantity_max`, `unit`, `detail`, `joint`, `derived`, `words`, `our_words`, `who_id`, `who_kind`, `who_label`, `sex`, `event_id`, `event_found_by_us`, `date_from`, `date_to`, `office`, `office_basis`, `papers_of`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `stance`, `batch`.

### v_money

Every sum with who says it, for whom, when and from which source. Rival statements of one sum are rival rows: do not add them. To add up, take standing = 1, part = 0, one system, one unit, one kind, one speaker per case, and count each joint key once.

Fields: `id`, `claim_id`, `counterpart`, `collected_by`, `paid_by`, `kind`, `direction`, `amount`, `quantity_min`, `quantity_max`, `unit`, `system`, `system_inferred`, `uncertain`, `per`, `of_sex`, `for_how_many`, `each`, `times`, `payment`, `asset`, `part`, `joint`, `words`, `our_words`, `who_id`, `who_kind`, `who_label`, `sex`, `predicate`, `event_id`, `value`, `date_text`, `date_from`, `date_to`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `batch`.

### v_initiatives

What people and collectives we follow started themselves: petitions, complaints, claims, protection. Background figures are left out. Being the author of an act of violence is not here.

Fields: `who_id`, `kind`, `label`, `level`, `sex`, `role`, `event_id`, `title_es`, `type`, `date_text`, `response`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_same_institution

Pairs of people recorded in the same institution at overlapping dates, once each. Same place; contact not documented.

Fields: `collective_id`, `description_es`, `person_a`, `person_b`, `dates_a`, `dates_b`, `claim_a`, `claim_b`, `source_a`, `source_b`.

### v_co_accused

Pairs of people accused in the same case, once each. It does not show that they knew each other.

Fields: `event_id`, `person_a`, `person_b`, `claim_a`, `claim_b`, `source_a`, `source_b`.

### v_by_sex_and_group

Women and men who carry the same name, compared: charges, endings, punishments, harms, money and situations, each with its denominator, one reading area at a time. people_with_the_name = everybody of that sex who carries it in this database; sources_on_them = documents behind them. named_by says whose label it is. area = the reading campaign through which the person first came in: compare women and men inside one area, because we read different documents in each. Fewer women in the documents does not mean that fewer women were affected.

Fields: `group_code`, `named_by`, `area`, `measure`, `code`, `modality`, `sex`, `people_named_here`, `people_with_the_name`, `sources`, `sources_on_them`, `unchecked_rows`.

### v_kin_without_the_name

Kin of people who carry a group name, who do not carry it themselves in anything we have read. Wives known only through their husbands are here. It does NOT say that the name belonged to them.

Fields: `group_code`, `named_by`, `kin_id`, `kin`, `sex`, `predicate`, `named_id`, `claim_id`, `source_id`, `status`, `speaker`.

### v_group_bases

ON WHAT BASIS EACH SPEAKER DEFINES A GROUP, one row for each basis. said_by tells the speaker of the document (speaker) from a modern scholar or cataloguer (modern) and from us (us): never count them together. words is empty where only a code was noted, before December 2026. A name without a row has no basis noted yet: that is not the same as a speaker who gives none.

Fields: `found_in`, `ref_id`, `group_code`, `group_named`, `basis`, `told`, `use`, `words`, `speaker`, `said_by`, `sure`, `date_from`, `date_to`, `source_id`.

### v_basis_readings

HOW OFTEN THE WORDS SAY ON WHAT BASIS, one row for each mention of a group that was read for this. Count silent as an answer. A mention that is not here was not read: never count it as silent. bases holds the grounds found, with what the speaker does with each. Several rows can rest on the same words: count said_in to count each statement once. These are the documents somebody kept and we read, not all that were said.

Fields: `ref_id`, `said_in`, `kind`, `group_code`, `group_named`, `result`, `words_seen`, `bases`, `stance`, `speaker`, `said_by`, `date_from`, `date_to`, `source_id`, `note`.

### v_basis_name_consequence

FROM THE GROUND TO THE NAME AND TO WHAT FOLLOWS, one row for each consequence and each basis of the same name said in the same place. tied_by = document when the document itself ties that ground to the consequence; us when only we set the two side by side; empty when no basis of that name was noted there. Rows multiply when a text has several of each: count consequence_id, never rows.

Fields: `consequence_id`, `group_code`, `group_named`, `basis`, `basis_words`, `basis_told`, `basis_use`, `ground_in_the_consequence`, `tied_by`, `domain`, `direction`, `consequence_words`, `consequence_told`, `stance`, `even_if`, `undoes_id`, `speaker`, `speaker_name`, `basis_speaker_name`, `source_id`, `page`.

### v_group_attributes

WHAT IS SAID OF THOSE WHO BEAR A NAME, in the documents and in literature, one row for each trait and group. level tells them apart: never add them up, for a character of a novel is not a witness. stance is what that speaker does with the trait; it says nothing of whether it was true.

Fields: `level`, `ref_id`, `group_code`, `group_named`, `what_es`, `what_en`, `words`, `stance`, `of_whom`, `speaker`, `speaker_name`, `source_id`, `work_id`, `page`, `sure`.

### v_denials

WHAT IS DENIED, in four kinds that must not be mixed: name (the name does not apply), ground (the reason given for the name), trait (the name stands, and what is said of those who bear it is rejected), treatment (what should follow from the name is rejected). level tells documents from literature. A denial is somebody's word, and shows neither that they were nor that they were not.

Fields: `level`, `denied`, `ref_id`, `group_code`, `group_named`, `put_in_its_place`, `words`, `of_whom`, `speaker`, `source_id`, `work_id`, `date_from`.

### v_sex_as_reason

Where a speaker gives being a woman or a man as a reason, with the other reasons beside it; and where somebody argues that it was one (gender_reading). found_in tells them apart. case_id groups rows from one case.

Fields: `found_in`, `case_id`, `who_id`, `what`, `value`, `grounds`, `stance`, `words`, `evidence`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`.

### v_claim_evidence

Each claim beside the words it rests on, in the whole passage and in the part that matters, with where they stand, whether they were read again and which reading is preferred. Start here to check a claim.

Fields: `claim_id`, `subject_label`, `subject`, `predicate`, `object`, `value`, `status`, `standing`, `undermined`, `evidence`, `speaker`, `claim_page`, `relation`, `words`, `passage`, `words_by`, `words_by_basis`, `read_from`, `pages`, `image_from`, `read_again`, `better_reading`, `source_id`, `shelfmark`, `title`, `url`, `report`, `passage_id`.

### v_to_transcribe

What is missing in the source layer, document by document: claims whose words nobody has copied, quotations to confirm, and claims read in an image with no page. Those with most claims first.

Fields: `source_id`, `shelfmark`, `title`, `type`, `url`, `claims`, `without_words`, `quotes_to_confirm`, `image_claims_without_page`.

### v_sources

Each document with how close we have come to it, whether somebody contests it, and what rests on it: documents, literature, studies and catalogues alike, told apart by role and type. work_ids: the literary works that it carries, and work_written when they were written or first printed, for date is the year of the copy that we opened. A document with no claims and no work was read and gave nothing.

Fields: `id`, `shelfmark`, `title`, `type`, `date`, `url`, `pares_id`, `variants`, `date_from`, `date_to`, `reuse`, `credit`, `found_by`, `role`, `role_from`, `access`, `contested`, `copy_of`, `claims`, `passages`, `work_ids`, `work_written`.

### v_untranslated

Free Spanish texts that a page would show and that have no English yet, by field. n = different texts.

Fields: `field`, `n`, `without_english`.

### v_joins

Each joining of records, with its probability and who decided it. For the doubt along a path, use tools/path_doubt.py.

Fields: `decision_id`, `type`, `record_a`, `record_b`, `probability`, `author`, `decided_on`, `reason`.

### v_six_questions

One row for each event, question and answer: 1 set_apart_by_institution, 2 set_apart_by_community, 3 own_name (a participant accepts a name, in the document that puts them in the event), 4 name_refused (the same, denying it or its grounds), 5 took_part_or_let_in (admitted, recognised, exempted, or a wage, trade, loan, rent, dowry or annuity), 6 neither. Every event has at least six rows, so count events with COUNT(DISTINCT event_id), never rows. not_stated means that nothing here answers the question, and never no. In 1 and 2, either (a guild or confraternity), other_author (an owner, an employer, other) and author_not_stated stand under both questions: do not add 1 and 2. yes_under_constraint: coercion is filled. In 6 there is no yes, because a program cannot tell: nothing_recorded (concerns = life) or only_a_name (only a name and no effect: somebody has to read it). found_in and ref_id lead to the row that answers

Fields: `event_id`, `title_es`, `question`, `asks`, `answer`, `found_in`, `ref_id`, `group_code`, `detail`, `agent`, `agent_kind`.

### v_group_reading

For each group and each voice that gives the name (named_by): how many sources give it, how each was read at best (on image, in automatic text, or sources_not_opened = known only through a study, a catalogue, an index or a search), and how many people and collectives carry it. NEVER add rows: one source and one person can stand under several voices. Sources, passages, people and collectives are four measures. passages_in_those_sources counts all their copied passages, not only those with the name. first_date and last_date are the dates of the names, not the span of the group. More sources for one group may only mean that more was kept, put online or read. Always show named_by

Fields: `group_code`, `named_by`, `sources`, `sources_read_on_image`, `sources_read_in_automatic_text`, `sources_not_opened`, `passages_in_those_sources`, `people`, `collectives`, `first_date`, `last_date`, `names_without_date`.

### v_place_history

What is recorded of each place through time: its names, and what it was part of, who ruled it, which court or bishopric it belonged to. One row for each name or relation, each with its source. Where nothing is recorded there is no row, and that says nothing about the place.

Fields: `place_id`, `place`, `what`, `kind`, `other`, `other_place_id`, `collective_id`, `language`, `date_text`, `date_from`, `date_to`, `date_end`, `date_end_to`, `event_id`, `sure`, `words`, `source_id`, `page`, `record_id`.

### v_place_at

For each dated place in the record of somebody, a collective or an event: what that place was part of, who ruled it, which court or bishopric it belonged to AT THAT DATE. A village takes what is recorded of the county that it was part of: steps says how many relations were followed, and relation_ids which. holds is the weakest of them all. Two rows with the same relation and different others are two rulers, or two sources that disagree. No row = nothing recorded for that date, never that nobody ruled there.

Fields: `who_id`, `who_kind`, `claim_id`, `place_id`, `place`, `date_text`, `date_from`, `date_to`, `relation`, `other`, `other_place_id`, `collective_id`, `holds`, `steps`, `sure`, `source_id`, `relation_ids`.

### v_times

EVERY DATE of the database in one shape. time_of keeps apart three times that must never be mixed: when the thing happened (historical), when it was said or written down (documentary), and when we read or corrected it (research). what says what the date is of; record_id is the row it comes from and about_id who or what it dates. precision is worked out from the two limits. Claims without a date are not here. A claim that does not stand is here, with standing = 0. NEVER count rows as facts: one event can have several dated claims.

Fields: `time_of`, `what`, `record_id`, `about_id`, `date_text`, `date_from`, `date_to`, `date_end`, `date_end_to`, `precision`, `date_kind`, `date_basis`, `calendar`, `date_as_written`, `source_id`, `standing`.

### v_institutions

Each institution in one row: its kind, its place, whom it answered to and where it sat as far as a source here says so, and how much of the database rests on it. papers_made_sure counts only documents that say who made them; papers_made_guess, those that we assign by their shelfmark. Never add the counts: one act can be told by several sources.

Fields: `institution_id`, `description_es`, `description_en`, `kind`, `unit`, `place`, `place_id`, `date_text`, `answers_to`, `seats`, `powers`, `acts`, `mentions`, `papers_made_sure`, `papers_made_guess`, `names`.

### v_source_institution

The institution that made each document: one row for each document and body. basis = from_the_shelfmark is a guess and must be shown as one. It is not who speaks in the document. A document without a row has no maker entered.

Fields: `source_id`, `shelfmark`, `institution_id`, `institution`, `kind`, `unit`, `role`, `basis`, `sure`, `words`, `institution_from`, `institution_to`.

### v_institution_acts

Everything that an institution is recorded as doing, in one shape: the acts read for this purpose (institution_acts) and the mentions found in the fields of claims and effects (institution_mentions). record_id is the act, the claim or the effect. A claim with voice of an institution is something it said, and never proof that it is true.

Fields: `institution_id`, `institution`, `kind`, `office`, `person_id`, `person`, `role`, `event_id`, `claim_id`, `basis`, `sure`, `words`, `source_id`, `page`, `found_in`, `record_id`.

### v_institution_effects

From the institution to whom it touched: which body took part in an event, by which rule if one was invoked, and what is recorded there of each person (charge, ending, punishment, harm) or of a group (effect). It says that both are recorded in one event. Whether the body itself decided the punishment is said by role: summoned and spoke do not mean that it did.

Fields: `institution_id`, `institution`, `role`, `basis`, `event_id`, `title_es`, `date_text`, `rules`, `touched`, `touched_id`, `measure`, `code`, `stance`, `modality`, `record_id`.

### v_naming_and_power

For each time that somebody of the period names a person or a collective, what the voice that names could do and what is recorded as happening to the one who is named, in the same document. institution is known only where a record names it. charged and suffered are what the same source tells of the same person: they came together, and nothing here says that the name was the cause. nothing_recorded never means that nothing happened.

Fields: `claim_id`, `who_id`, `who_kind`, `label`, `group_code`, `term`, `stance_shown`, `speaker`, `speaker_label`, `date_text`, `speaking_institution_id`, `institutions_of_the_case`, `charged`, `suffered`, `what_came_with_it`, `source_id`, `page`.

### v_stances

One row for each stance: the words, who speaks, inside whose saying, what is said and whether they affirm it, deny it, put it in an if, call for or forbid it. who and what are in English, words as written. does_or_is is worked out from kind. These are not claims: never add them to claims.

Fields: `stance_id`, `source_id`, `edition_id`, `text_id`, `position`, `speaker`, `told_by`, `force`, `stance`, `subject`, `subject_ids`, `subject_group`, `relation`, `object`, `object_ids`, `object_group`, `kind`, `does_or_is`, `holds`, `norm`, `amount`, `ideas`, `words`, `markers`, `statement_id`, `saying_id`, `claim_id`.

### v_statement_voices

Statements on which more than one stance is taken: who affirms and who denies the same thing. One row for each stance.

Fields: `statement_id`, `subject`, `relation`, `object`, `speaker`, `force`, `stance`, `words`, `text_id`, `stance_id`.

### v_questions_answers

Each thing said in an answer, beside the question or the words that it answers. brought_by_asker is 1 if whoever asked had already put the same statement: the idea is theirs, and the answer only takes it or refuses it. met: how the question was met, if somebody has looked. A silence has no answer, so it is only in v_questions_met.

Fields: `answer_id`, `question_id`, `source_id`, `edition_id`, `text_id`, `asker`, `asked_how`, `question_words`, `speaker`, `stance`, `subject`, `subject_ids`, `subject_group`, `relation`, `object`, `object_group`, `words`, `brought_by_asker`, `met`, `statement_id`, `stance_id`.

### v_questions_met

How each question was met, silences too: who asks whom, the words of both, and how the text or the reader says that it was met. question_id is empty if the document never writes the question. To count questions, use DISTINCT COALESCE(question_id,id): one question can have several answers. Only questions that somebody has looked at are here.

Fields: `id`, `source_id`, `edition_id`, `text_id`, `asker`, `asked`, `asked_en`, `asked_how`, `question_words`, `answer_words`, `met`, `told_by`, `met_words`, `note_en`, `reader`, `question_id`, `answer_id`.

### v_tellings

Each voice that tells an event, with its words: two rows of one event are two accounts of one deed. reality is that of the event, and stance is what this voice says. Only texts that have been broken down are here.

Fields: `event_id`, `title_es`, `reality`, `source_id`, `edition_id`, `speaker`, `told_by`, `stance`, `subject`, `relation`, `object`, `words`, `markers`, `texts`, `text_id`, `stance_id`.

### v_name_beside_own_words

The name that somebody else gives a person, beside each thing that the person says of themselves in the same document. It only puts them side by side: it does not say that one answers the other. own_is_a_name is 1 if what they say of themselves is a name or a group too. If a person has only 0, that is what we recorded, and not proof that they said nothing about the name. speaker = self says whose words they are and not who wrote them down. words and passage are empty where no words have been joined to the claim yet. Each name is repeated for each thing said: count claims with DISTINCT.

Fields: `person_id`, `name`, `source_id`, `name_claim_id`, `name_kind`, `group_code`, `name_given`, `stance`, `given_by`, `given_by_name`, `name_words`, `name_passage_id`, `own_claim_id`, `own_predicate`, `own_is_a_name`, `own_value`, `own_stance`, `own_words`, `own_passage_id`.

### v_kept_twice

Every argument and every passage about a group in a literary work, with the number of stances that rest on the same words. stances = 0: that text has not been broken down yet, or a reader left it apart. To count what is said, take these or the stances, never both.

Fields: `record_id`, `kept_as`, `source_id`, `work_id`, `words`, `gist_en`, `stances`.

### v_answers_to_rules

How somebody answers a rule, as a reader infers it, with the plain name and that of Jesús Ibáñez in 1994, a help for whoever reads him and not a verdict. honours_not_applied has none, on purpose. It belongs to those words and never to the person.

Fields: `id`, `source_id`, `edition_id`, `text_id`, `rule_en`, `response`, `ibanez`, `accepts_how`, `words`, `says_en`, `why_en`, `sure`, `reader`, `state`.

### v_idea_words

The words used for each idea, of whom they are said and with what stance. The stance is towards the statement. If against is 1, whoever denies the statement says the idea by it, and v_words_said gives the stance towards the idea.

Fields: `idea`, `word`, `subject`, `subject_ids`, `subject_group`, `stance`, `speaker`, `words`, `source_id`, `edition_id`, `text_id`, `stance_id`, `against`.

### v_reading_pass

For each document and each literary work whose words we hold, every question of the one pass and its answer: filled, nothing, not_done, or not_asked if nobody has answered. not_asked does not say that the table is empty for that text: it may have been filled before the question was put in the list. If two readings answer, the one that found something comes first.

Fields: `source_id`, `work_id`, `section`, `answer`.

### v_sample_places

Each place of each sample, with our document and how far it was read: passages = how many passages of it we hold, questions_answered = 1 if a reader answered every question of the one pass. ready = 1 if the place counts as done: we hold words of its document, or it is empty and will stay so. A document may have been read before the draw: that changes nothing, because only the lot put it here.

Fields: `sample_id`, `position`, `how`, `classes`, `drawn_ref`, `read_ref`, `source_id`, `passages`, `questions_answered`, `ready`.

### v_samples

How far each sample has been read. unbroken = the last place up to which every place is done, from the first one on. ONLY THE PLACES FROM 1 TO unbroken GIVE SHARES OF THE WHOLE, and the ones read further on must be left out until the gap is closed. drawn, stand_ins and empty say what those places are: give them with every share, because a stand-in keeps the classes in proportion and nothing else, and an empty place is an unknown and not a no.

Fields: `sample_id`, `name_en`, `name_es`, `population`, `size`, `unbroken`, `drawn`, `stand_ins`, `empty`, `questions_answered`, `read_further_on`.

### v_passages_apart

How much of each document and each literary work has been taken apart into who says what: passages with words of the text, those taken apart, those left out with a reason, and those still to do. It says what is left of our work, and nothing about the past. The words of an archivist or a scholar are not counted.

Fields: `source_id`, `work_id`, `passages`, `taken_apart`, `left_out`, `still_to_do`.

### v_words_said

THE NETWORK OF WORDS: who says what of whom, in the words of the document, under one plain idea. One row for each idea in each quotation. made_from = text (broken down into who says what) or trait (kept in group_attributes or in a portrayal). level tells documents from literature: never add them. stance: affirms, denies, and also mocked, reported, calls_for, forbids and others. The stance is towards the idea: if against is 1, the words say the contrary of the idea, and affirms and denies, or calls_for and forbids, have already been turned round. The other stances have not, so read them together with against. group_code is the group that the words name; if it is empty, they speak of the persons in subject_ids. told_by: inside whose saying the voice stands. voice_es and voice_en are the name to show, year when it spoke, and carried_by whose text brings the words to us: for a work of literature, its author. stands: own if one of those whom the document sets apart speaks, for_them if somebody speaks on their behalf, other, or unclear. An own voice in a novel is still the work of its author. If voice_en is empty, nobody has looked at that voice yet. who_id is the person, body or character that the voice is (voice_people, how = is). It is empty if several speak, or if nobody has joined it. stands_here: the side of the voice for the group in shown_under. side_judged is 1 if a reader judged that group apart (voice_sides), and 0 if stands_here only repeats stands, the side in the whole document, which may be another for this group. shown_under is the group to show it under: group_code, or if the words name none, the group where a reader put it (phrase_groups). It is empty if nobody has. about: whether the phrase speaks of the group, of these people or of one person, as a reader judged it. It is empty if nobody has, also when the words name the group: «Juan Perez su esclavo» names one and speaks of one person. What is said of one person is not said of the group. A phrase put under two groups has two rows. power: what the speaker is to those spoken of. favour: whether these words favour them, as two readers judged it (judgements). Both are empty if nobody has judged the phrase. The ideas are ours, the texts are chosen, and this is no count of anything.

Fields: `made_from`, `level`, `group_code`, `subject_ids`, `idea`, `word`, `words`, `stance`, `speaker`, `told_by`, `source_id`, `work_id`, `record_id`, `against`, `voice_es`, `voice_en`, `year`, `stands`, `carried_by_es`, `carried_by_en`, `who_id`, `shown_under`, `about`, `power`, `favour`, `stands_here`, `side_judged`.

### v_voices

Each voice of the network of words, with what is known of whoever speaks: one row for each. A voice that is a character takes the values of the character. rank_at_end and living_at_end are filled only if they change in the story. rank_words and living_words are the words that show it: if they are empty, the value rests on our summary. not_stated means that somebody looked and the text does not say. An empty value means that nobody has looked. level tells documents from literature: never add them. The voices were chosen, and this is no count of anything.

Fields: `voice_id`, `level`, `source_id`, `work_id`, `name_es`, `name_en`, `who_id`, `stands`, `year`, `sex`, `rank`, `rank_at_end`, `rank_words`, `living`, `living_at_end`, `living_words`, `treated`, `treated_covers`.

### v_characters_shown

How each character of a work is shown: sex, rank and living, and how the work treats them. Apart from that, how others and they themselves speak of them: the number of phrases that favour them or not. The two may disagree, and that is worth looking at. treated_covers says whether the work was read whole. The characters are nobody real, and the works were chosen: this is no count of anything.

Fields: `character_id`, `work_id`, `name`, `kind`, `sex`, `rank`, `rank_at_end`, `rank_words`, `living`, `living_at_end`, `living_words`, `treated`, `treated_covers`, `others_good`, `others_bad`, `others_mixed`, `others_neither`, `others_cannot_tell`, `self_good`, `self_bad`, `self_mixed`, `self_neither`, `self_cannot_tell`.

### v_life_stops

SAVED also as the table life_stops. The stops of every joined life in one order: who_id is the life (V-…) and person_id says which of its persons each stop belongs to. The rest as in v_stops. Each person keeps the order of its own stops: one without a date stays right after the stop it follows there. On one same day, what had already happened by then (..date) comes before what happened on it. A person without a life is only in v_stops.

Fields: `who_id`, `position`, `who_kind`, `order_from`, `meaning`, `was_there`, `stance`, `date_text`, `date_from`, `date_to`, `began_by`, `date_kind`, `date_said`, `sequence`, `duration`, `journey`, `place_words`, `place_text`, `place_id`, `place`, `place_type`, `lat`, `lon`, `radius_km`, `place_confidence`, `is_one_of_rival_places`, `meaning_assumed`, `event_id`, `place_claim_id`, `record_id`, `batch`, `claim_id`, `source_id`, `page`, `status`, `standing`, `modality`, `speaker`, `speaker_label`, `voice`, `stands`, `undermined`, `person_id`.

### v_life_route_steps

SAVED also as the table life_route_steps. The steps between the stops of a joined life, worked out as in v_route_steps. rests_on_join = 1 where the step goes from one person of the life to another: no source tells that stretch, it rests on our joining, so draw it differently.

Fields: `who_id`, `who_kind`, `track`, `from_position`, `to_position`, `from_place`, `to_place`, `from_place_id`, `to_place_id`, `from_lat`, `from_lon`, `to_lat`, `to_lon`, `from_meaning`, `to_meaning`, `from_date`, `to_date`, `from_date_from`, `from_date_to`, `to_date_from`, `to_date_to`, `how`, `draw`, `another_stop_may_fall_between`, `weakest_presence`, `lowest_place_confidence`, `meaning_assumed`, `same_record`, `from_person_id`, `to_person_id`, `rests_on_join`, `from_claim_id`, `to_claim_id`, `from_source_id`, `to_source_id`, `from_modality`, `to_modality`.

### persons

The people of actors: one row per person. It was a table until people and collectives were put together, and keeps its columns.

Only in the public copy: its fields are in `data/DICTIONARY.md`.

### collectives

The collectives of actors: a confraternity, a gang, a tribunal, "the women of the town". It was a table until people and collectives were put together, and keeps its columns: description_es and description_en are label and label_en.

Only in the public copy: its fields are in `data/DICTIONARY.md`.

### institutions

The collectives of actors that are described as an institution: a court, a council, a tribunal, a parish. It was a table, and keeps its columns. Whom it answered to, where it sat and what it could do are in institution_relations and institution_powers.

Only in the public copy: its fields are in `data/DICTIONARY.md`.

### institution_names

The names under which our records mention an institution: the rows of names that belong to a collective. It was a table, and keeps its columns.

Only in the public copy: its fields are in `data/DICTIONARY.md`.

### v_evidence_profile

What each claim rests on: one row for each claim and six questions, each with its own answer. source_access: how near the reader came to the document. transcription: whether its words are copied, and compared. relation: whether somebody judged that the words support it. statement: who says it and with what force (stated, reported, contested, our_inference, modern_author, force_not_noted). identity: whether the person is one record. coordinates: where its point on the map comes from. There is no single score, on purpose. It does not say whether the claim is right. Filter by standing = 1

Only in the public copy: its fields are in `data/DICTIONARY.md`.

## Codes

Every code has a label in English and in Spanish; the table `vocabulary` holds them all, and `groups` holds the names that sources apply to people.

### codes predicate

| Code | Spanish label | Note |
|---|---|---|
| `birth` | nacimiento |  |
| `baptism` | bautismo |  |
| `marriage` | matrimonio |  |
| `death` | defunción |  |
| `burial` | entierro |  |
| `age` | edad | A figure in value |
| `native_of` | natural de | Where the person is said to come from. It does not place them there on that day: the day it was said goes in date_said |
| `vecino_of` | vecino de | Holds the legal status of vecino (recognised householder) of a place |
| `resides_in` | reside en |  |
| `was_in` | estuvo en | The source places the person there |
| `occupation` | oficio | Trade or post. value: in our words; term: the word of the source, required |
| `marital_status` | estado civil |  |
| `group` | grupo | Somebody applies to the person one of the names in the list of groups. A charge is not a name: it goes in offences |
| `called` | llamado | Any other word that classes a person, also the unmarked ones: cristiano viejo, de sano juicio, natural del reino. term required, contrast and grounds if given |
| `charged_with` | acusado de | A charge with no known case: detail in offences. If the case is an event, use takes_part_in |
| `language` | lengua |  |
| `appearance` | aspecto |  |
| `dress` | traje |  |
| `signature` | firma | Signs, or what the source says about signing |
| `property` | bienes | Money, goods or work of the person; detail in money |
| `health` | salud |  |
| `sentence` | condena | A punishment, when the case itself is not an event; detail in penalties |
| `testimony` | declara |  |
| `custom` | costumbre |  |
| `condition` | situación | Household, housing, tax status, literacy or hunger; detail in codes |
| `sex` | sexo | On a person, only when a source discusses, disputes or changes it. On a collective, its make-up: male, female or mixed |
| `gender_reading` | lectura de género | Somebody (a party, a scholar or we) argues that being a woman or a man shaped what happened. Speaker and stance required; value gives the argument |
| `other` | otro | Free text; only if nothing else fits |
| `size` | tamaño | A figure somebody gives about an event or a collective; detail in measures. Speaker required |
| `nature_is` | es de tipo | What kind of collective it is, by whom; value is a code of collective_type |
| `occurred_on` | ocurrió en fecha | When an event happened, according to one source |
| `occurred_at` | ocurrió en lugar | A place of an event, according to one source; value says what the place is (place_role) |
| `reality_is` | realidad | Whether an event happened, was ordered, alleged…, according to one source; value is a code of reality |
| `started_by` | iniciado por | Who set a case or measure going; value is a code of starter, object the person or office if known |
| `threatens` | amenaza con | The punishment a law, an order or an edict announces for whoever breaks it; detail in penalties, with state threatened. On an event |
| `law_applied` | ley aplicada | Whether the ordinary law was applied, set aside or dispensed with, according to a speaker; value is a code of law_use |
| `at_stake` | en juego | What the parties stood to win or lose, in plain words |
| `proof` | prueba | Something examined as proof in a case. value: what it was, codes: its kind and its result, object: the person examined, speaker: who brought it |
| `father_of` | padre de | tie_kind says birth, adoptive, foster or step |
| `mother_of` | madre de | tie_kind says birth, adoptive, foster or step |
| `spouse_of` | cónyuge de |  |
| `partner_of` | pareja de |  |
| `betrothed_to` | prometido de |  |
| `sibling_of` | hermano de |  |
| `relative_of` | pariente de | value says which kinship: the subject is the value of the object |
| `godparent_of` | padrino de |  |
| `guardian_of` | tutor de |  |
| `master_of` | amo de | Owner of an enslaved person, or master of a servant. The owner can be a collective: a convent, an order |
| `employer_of` | patrón de | Pays the other for work. Can be a collective |
| `teacher_of` | maestro de |  |
| `business_partner_of` | socio de |  |
| `travels_with` | viaja con |  |
| `lives_with` | convive con | The source says that they lived together |
| `accuses` | acusa a | Either side can be a collective |
| `tied_to` | vinculado a | Any other tie; value says which, tie_kind its kind. Either side can be a collective |
| `possibly_same` | quizá el mismo | Two records, or two collectives, may be one; probability required |
| `takes_part_in` | participa en | value is the role. An office takes part as judge or enforcer through its collective |
| `member_of` | miembro de | Person in a collective. value: the role inside it, if any (captain, prior, secretary); term: the word of the source |
| `stays_in` | permanece en | Stay in an institution or a place of confinement |
| `part_of` | parte de | An event inside a larger one, or a collective inside another. Those in the part are already counted in the whole |
| `continues` | continúa | A collective that carries on another |
| `cause_of` | causa de | Somebody says that one led to the other. The next step of a case is follows |
| `follows` | sigue a | Comes after it in the same matter; nobody says that it was caused by it |
| `responds_to` | responde a |  |
| `carries_out` | ejecuta |  |
| `revokes` | revoca | value: whole, part, reduced, suspended or pardoned |
| `contradicts` | contradice |  |
| `cites` | cita |  |

### codes method

| Code | Spanish label | Note |
|---|---|---|
| `image` | imagen | Read in the image of the document |
| `blind_rereading` | relectura ciega | The report says that it was read twice, the second time without seeing the first. What the comparison gave is in passage_checks, if anybody recorded it |
| `htr` | HTR | Automatic reading of handwriting |
| `ocr` | OCR | Automatic reading of print |
| `catalogue` | catálogo | Known only from an archive catalogue entry |
| `index` | índice | Known only from an index |
| `study` | estudio | Taken from a modern study |
| `search` | búsqueda | Search result, not opened |

### codes source_type

| Code | Spanish label | Note |
|---|---|---|
| `case_file` | expediente |  |
| `register` | libro registro |  |
| `letter` | carta |  |
| `royal_order` | cédula |  |
| `parish_entry` | partida |  |
| `gazette` | gaceta |  |
| `press` | prensa |  |
| `early_print` | impreso antiguo |  |
| `book` | libro |  |
| `article` | artículo |  |
| `catalogue` | catálogo |  |
| `database` | base de datos |  |
| `novel` | novela | The book carries a novel, or several |
| `short_novel` | novela corta |  |
| `tale` | cuento o leyenda |  |
| `play` | teatro |  |
| `poem` | poema |  |
| `song` | canción |  |
| `sketch` | cuadro de costumbres |  |
| `essay` | ensayo |  |
| `own_report` | informe nuestro | A working report of this project. Not a source: the document behind it has not been identified |
| `other` | otro |  |

### codes source_role

| Code | Spanish label | Note |
|---|---|---|
| `of_the_time` | documento de la época | Made when things happened, by those who took part or by those who told them then: courts, parishes, offices, letters, newspapers |
| `literature` | literatura | It carries a novel, a play, a song or the like. What it tells may be invented |
| `study` | estudio moderno | Somebody later studies the past, or edits old documents |
| `finding_aid` | instrumento de búsqueda | A catalogue, an index or a database that leads to documents |
| `ours` | nuestro | A working report of this project |

### codes level

| Code | Spanish label | Note |
|---|---|---|
| `main` | principal | A main subject of the record: we follow this life or this event |
| `connected` | relacionado | Kin, neighbours and others we follow in part |
| `background` | contexto | Judges, officials, owners and others needed to understand the rest |

### codes modality

| Code | Spanish label | Note |
|---|---|---|
| `recorded` | consta | The source states it as a fact |
| `alleged` | alegado | A party says so |
| `charged` | imputado | An accusation |
| `ruled` | declarado | A judge or authority ruled it |
| `ordered` | ordenado | Ordered; it may not have happened |
| `deduced` | deducido | Deduced by us or by a scholar |
| `asked` | preguntado | A question put to a witness or a party. Nobody states it, so it is never counted |

### codes status

| Code | Spanish label | Note |
|---|---|---|
| `current` | vigente | Stands |
| `disputed` | en disputa | Rival versions stand |
| `provisional` | provisional | Needs another check |
| `superseded` | sustituido | It was so, and something later took its place: a sentence changed on appeal. Not an error. claim_links says by what |
| `overruled` | dicho y luego negado | It was truly said, and later withdrawn by whoever said it or declared false by an authority. The words are real; what they say is not sustained |
| `corrected` | corregido | OUR error: replaced by a better reading |
| `refuted` | refutado | OUR error: shown to be wrong. Kept so that it does not come back |

### codes undermined

| Code | Spanish label | Note |
|---|---|---|
| `rests_on_refuted` | se apoya en algo refutado | It cites a claim that has since been corrected, refuted or withdrawn |
| `event_refuted` | evento refutado | The event it belongs to has been refuted |
| `source_contested` | fuente cuestionada | Somebody says that the document is forged, altered or misdated |
| `joined_since` | unidos después | It was a doubt whether two records are one. They have been joined since, so there is no doubt left to count |

### codes made_by

| Code | Spanish label | Note |
|---|---|---|
| `reader` | lector | Written by whoever read the document |
| `builder` | programa | Taken by the builder from the block of an event or a collective |
| `decision` | decisión | Entered by a decision |

### codes speaker

| Code | Spanish label | Note |
|---|---|---|
| `self` | la propia persona | The subject of the claim speaks. On an event, whoever tells it |
| `family` | familia |  |
| `neighbour` | vecino |  |
| `rumour` | rumor |  |
| `complainant` | denunciante |  |
| `litigant` | parte | Say on whose side in on_behalf_of |
| `witness` | testigo | Name required, or not_named |
| `prosecutor` | fiscal |  |
| `judge` | juez |  |
| `inquisition` | Inquisición | Say which tribunal in speaker_id |
| `administration` | administración |  |
| `clergy` | clero |  |
| `physician` | médico |  |
| `master` | amo |  |
| `lawyer` | letrado | Say for whom in on_behalf_of |
| `clerk` | escribano | The clerk in their own words, not somebody else's statement |
| `press` | prensa |  |
| `scholar` | estudioso |  |
| `cataloguer` | catalogador |  |
| `researcher` | nosotros | This project |
| `not_recorded` | no consta | The report does not say who speaks |

### codes coercion

| Code | Spanish label | Note |
|---|---|---|
| `prisoner` | preso |  |
| `threat_of_torture` | amenaza de tormento |  |
| `torture` | tormento |  |
| `other` | otra |  |

### codes stance

| Code | Spanish label | Note |
|---|---|---|
| `affirms` | afirma | The speaker applies the name |
| `denies` | niega | The speaker rejects that the name applies. The opposite word, if given, goes in contrast. To reject only a trait tied to the name, or what should follow from it, is not this |
| `doubts` | duda |  |
| `disputes_grounds` | impugna el motivo | Does not discuss the name, or the charge, but rejects the reason given for it |
| `reports` | refiere | Repeats what others say |
| `ironic` | ironiza | Uses the name in mockery or irony, without applying it |
| `compares` | compara | Says that they live or look like others so called, not that they are |

### codes basis

| Code | Spanish label | Note |
|---|---|---|
| `written` | escrito | The source writes the tie |
| `inferred` | inferido | We infer it; probability required |
| `not_given` | sin decir | The reader did not say which |

### codes impact_basis

| Code | Spanish label | Note |
|---|---|---|
| `text` | texto |  |
| `documented_consequence` | consecuencia documentada |  |
| `inference` | inferencia |  |

### codes role

| Code | Spanish label | Note |
|---|---|---|
| `affected` | afectado |  |
| `victim` | víctima | A coded harm, or harm_not_stated, is required |
| `petitioner` | solicitante |  |
| `accused` | acusado |  |
| `convicted` | condenado |  |
| `complainant` | denunciante |  |
| `claimant` | demandante | Sues or claims in a civil suit |
| `defendant` | demandado | Is sued in a civil suit |
| `witness` | testigo |  |
| `summoned` | citado | Called by a court or an authority, and the document does not say in what capacity: «para la práctica de cierta diligencia». They may be a witness, a party, a relative or under suspicion, and nobody has said which |
| `judge` | juez | A person or an office |
| `enforcer` | ejecutor |  |
| `protector` | protector |  |
| `beneficiary` | beneficiario |  |
| `author` | autor |  |
| `signatory` | firmante | Party to a contract |
| `clerk` | escribano | Writes the statement down. The words are those of whoever speaks |
| `countersigner` | refrendador | Signs an order of the king, or of another authority, after them and because of their office (refrendar), so that it holds. Not the clerk who writes it down, and not a party to a contract |
| `mentioned` | mencionado |  |

### codes event_type

| Code | Spanish label | Note |
|---|---|---|
| `RULE` | norma | Pragmatic, general order, ordinance, statute |
| `MEASURE` | medida | Expulsion, levy, distribution, confiscation, registration |
| `PROSECUTION` | causa | Inquisitorial or criminal case, wanted notice, auto de fe |
| `LAWSUIT` | pleito | Suit over freedom, descent, goods, vecindad or honour |
| `GRACE` | gracia | Licence, safe-conduct, pardon, privilege: the legal form of the act. Whether it helped is in the impacts. Not a freedom: that is FREEDOM |
| `FREEDOM` | libertad | Somebody stops being enslaved or captive, or is said to: a court or a government declares them free, the owner frees them, or a ransom is paid. In what way is in the field freedom. The suit itself stays LAWSUIT, and a licence to beg for a ransom stays GRACE |
| `JURISDICTION` | competencia | Clash between jurisdictions |
| `OWN_ACTION` | acción propia | What people do for themselves, together or alone, that is not a lawsuit: flight, plea, concealment, revolt. Whether it was resistance is for whoever reads to argue |
| `VIOLENCE` | violencia | Assault, robbery, rape, abduction, lynching |
| `TRAFFICKING` | trata | Capture, sale, bequest and transfer of people. Ransom and manumission are FREEDOM |
| `CATASTROPHE` | catástrofe | Epidemic, earthquake, plague, famine, shipwreck: what falls on a place or on many at once |
| `DEATH_IN_CUSTODY` | muerte bajo custodia | One person or many die while an authority or an institution holds them or has them in its charge: prison, galleys, fortress, torture, workhouse, foundling home. It does not say whose fault it was: that is a claim, with its source. An execution stays PROSECUTION and a killing stays VIOLENCE |
| `DEATH` | muerte | Somebody dies outside custody, of illness, accident, hunger or by their own hand, and the death is what is told. A disaster for a whole place is CATASTROPHE |
| `RELIEF` | asistencia | Hospital, alms |
| `ASSOCIATION` | asociación | Confraternity, guild, company |
| `EXPEDITION` | expedición | Voyage, conquest, exploration |
| `EVERYDAY` | cotidiano | Work, trade, food, rite, business |

### codes freedom

| Code | Spanish label | Note |
|---|---|---|
| `recognised` | reconocida | A court, a government or another authority declares that somebody is free. It states a right, and is not a favour. In a lawsuit, how it ends as far as we know |
| `denied` | negada | A court or an owner refuses it. In a lawsuit, how it ends as far as we know |
| `some_not` | a unos sí y a otros no | The same decision frees some and not others, or says nothing of them |
| `given` | dada por quien los tenía | A letter, a will or the word of whoever held them |
| `on_condition` | con condición o para más tarde | After so many years of service, when somebody dies, or if a sum is paid. Nobody says here that the day came |
| `paid_for` | pagada | A price or a ransom is paid, by themselves, their kin, alms or anybody else |
| `by_law` | por ley | A rule frees everybody of a class |
| `not_said` | no se dice cómo | They come out free, and the source does not say how |

### codes reality

| Code | Spanish label | Note |
|---|---|---|
| `established` | constatado |  |
| `alleged` | alegado |  |
| `ordered` | ordenado | Ordered; it may not have been done |
| `attempted` | intentado |  |
| `disputed` | disputado |  |
| `absence` | ausencia | The source says that this was NOT there or did not happen ("there are no gitanos here"). Left out of counts and maps |
| `versions_differ` | las versiones difieren | Only in the summary of an event: its sources disagree. Read the claims reality_is |

### codes place_role

| Code | Spanish label | Note |
|---|---|---|
| `happened` | ocurrió allí |  |
| `decided` | se decidió allí | Seat of the authority that decided or issued it. It does not place the people there |
| `took_effect` | tuvo efecto allí |  |
| `published` | se publicó allí |  |
| `lived_there` | vivía allí | Home of the person concerned |
| `unknown` | sin saber | The report gives the place without saying what it is |

### codes presence

| Code | Spanish label | Note |
|---|---|---|
| `lived` | vivió allí |  |
| `present` | estuvo allí | The source places them there and says nothing about arriving or leaving |
| `arrived` | llegó allí |  |
| `left` | salió de allí |  |
| `passed_through` | pasó por allí |  |
| `bound_for` | iba hacia allí | Nobody says that they arrived |
| `sent_to` | enviado allí | By an order. Nobody says that they arrived |
| `sought_in` | buscado allí | An authority looked for them there. It does not place them there |
| `barred_from` | desterrado de allí | Forbidden to be there: the place of a banishment |
| `not_there` | no estaba allí | The source says that they were NOT there |

### codes date_kind

| Code | Spanish label | Note |
|---|---|---|
| `within` | en algún momento entre | At some point between the two dates |
| `duration` | de principio a fin | It lasted from the first to the last |
| `several_dates` | varias fechas | It happened more than once in that time |
| `scope_only` | solo el ámbito | The years a report covers. It dates nothing |
| `published` | publicación | Date of the document that gives the news, not of the fact |
| `unknown` | sin saber | A range whose meaning nobody recorded |

### codes calendar

| Code | Spanish label | Note |
|---|---|---|
| `julian` | juliano | Old calendar in a place or at a date where the new one was already used elsewhere |
| `year_from_christmas` | año de la Natividad | The year begins on 25 December |
| `year_from_incarnation` | año de la Encarnación | The year begins on 25 March |
| `year_from_easter` | año desde Pascua | The year begins at Easter, as in most of France until the 1560s |
| `gregorian` | gregoriano | The new calendar, said where it is not to be expected: "new style" |
| `spanish_era` | era hispánica | Counted from 38 BC: the year of the document is ours plus 38 |
| `islamic` | calendario islámico | Years of the Hegira |
| `hebrew` | calendario hebreo | Years from the Creation |
| `republican` | calendario republicano francés | France, 1793 to 1805 |
| `other` | otro | See date_as_written |

### codes date_basis

| Code | Spanish label | Note |
|---|---|---|
| `stated` | la dice el documento | The document gives the date of the fact |
| `from_the_paper` | es la del documento | The document tells the fact without a date, and we took the date of the document |
| `from_an_age` | sale de una edad | Worked out from an age or a number of years |
| `from_other_facts` | sale de otros hechos | Placed before or after something else that has a date |
| `from_a_study` | la da un estudio | A modern study gives it, and we have not seen on what grounds |

### codes time_of

| Code | Spanish label | Note |
|---|---|---|
| `historical` | del hecho | When the thing happened or was so |
| `documentary` | del documento | When it was said or written down |
| `research` | de la investigación | When we read it or corrected it |

### codes time_what

| Code | Spanish label | Note |
|---|---|---|
| `happened` | ocurrió | An event |
| `was_so` | era así | Something said of a person, a collective or an event |
| `born` | nació | Birth or baptism |
| `died` | murió | Death or burial |
| `name_used` | se usaba el nombre | The name of a place |
| `held` | estuvo en vigor | A tie of a place with a territory, a power, a court or a bishopric |
| `said` | se dijo |  |
| `written` | se escribió | A document, or a text inside it |
| `printed` | se imprimió | The edition of a work |
| `read` | se leyó | We, a document |
| `corrected` | se corrigió | We, an error of ours |

### codes time_precision

| Code | Spanish label | Note |
|---|---|---|
| `day` | día |  |
| `month` | mes |  |
| `year` | año |  |
| `range` | entre dos fechas |  |
| `open` | solo un límite | Before a date, or from a date on |
| `none` | sin fecha |  |

### codes place_name_kind

| Code | Spanish label | Note |
|---|---|---|
| `in_a_document` | como la escribe un documento |  |
| `official` | nombre oficial | The one that the authority used at that date |
| `local` | como la llaman allí | In the language of the place |
| `other_language` | en otra lengua |  |
| `former` | nombre antiguo | No longer in use |

### codes place_relation

| Code | Spanish label | Note |
|---|---|---|
| `part_of` | es parte de | Lies inside a larger territory: a village in a county, a county in a kingdom |
| `ruled_by` | bajo el dominio de | The crown, state or lord that ruled there |
| `court_district_of` | distrito de | The court whose district it was in |
| `diocese_of` | diócesis de | The bishopric it belonged to |
| `continues` | continúa a | The same community, on another site or under another name |
| `split_from` | se separó de |  |
| `same_as` | quizá el mismo que | Two entries of ours that may be one place |

### codes holds_at

| Code | Spanish label | Note |
|---|---|---|
| `yes` | sí | The date of the fact falls whole inside the time of the relation |
| `since` | desde entonces | It began before the fact, and nothing here says when it ended |
| `perhaps` | quizá | They overlap only in part, or one of the two has no sure limits |

### codes starter

| Code | Spanish label | Note |
|---|---|---|
| `self` | la propia persona |  |
| `kin` | parientes |  |
| `neighbour` | vecinos |  |
| `rival` | rival |  |
| `officer` | oficial |  |
| `higher_order` | orden superior |  |
| `routine` | rutina | visit, census, levy |
| `unknown` | sin saber |  |

### codes domain

| Code | Spanish label | Note |
|---|---|---|
| `liberty` | libertad |  |
| `life_body` | vida y cuerpo |  |
| `property` | bienes |  |
| `residence` | residencia |  |
| `occupation` | oficio |  |
| `worship` | culto |  |
| `family` | familia |  |
| `honour` | honor |  |
| `institutional_access` | acceso a instituciones |  |
| `customs` | modo de vida | How they may dress, speak, call themselves or live: an order to leave the dress of the egipcianos |

### codes direction

| Code | Spanish label | Note |
|---|---|---|
| `worsens` | agrava |  |
| `eases` | alivia |  |
| `maintains` | mantiene |  |
| `mixed` | mixta |  |
| `undetermined` | indeterminada |  |

### codes mechanism

| Code | Spanish label | Note |
|---|---|---|
| `prohibit` | prohibir | Forbids an act, a trade, a dress, a place |
| `punish` | castigar | A penalty laid down in a rule or a sentence. Violence without a sentence is attack; arrest before the sentence is confine, and torture to make somebody speak is attack |
| `separate` | separar | Keeps people of a group apart from the others who remain in the SAME place: quarter, seat, burial, fountain. Breaking up a family is remove_children or harm; an order to leave is relocate |
| `relocate` | trasladar | Makes them leave: expulsion, banishment, removal |
| `confine` | encerrar | Holds them inside: arrest, prison, hospital, house of refuge, quarantine |
| `settle` | asentar | Obliges them to live fixed in a place under the eye of an authority, or forbids them to leave it |
| `register` | registrar | Lists, counts or marks down people as a measure in itself: census, roll, list, inspection of papers |
| `tax` | gravar | Charges them a tribute, a duty or a contribution because of who they are. A fine is punish; goods seized are dispossess; money taken by threats is dispossess |
| `mark` | señalar | A visible sign imposed: badge, dress, sambenito, brand |
| `insult` | injuriar | Words that dishonour: an insult, a bad name, an argument about their kind. No measure behind them |
| `accuse` | acusar | Denounces, investigates or prosecutes: what falls on them is the suspicion, before any sentence |
| `attack` | agredir | Violence with no sentence behind it: blows, wounds, rape, killing. Also torture during a trial, whoever orders it: the harm torture on the claim of the person says so |
| `enslave` | esclavizar | Captures, sells, gives or keeps somebody as a slave |
| `dispossess` | despojar | Takes or keeps their goods, pay or house: seizure, embargo, extortion, robbery, unpaid wages. A fine or a confiscation ordered in a sentence is punish |
| `refuse` | denegar | Refuses or delays what was asked: a hearing, a licence, payment, freedom |
| `disaster` | catástrofe | Plague, drought, flood or fire: nobody decided it |
| `demand_proof` | exigir prueba | Must prove descent, freedom, trade, good conduct |
| `force_labour` | forzar trabajo | Makes them work without a free contract: galleys, mines, public works, service as a penalty or a levy |
| `remove_children` | quitar los hijos | Takes children from their parents: by order, by a sale, to be brought up by others |
| `split_family` | romper una familia | Parts a couple or a family by sale, captivity, prison or expulsion, when it is not only the children who are taken |
| `protect` | proteger | Forbids or stops a harm against them: safe-conduct, order not to molest them, punishment of whoever attacked them |
| `exempt` | eximir | Frees somebody from a rule, a tax, a charge or a punishment that would have fallen on them: licence, pardon, acquittal, commutation |
| `recognise` | reconocer | An authority declares that they have a right, a status or a neighbourhood, or that a name does not apply to them |
| `assist` | asistir | Gives help: food, shelter, money, care, ransom, legal help |
| `admit` | admitir | Lets them in where they were or could be kept out: a town, a guild, a brotherhood, an office, a convent |

### codes grounds

| Code | Spanish label | Note |
|---|---|---|
| `descent` | ascendencia | Parents, forebears, lineage |
| `blood` | sangre | Blood that is clean, stained or mixed, or that passes something on |
| `race` | raza o casta | The speaker says raza or casta, or tells of kinds of people told apart by nature. The word has meant different things: read it in the quotation, and never put today's meaning into it |
| `nation` | nación o país | The people or country that they are said to come from, also long ago, or being foreign |
| `birthplace` | nacimiento | The place where the person was born |
| `religion` | religión | Faith, baptism, rites |
| `culture` | cultura o costumbres | Customs, ceremonies, food, music, marriages: what they do in common |
| `language` | lengua |  |
| `dress` | traje |  |
| `way_of_life` | modo de vida | How they live: moving about, without a fixed home, without a master |
| `residence` | residencia | Where they live or are allowed to live |
| `occupation` | oficio | The trade, or having none |
| `conduct` | conducta | Things that they are said to do |
| `character` | carácter | A nature, vice or virtue that is laid to all of them |
| `colour` | color |  |
| `body` | cuerpo |  |
| `illness` | enfermedad |  |
| `sex` | sexo | A speaker gives being a woman or a man as the reason, in words of the text |
| `age` | edad |  |
| `poverty` | pobreza |  |
| `widowhood_or_marriage` | viudez o matrimonio |  |
| `legal_status` | condición legal | Enslaved, freed, free, resident, subject |
| `allegiance` | lealtad | Being loyal or a rebel, an enemy or a subject; taken in a just war or not |
| `company` | compañía | Whom they live or travel with |
| `endogamy` | matrimonio entre ellos | They marry or mix only among themselves, or are kept apart from the rest |
| `upbringing` | crianza | Who brought them up, whatever their birth |
| `contact` | contacto | Touching or being near one of the group is said to make somebody one |
| `divine_curse` | maldición divina | God is said to have cursed or marked them |
| `reputation` | fama | What people say or hold them to be |
| `document` | documento |  |
| `honour` | honra |  |
| `capture` | captura | Taken in war, at sea or in a raid: "de buena guerra". What makes somebody a slave or a captive for this speaker |
| `sale` | compra, venta o herencia | Bought, sold, given or inherited. What makes somebody a slave for this speaker |
| `other` | otra cosa | None of these. The note says what |

### codes basis_reading

| Code | Spanish label | Note |
|---|---|---|
| `said` | dicho | The words say, carry in the name or let a reader see on what basis. Its rows are in group_bases |
| `silent` | callado | The words were read for this, and they use the name without a word of why. It is an answer, not a gap |
| `unclear` | dudoso | Something in the words may be a basis, and it cannot be told. The note says what |

### codes words_seen

| Code | Spanish label | Note |
|---|---|---|
| `all_we_hold` | todo lo que tenemos | Every word that the database holds of that passage. The document itself may say more |
| `around_the_name` | alrededor del nombre | Only the lines around the name. The rest of the passage may say it |
| `whole_document` | todo el documento | The whole document was read for this |

### codes basis_told

| Code | Spanish label | Note |
|---|---|---|
| `stated` | dicho | The words say that this is what makes them so, or how they are known |
| `in_the_name` | en el nombre | The name itself says it: "cristiano nuevo", "de color negro". "Gitano" or "morisco" does not say one |
| `inferred` | deducido | A reader sees it in what the words tell. The words do not say it |

### codes consequence_stance

| Code | Spanish label | Note |
|---|---|---|
| `asserted` | afirmada | The speaker says that it follows, or orders it because of the name |
| `contested` | discutida | The speaker says that it does not follow, or must not |
| `undone` | deshecha | A later act takes it back. undoes says which |

### codes basis_use

| Code | Spanish label | Note |
|---|---|---|
| `defines` | define | This makes somebody one of the group |
| `sign` | señal | By this they are recognised |
| `proof` | prueba | Brought to show that somebody is one of them |
| `against` | en contra | Brought to show that somebody is NOT one of them: born in these kingdoms, so not a gitano |
| `supposed` | solo supuesto | Granted only for the sake of argument: "even if he were one". Never an admission |
| `rejected` | rechazado | The speaker says that this does NOT make somebody one of the group |

### codes response

| Code | Spanish label | Note |
|---|---|---|
| `granted` | concedida |  |
| `denied` | denegada |  |
| `partial` | parcial |  |
| `referred` | remitida |  |
| `no_known_answer` | sin respuesta conocida |  |

### codes revocation

| Code | Spanish label | Note |
|---|---|---|
| `whole` | entera |  |
| `part` | en parte |  |
| `reduced` | rebajada |  |
| `suspended` | suspendida |  |
| `pardoned` | perdonada |  |

### codes scope

| Code | Spanish label | Note |
|---|---|---|
| `person` | persona |  |
| `family` | familia |  |
| `locality` | localidad |  |
| `region` | región |  |
| `kingdom` | reino |  |
| `monarchy` | monarquía |  |

### codes correction_cause

| Code | Spanish label | Note |
|---|---|---|
| `misreading` | error de lectura |  |
| `wrong_inference` | error de inferencia |  |
| `omitted_context` | contexto omitido |  |
| `already_published` | ya publicado |  |
| `identity` | identidad |  |
| `catalogue` | catálogo |  |
| `entry` | error al introducir | A slip in entering what the report says |
| `better_code` | clase más exacta | The old value was the nearest that the list had. The list has a more exact one now |

### codes sex

| Code | Spanish label | Note |
|---|---|---|
| `male` | hombre |  |
| `female` | mujer |  |
| `hermaphrodite` | hermafrodita | The word of the source |
| `other_stated` | otro, dicho | Anything else a source says; term required |
| `mixed` | mixto | Only on collectives |
| `disputed` | en disputa | Only in the summary of a person: sources disagree or say that it changed. Read the claims with predicate sex |

### codes money_kind

| Code | Spanish label | Note |
|---|---|---|
| `wage` | salario | pay for work, by time or by task |
| `ration` | ración | food or upkeep supplied |
| `rent` | arriendo | rent of a house, land or right |
| `annuity` | pensión o rédito | what a censo, censal, pension or royal grant yields; use per: year |
| `annuity_capital` | capital de un censo | the principal of a censo or censal |
| `loan` | préstamo o deuda | any other debt or credit |
| `dowry` | dote | dowry or arras brought, received or claimed |
| `inheritance` | herencia |  |
| `alms` | limosna | charity, gift or legacy |
| `price` | precio | a thing bought (out) or sold (in) |
| `tax` | impuesto | quota or levy, paid or assessed |
| `fine` | multa | money penalty |
| `costs` | costas | of a case or of prison |
| `settlement` | indemnización | damages, compensation or support, claimed, agreed or ordered |
| `seizure` | confiscación | confiscated or embargoed |
| `trade` | comercio | goods imported, bought or sold in bulk, with quantity or value |
| `loss` | pérdida | stolen, burnt or destroyed |
| `estate` | patrimonio | total worth, as valued or declared |
| `holding` | posesión | one thing, house, herd or plot held |
| `expense` | gasto | other spending |
| `price_of_person` | precio de la persona | price or valuation of an enslaved subject; never their wealth |
| `freedom_price` | precio de la libertad | manumission, ransom, or a payment to be released. paid_by says who paid |
| `other` | otro |  |

### codes payer

| Code | Spanish label | Note |
|---|---|---|
| `self` | la propia persona |  |
| `kin` | parientes |  |
| `owner` | amo |  |
| `crown` | Corona |  |
| `institution` | institución |  |
| `other` | otro |  |
| `not_stated` | no consta |  |

### codes money_direction

| Code | Spanish label | Note |
|---|---|---|
| `in` | recibe | the subject receives, holds or is owed |
| `out` | paga | the subject pays, owes or loses |

### codes money_system

| Code | Spanish label | Note |
|---|---|---|
| `CAS` | Castilla | Castile, money of account in maravedís |
| `CAS.PLATA` | Castilla, plata | Castilian silver |
| `CAS.VELLON` | Castilla, vellón | Castilian vellón |
| `MALL` | Mallorca |  |
| `BCN` | Barcelona |  |
| `VAL` | Valencia |  |
| `JAQ` | Aragón (jaquesa) |  |
| `NAP` | Nápoles |  |
| `SIC` | Sicilia |  |
| `SAR` | Cerdeña |  |
| `NAV` | Navarra |  |
| `POR` | Portugal |  |
| `PESO` | Indias (pesos) |  |
| `TOURNOIS` | Francia, tornesa | France, livres tournois: 1 livre = 20 sous = 240 deniers |
| `PARISIS` | Francia, parisina | France, livres parisis: 1 livre = 20 sous = 240 deniers |
| `FRANC` | Francia, francos | France since 1795: 1 franc = 100 centimes |

### codes per

| Code | Spanish label | Note |
|---|---|---|
| `day` | día |  |
| `week` | semana |  |
| `month` | mes |  |
| `year` | año |  |
| `life` | vida |  |
| `unit` | unidad |  |
| `not_stated` | no consta | The words speak of a rate and the report does not say which |

### codes payment

| Code | Spanish label | Note |
|---|---|---|
| `claimed` | reclamado | asked for, not agreed or ordered |
| `threatened` | con amenaza de | due only if an order is disobeyed |
| `ordered` | ordenado | a judge or authority ordered it |
| `promised` | prometido |  |
| `owed` | debido |  |
| `part_paid` | pagado en parte |  |
| `paid` | pagado |  |
| `forgiven` | perdonado |  |

### codes asset

| Code | Spanish label | Note |
|---|---|---|
| `annuities` | censos |  |
| `houses` | casas |  |
| `land` | tierras |  |
| `credits` | créditos |  |
| `goods` | mercancías |  |
| `cash_jewels` | dinero y joyas |  |
| `clothing_household` | ropa y ajuar |  |
| `tools` | herramientas |  |
| `livestock` | ganado |  |
| `enslaved_person` | persona esclavizada |  |
| `other` | otros |  |

### codes aspect

| Code | Spanish label | Note |
|---|---|---|
| `population` | población | how many belong to a group or place at that date. Only on a collective, never on an event |
| `affected` | afectados | touched by it, and the speaker does not say how. Use a more exact code when you can |
| `present` | presentes | took part, attended, worked or travelled together: crew, band, public |
| `tried` | procesados |  |
| `convicted` | condenados |  |
| `sentenced_to_death` | condenados a muerte | handed over to be executed, in person or in effigy |
| `executed` | ejecutados | killed by sentence |
| `effigy` | quemados en estatua | absent or dead when burnt |
| `reconciled` | reconciliados |  |
| `died` | muertos | deaths other than by sentence, or not specified |
| `injured` | heridos |  |
| `expelled` | expulsados | made to leave |
| `imprisoned` | presos |  |
| `captured` | cautivados |  |
| `enslaved` | esclavizados |  |
| `sold` | vendidos |  |
| `fined` | multados |  |
| `dispossessed` | despojados | lost goods or home |
| `fled` | huidos |  |
| `evaded` | eludieron | the measure should have reached them and did not |
| `returned` | volvieron |  |
| `exempted` | exceptuados |  |
| `helped` | socorridos |  |
| `destroyed` | destruido | buildings, goods or places lost |
| `territory` | territorio | how many places, or how far |
| `duration` | duración | how long |
| `repetition` | repetición | how many times it happened, as said by somebody; never our count of records |
| `other` | otro | words required |

### codes measure_unit

| Code | Spanish label | Note |
|---|---|---|
| `person` | persona |  |
| `household` | casa o vecino | vecino, fuego, hogar: people under one roof or one tax entry. Never converted to persons |
| `family` | familia | as the source says; not the same as a household |
| `house` | edificio | a building |
| `case` | causa | a file or trial; one person can have several |
| `group` | grupo | gang, confraternity, community |
| `place` | lugar | town, village, jurisdiction |
| `authority` | autoridad | court or official who receives an order |
| `animal` | animal |  |
| `league` | legua |  |
| `day` | día |  |
| `week` | semana |  |
| `month` | mes |  |
| `year` | año |  |
| `occurrence` | vez |  |
| `thing` | cosa | anything else counted; words required |

### codes figure_origin

| Code | Spanish label | Note |
|---|---|---|
| `stated` | dicho | the speaker gives the figure, true or not |
| `calculated` | calculado | obtained by adding or dividing other figures or a full list; formula required |
| `estimated` | estimado | a judgement by a scholar or by us; formula says on what |

### codes code

| Code | Spanish label | Note |
|---|---|---|
| `household.head` | cabeza de casa |  |
| `household.dependant` | dependiente de la casa | for example hija de familia |
| `household.in_masters_house` | en casa del amo |  |
| `household.alone` | vive sola o solo |  |
| `household.institution` | en una institución |  |
| `household.size` | tamaño de la casa | with a figure: household.size:4 |
| `housing.owned` | casa propia |  |
| `housing.rented` | casa alquilada |  |
| `housing.lent` | casa cedida |  |
| `housing.seized` | casa confiscada |  |
| `housing.precarious` | vivienda precaria | cave, hut, outdoors |
| `housing.none` | sin domicilio fijo |  |
| `status.taxpayer` | contribuyente |  |
| `status.exempt` | exento |  |
| `status.pechero` | pechero |  |
| `status.vecino` | vecino |  |
| `status.not_vecino` | sin vecindad |  |
| `status.declared_poor` | declarado pobre |  |
| `literacy.reads` | lee |  |
| `literacy.cannot_read` | no sabe leer |  |
| `literacy.writes` | escribe |  |
| `literacy.cannot_write` | no sabe escribir | also when the document says "no firma por no saber" |
| `literacy.signs` | firma |  |
| `literacy.does_not_sign` | no firma | does not mean cannot write |
| `living.hunger` | pasa hambre | said to go hungry |
| `consent.against_will` | contra su voluntad | a speaker says so |
| `consent.deceived` | con engaño | promise or deceit |
| `consent.consents` | consiente | a speaker says so |
| `consent.withdraws` | retira su consentimiento |  |
| `consent.not_heard` | no fue oída | asked for, or absent, in the file |
| `proof.witnesses` | testigos |  |
| `proof.paper` | papel o título |  |
| `proof.parish_entry` | partida parroquial |  |
| `proof.questioning` | interrogatorio | how the person answered |
| `proof.confession` | confesión |  |
| `proof.torture` | tormento |  |
| `proof.physician` | médico |  |
| `proof.body` | examen del cuerpo |  |
| `proof.reputation` | fama pública |  |
| `proof.objects` | objetos |  |
| `proof.none` | sin prueba | the document says that none was brought |
| `proof_result.accepted` | prueba admitida |  |
| `proof_result.rejected` | prueba rechazada |  |
| `proof_result.divided` | prueba dividida |  |
| `proof_result.not_known` | resultado sin saber |  |

### codes offence

| Code | Spanish label | Note |
|---|---|---|
| `theft` | hurto | taking goods |
| `robbery` | robo | the source says robo, or describes force or threat; keep its word in words |
| `highway_robbery` | salteamiento | on the road or in open country |
| `smuggling` | contrabando |  |
| `fraud_forgery` | estafa o falsedad | coin, papers, identity, deceit over goods |
| `unlicensed_practice` | ejercicio sin licencia | trade, healing or begging without licence |
| `vagrancy` | vagancia | as an offence |
| `escape` | fuga | escape, or broken banishment |
| `harbouring` | encubrimiento | hiding people or goods |
| `disobedience` | desacato | resisting authority |
| `rebellion` | rebelión |  |
| `desertion` | deserción | includes evading the levy |
| `abuse_of_office` | abuso de autoridad | by a judge, constable, official or priest |
| `negligent_custody` | negligencia en la custodia | a gaoler or guard who lets somebody go |
| `weapons_gambling` | armas o juego |  |
| `homicide` | homicidio |  |
| `wounding` | heridas |  |
| `insult_threat` | injuria o amenaza |  |
| `ill_treatment` | malos tratos | of spouse, child, servant or enslaved person |
| `abduction` | rapto |  |
| `sexual_force` | fuerza sexual | sexual act or attempt said to be by force |
| `sexual_touching` | tocamientos | touching short of a sexual act; whether it was wanted is in consent codes |
| `estupro` | estupro | the word of the source; it did not always mean force |
| `abortion` | aborto |  |
| `infanticide` | infanticidio |  |
| `sodomy` | pecado nefando | the word covered several acts |
| `bigamy` | bigamia |  |
| `concubinage` | amancebamiento |  |
| `adultery` | adulterio |  |
| `procuring` | alcahuetería |  |
| `prostitution` | prostitución | only when itself prosecuted |
| `cross_dressing` | traje del otro sexo | only when itself prosecuted |
| `solicitation` | solicitación | by a confessor |
| `sorcery` | hechicería | doing something by magic; includes superstitious cures |
| `witchcraft` | brujería | the source says bruja or brujería, or describes gatherings of witches. A pact alone is sorcery |
| `false_sanctity` | santidad puesta en duda | visions or holiness that the court calls feigned or deluded: ilusas, alumbrados |
| `judaizing` | judaizar |  |
| `secret_islam` | islam oculto |  |
| `protestantism` | protestantismo |  |
| `propositions` | proposiciones |  |
| `blasphemy` | blasfemia |  |
| `heresy_other` | otra herejía |  |
| `other` | otro | words required |
| `not_stated` | no dicho | the document gives none |

### codes degree

| Code | Spanish label | Note |
|---|---|---|
| `author` | autor |  |
| `accomplice` | cómplice |  |
| `harbourer` | encubridor |  |
| `attempt` | tentativa |  |

### codes outcome

| Code | Spanish label | Note |
|---|---|---|
| `convicted` | condenado |  |
| `acquitted` | absuelto | Fully: absuelto y dado por libre |
| `acquitted_of_instance` | absuelto de la instancia | Released for now for lack of proof: the case can be opened again. It is not a full acquittal |
| `dismissed` | sobreseído | the case is dropped or closed without judgement |
| `suspended` | suspendido |  |
| `warned` | apercibido |  |
| `reconciled` | reconciliado |  |
| `not_final` | no firme | awaits confirmation, consultation or appeal |
| `pardoned` | perdonado |  |
| `commuted` | conmutado |  |
| `revoked` | revocado |  |
| `judged_absent` | en rebeldía | judged or sought while absent |
| `escaped` | fugado |  |
| `died_during_case` | muere durante la causa |  |
| `bailed` | en libertad con fianza |  |
| `pardon_offered` | perdón ofrecido | offered, not known to be granted |
| `sentence_not_seen` | sentencia no vista | a sentence is mentioned but we have not read it |
| `claim_won` | gana la reclamación | for the party who sued or asked |
| `claim_lost` | pierde la reclamación | for the party who sued or asked |
| `won_as_defendant` | gana como demandado |  |
| `lost_as_defendant` | pierde como demandado | a civil suit; it is not a conviction |
| `settled` | concierto | settlement or bond between the parties |
| `complaint_withdrawn` | apartamiento de la querella | does not prove consent, nor that nothing happened |
| `no_known_end` | sin final conocido | the reader reached the end of the file and found none |

### codes penalty

| Code | Spanish label | Note |
|---|---|---|
| `death` | muerte | in person |
| `effigy` | estatua o huesos | burnt or handed over in effigy, or the bones: the person was absent or already dead |
| `flogging` | azotes | amount: 200 lash |
| `galleys` | galeras |  |
| `forced_labour` | presidio, minas u obras |  |
| `military_service` | servicio de armas |  |
| `banishment` | destierro | amount: 4 year; words say from where |
| `expulsion` | expulsión del reino |  |
| `prison` | cárcel |  |
| `reclusion` | reclusión en convento, hospital o casa |  |
| `house_arrest` | la casa o el lugar por cárcel |  |
| `irons` | grillos o cadenas |  |
| `public_shame` | vergüenza pública | gag, stocks, parade |
| `sambenito` | sambenito o hábito |  |
| `abjuration` | abjuración |  |
| `spiritual_penance` | penitencia espiritual | prayers, fasts, instruction |
| `fine` | multa | amount in money: 2000 maravedi |
| `costs` | costas |  |
| `confiscation` | confiscación de bienes |  |
| `loss_of_office` | pérdida de oficio | office, trade or licence |
| `sale_as_slave` | venta como esclavo |  |
| `separation` | separación de la pareja |  |
| `reprimand` | reprensión |  |
| `other` | otra | words required |
| `not_stated` | no dicha | the document mentions a punishment without saying which |

### codes penalty_unit

| Code | Spanish label | Note |
|---|---|---|
| `lash` | azote |  |
| `day` | día |  |
| `month` | mes |  |
| `year` | año |  |
| `life` | de por vida |  |
| `league` | legua |  |
| `maravedi` | maravedí |  |
| `ducado` | ducado |  |
| `real` | real |  |
| `libra` | libra |  |
| `sueldo` | sueldo |  |
| `escudo` | escudo |  |
| `peso` | peso |  |
| `peseta` | peseta |  |

### codes penalty_state

| Code | Spanish label | Note |
|---|---|---|
| `ordered` | dictada | the sentence says so; nothing more is known |
| `conditional` | condicional | ordered only if something is so, or happens: the condition goes in "condition" |
| `threatened` | amenazada | what a law, an order or an edict announces for whoever breaks it. Nobody has been punished |
| `confirmed` | confirmada |  |
| `changed` | cambiada | raised, lowered or replaced later: the later one is another claim |
| `carried_out` | ejecutada |  |
| `not_carried_out` | no ejecutada |  |
| `unknown` | sin saber |  |

### codes harm

| Code | Spanish label | Note |
|---|---|---|
| `sexual_force` | fuerza sexual |  |
| `sexual_attempt` | intento de fuerza |  |
| `sexual_deceit` | engaño o promesa |  |
| `forced_prostitution` | prostitución forzada | only when a speaker says that somebody was made to sell sex |
| `sexual_other` | otro daño sexual | touching, inspection |
| `ill_treatment` | malos tratos | by spouse, kin or master |
| `blows` | golpes o heridas |  |
| `killing` | muerte |  |
| `confinement` | encierro |  |
| `abduction` | rapto |  |
| `insult` | injuria | insult or dishonour |
| `threat` | amenaza |  |
| `dispossession` | despojo |  |
| `family_separation` | separación de la familia |  |
| `exclusion` | exclusión | refused entry, burial, office or company |
| `enslavement` | esclavización | captured, sold, given or kept as a slave |
| `forced_labour` | trabajo forzado | made to work without a free contract: galleys, mines, a levy |
| `expulsion` | expulsión | made to leave a house, a town or a land |
| `torture` | tormento | by a court or by anyone, to make somebody speak |
| `poisoning` | envenenamiento |  |
| `failed_cure` | mala cura | death or injury that a speaker blames on a cure |
| `calamity` | calamidad | death or loss that nobody decided: plague, hunger, illness, flood, earthquake, shipwreck |
| `harm_not_stated` | daño no dicho | the document calls the person a victim without saying of what |
| `harm_not_coded` | daño sin codificar | OUR gap: the document says what the harm was, or may say it, and nobody has coded it yet |

### codes tie_kind

| Code | Spanish label | Note |
|---|---|---|
| `friendship` | amistad |  |
| `kin` | parentesco | only between a person and a group of relatives who are not entered one by one: "their seven children" |
| `love` | amor | affection or sex outside partner_of |
| `complicity` | complicidad | acting together, as alleged |
| `enmity` | enemistad |  |
| `credit` | crédito |  |
| `defence` | defensa | lawyer, surety, protector |
| `confinement` | encierro | only if the source describes dealings between the two |
| `work` | trabajo |  |
| `care` | cuidado |  |
| `neighbourhood` | vecindad |  |
| `other` | otro |  |
| `birth` | por nacimiento | father_of, mother_of: only when the source leaves no doubt |
| `adoptive` | adoptivo | father_of, mother_of |
| `foster` | de crianza | father_of, mother_of |
| `step` | padrastro o madrastra | father_of, mother_of |

### codes stay

| Code | Spanish label | Note |
|---|---|---|
| `professed` | profesa |  |
| `vowed` | con voto | beata, emparedada |
| `sheltered` | recogido |  |
| `sent_there` | enviado por otro | confined there by someone else |
| `deposited` | en depósito | placed by a judge in a house while a matter is settled |
| `prisoner` | preso |  |
| `patient` | enfermo |  |
| `forced` | forzado | galley or forced labour |
| `works_there` | trabaja allí |  |
| `lives_there` | vive allí |  |

### codes actor_kind

| Code | Spanish label | Note |
|---|---|---|
| `person` | persona | One human being |
| `collective` | colectivo | More than one, or a body: form says which |

### codes actor_form

| Code | Spanish label | Note |
|---|---|---|
| `person` | persona | One human being |
| `people_together` | personas nombradas juntas | People whom a document names, counts or only mentions together, with their names or without them. No body, and no name of its own |
| `lasting_group` | grupo que dura | People with something in common that lasts: a community, a family, a household with its servants, slaves and lodgers, a trade, a crew, a gang. It has nothing to do with the names in groups |
| `site` | sitio con su gente | A place, with whoever was kept, lived or worked there: a galley, a brothel, an enclosure, a private house. Without officers of its own: with them it is an institution. When only the building is meant, it is a place and no collective |
| `institution` | institución | A body with offices or rules that outlives its members: a court, a council, a convent, a hospital, a prison, a confraternity |
| `not_sorted` | sin clasificar | A collective whose type is "other", or not said |

### codes collective_type

| Code | Spanish label | Note |
|---|---|---|
| `confraternity` | cofradía |  |
| `town_council` | concejo |  |
| `trade` | oficio |  |
| `institution` | institución |  |
| `office` | autoridad u oficina | a tribunal, court, council or magistrate's office that decides |
| `leper_house` | leprosería |  |
| `religious_order` | orden religiosa |  |
| `board` | junta |  |
| `brotherhood` | hermandad |  |
| `family` | familia |  |
| `convent` | convento |  |
| `aljama` | aljama |  |
| `brothel` | mancebía |  |
| `enclosure` | emparedamiento |  |
| `refuge` | recogimiento | house for women sheltered or confined |
| `hospital` | hospital |  |
| `prison` | cárcel |  |
| `galley` | galera | a ship; the women's prison called Galera is a prison |
| `private_place` | casa o posada como encierro | an inn, a house, a locked room |
| `gang` | cuadrilla | only if the source says cuadrilla, gavilla or banda |
| `work_crew` | cuadrilla de trabajo |  |
| `household` | casa |  |
| `community` | comunidad | people of one place or name, as the source groups them |
| `people_named_together` | personas contadas o nombradas juntas | several people whom the document counts or names together, and whom nothing more joins |
| `other` | otro |  |

### codes evidence

| Code | Spanish label | Note |
|---|---|---|
| `transcribed` | transcrito | Words of the document are in passages, and they say this |
| `described` | descrito por otros | Rests on words of a cataloguer or scholar, not of the document itself |
| `passage_not_judged` | hay texto, sin comprobar | Words of the document stand beside the claim, but nobody has checked that they say it |
| `quote_unverified` | cita sin confirmar | A quotation was offered but could not be confirmed |
| `no_transcription_yet` | sin transcripción aún | Read, but the report only paraphrases it |
| `inferred` | inferido | No document says it: we deduce it |

### codes sample_how

| Code | Spanish label | Note |
|---|---|---|
| `drawn` | la sacó el sorteo | The file that the lot took is the one that is read |
| `stand_in` | la sustituye otro igual | The file drawn cannot be read. The next one of the same classes that can stands in for it |
| `stand_in_near` | la sustituye otro parecido | There was none of the same classes, so the nearest was taken, by the rule of the sample |
| `empty` | sin leer | Nothing can stand in for it. The place is counted all the same, and what it holds is not known |

### codes chosen_by

| Code | Spanish label | Note |
|---|---|---|
| `word` | por palabras | What the searched words brought up. It finds only what we name |
| `sequence` | por orden | One after another, whatever they hold: the images of a box, the issues of a year |
| `random` | al azar | Drawn by lot. The only kind that can say how common something was |
| `reference` | por una cita | Because another document, a study or a catalogue pointed there |
| `not_known` | no se sabe | Nobody noted how they were chosen |

### codes extent_copied

| Code | Spanish label | Note |
|---|---|---|
| `whole` | entero | The whole document was copied |
| `extract` | extracto | Some passages were copied, word for word. not_copied says what is missing |
| `summary` | resumen | Nothing was copied word for word: what we keep is in our own words. not_copied says what was left out |
| `nothing` | nada | It was read, and nothing of it was kept |

### codes rule_given

| Code | Spanish label | Note |
|---|---|---|
| `copied` | copiada | The document that invokes it copies it, whole or in part |
| `summarised` | resumida | It says in its own words what the rule orders |
| `named_only` | solo nombrada | It names the rule and does not say what it orders |

### codes rule_read

| Code | Spanish label | Note |
|---|---|---|
| `read` | leída | We have read the rule itself, in another document or in an edition |
| `not_read` | no leída | We know it only through whoever invokes it |
| `not_found` | buscada y no hallada | We looked for the rule itself and did not find it |

### codes search_status

| Code | Spanish label | Note |
|---|---|---|
| `searched_found` | buscado y hallado |  |
| `searched_not_found` | buscado y no hallado |  |
| `partial` | parcial | Only part of what exists was searched |
| `not_searched` | sin buscar |  |
| `inaccessible` | inaccesible |  |
| `lost` | perdido | The documents no longer exist |
| `not_recordable` | no registrable | Sources of this kind could not have recorded it |

### codes access

| Code | Spanish label | Note |
|---|---|---|
| `image` | imagen | We read the image of at least part of it |
| `text` | texto | We read an automatic transcription or OCR |
| `through_study` | a través de un estudio | We know it from an edition or study |
| `catalogue_only` | solo por catálogo | We know only its entry in a catalogue or index |

### codes reuse

| Code | Spanish label | Note |
|---|---|---|
| `free` | libre |  |
| `with_credit` | con mención | the credit line goes with it |
| `link_only` | solo enlace | cite and link, do not copy the words |
| `unknown` | sin saber | nobody has checked. The public copy keeps the words we read ourselves in the old document and leaves out those taken from an edition or a study |

### codes words_by

| Code | Spanish label | Note |
|---|---|---|
| `document` | documento |  |
| `archive_staff` | personal del archivo | The entry of the catalogue or index, not the document |
| `scholar` | estudioso |  |
| `unclear` | sin aclarar | Read in a study that may be quoting a document or speaking for itself |

### codes decided_how

| Code | Spanish label | Note |
|---|---|---|
| `rule` | regla | A program worked it out from the way of reading and the kind of source |
| `reader` | lector | A reader looked and decided |

### codes read_from

| Code | Spanish label | Note |
|---|---|---|
| `image` | imagen |  |
| `ocr` | OCR | Automatic reading of print |
| `htr` | HTR | Automatic reading of handwriting |
| `edition_or_study` | edición o estudio |  |
| `catalogue` | catálogo |  |
| `index` | índice |  |
| `search_result` | resultado de búsqueda |  |

### codes reader

| Code | Spanish label | Note |
|---|---|---|
| `ai_model` | modelo de IA | A Claude model looking at the image |
| `person` | persona |  |
| `ocr_software` | programa de OCR |  |
| `archive_software` | programa del archivo |  |
| `archive_staff` | personal del archivo |  |

### codes transcription_rule

| Code | Spanish label | Note |
|---|---|---|
| `as_written` | tal como está escrito |  |
| `normalised` | normalizado | accents, punctuation or abbreviations changed without a mark; if marked, it is as_written |
| `ocr_raw` | OCR sin corregir |  |
| `ocr_corrected` | OCR corregido |  |
| `gap_unread` | hueco sin leer | [...] stands for words we could not read |
| `gap_damaged` | hueco por daño | [...] stands for a hole or a stain |
| `gap_skipped` | hueco omitido | [...] stands for legible words left out |
| `gap_not_explained` | hueco sin explicar | [...] is there and the reader did not say why |
| `not_stated` | no consta | The reader did not say how the words were copied |

### codes position

| Code | Spanish label | Note |
|---|---|---|
| `body` | cuerpo |  |
| `margin` | margen |  |
| `between_lines` | entre líneas |  |
| `crossed_out` | tachado |  |
| `heading` | encabezamiento |  |
| `cover` | cubierta |  |
| `table_row` | fila de tabla |  |

### codes check_result

| Code | Spanish label | Note |
|---|---|---|
| `agrees` | coincide |  |
| `differs` | difiere | differing_words required |

### codes relation

| Code | Spanish label | Note |
|---|---|---|
| `supports` | apoya | The words say what the claim says: a reader judged it, or the words of the claim stand in them |
| `not_judged` | sin comprobar | The words come from the same place in the document. Nobody has checked that they say what the claim says |
| `contradicts` | contradice |  |

### codes support_gap

| Code | Spanish label | Note |
|---|---|---|
| `own_deduction` | deducción nuestra | No document says it. We deduce it: it is our reasoning |
| `no_copy` | sin copia a mano | We have no link to a copy, or the site does not let our programs open it. Nobody could check it here |
| `words_fall_short` | las palabras no bastan | We hold words of the source, and they do not say it, or not all of it. The rest of the document may say it |
| `page_says_otherwise` | la página dice otra cosa | The page says something else. The statement may be wrong |
| `not_checked` | sin comprobar | A copy or some words can be reached, and nobody has compared the statement with them again. It is still to be checked: it is not a failed search |

### codes names_person

| Code | Spanish label | Note |
|---|---|---|
| `in_words` | en las palabras | The quoted words name the person |
| `in_passage` | en el pasaje | The quoted words do not name the person, but the rest of the copied passage does |
| `not_named` | sin nombrar | Neither the words nor the passage name the person. Who it is comes from elsewhere in the document, or only from our report |

### codes claim_relation

| Code | Spanish label | Note |
|---|---|---|
| `superseded_by` | sustituido por | the first was so until the second took its place |
| `rests_on` | se apoya en | the first is deduced from the second |
| `rival_of` | rival de | two versions of the same thing |
| `same_statement` | misma declaración | one statement written down twice, by two clerks or in two copies |
| `answers` | responde a | the first is what somebody answers to the second: a question, a charge or an order |

### codes unverified

| Code | Spanish label | Note |
|---|---|---|
| `not_shown_as_quotation` | no aparece como cita | The words are in the report, but not marked as somebody else's |
| `in_the_row_of_another_source` | en la fila de otra fuente | The words are quoted in the report, but under the reference of another document |
| `not_literal` | no es literal | The report does not have these exact words |
| `block_not_declared` | bloque sin declarar | They stand in an indented block without quotation marks, and no reader has said that the whole block is the document |
| `has_our_words` | lleva palabras nuestras | The marked stretch holds a note, a reference or a label of ours |

### codes withdrawal

| Code | Spanish label | Note |
|---|---|---|
| `our_words` | palabras nuestras | Holds words that are not in the document |
| `several_documents` | varios documentos | Joined words of more than one document |
| `several_quotations` | varias citas unidas | Joined separate quotations with nothing to show it |
| `wrong_document` | otro documento | The words are in another document |
| `not_in_quotation_marks` | sin comillas | Whole block taken without a reader saying that all of it is the document |
| `misread` | mal leído | A second look at the document reads other words, and the first reading changed the meaning. The new reading is another passage |

### codes remark

| Code | Spanish label | Note |
|---|---|---|
| `forged` | falsificado |  |
| `altered` | alterado |  |
| `misdated` | mal fechado |  |
| `authorship` | autoría |  |
| `copy` | copia | other_source_id says of what |
| `note` | nota |  |
| `other` | otro |  |

### codes objection

| Code | Spanish label | Note |
|---|---|---|
| `wrong` | es erróneo |  |
| `harmful` | causa daño |  |
| `wording` | la forma de decirlo |  |
| `remove` | pide retirarlo |  |

### codes objection_state

| Code | Spanish label | Note |
|---|---|---|
| `open` | abierta | nobody has answered it yet |
| `accepted` | aceptada |  |
| `partly_accepted` | aceptada en parte |  |
| `declined` | no aceptada | the answer says why |

### codes law_use

| Code | Spanish label | Note |
|---|---|---|
| `applied` | aplicada |  |
| `set_aside` | apartada | The usual procedure or right was not followed for them |
| `dispensed` | dispensada | Somebody with authority made an exception in their favour |
| `disputed` | discutida | The parties argue about which law applies |

### codes trade

| Code | Spanish label | Note |
|---|---|---|
| `hardware_seller` | vendedor de quincalla | seller of small hardware, needles, ribbons |
| `street_seller` | vendedor ambulante | sells from place to place |
| `shopkeeper` | tendero |  |
| `merchant` | mercader |  |
| `livestock_dealer` | tratante de ganado |  |
| `metal_worker` | oficio del metal | tinker, tinsmith, coppersmith, blacksmith, locksmith |
| `goldsmith` | platero |  |
| `basket_and_sieve_maker` | cestero, cedacero y afines | baskets, sieves, umbrellas, rope sandals, hats, saddles |
| `textile_worker` | oficio del textil |  |
| `leather_worker` | oficio del cuero |  |
| `wood_and_building` | madera y construcción |  |
| `food_trade` | alimentación y hospedaje |  |
| `soap_wax_and_other_goods` | jabón, cera, libros y otros géneros |  |
| `farmer` | labrador |  |
| `herder` | pastor o vaquero |  |
| `labourer` | jornalero |  |
| `servant` | criado |  |
| `wet_nurse` | ama de cría |  |
| `midwife` | partera |  |
| `healer_without_licence` | curandero o saludador | heals with no title that we know of |
| `physician_or_surgeon` | médico, cirujano o boticario |  |
| `sailor` | gente de mar |  |
| `soldier` | soldado |  |
| `galley_rower` | remero |  |
| `carrier` | arriero |  |
| `clergy` | clero secular |  |
| `religious` | fraile, monja, beata o ermitaño |  |
| `rabbi_or_alfaqui` | rabino o alfaquí |  |
| `inquisition_office` | oficio de la Inquisición |  |
| `judge_or_official` | juez u oficio público |  |
| `lawyer_or_notary` | abogado, escribano o procurador |  |
| `teacher_or_scholar` | maestro, estudiante o intérprete |  |
| `player_or_musician` | comediante o músico |  |
| `executioner_or_crier` | verdugo o pregonero |  |
| `beggar` | mendigo | entered as a trade |
| `sex_seller` | mujer que vende sexo | entered as a trade by whoever writes |
| `hunter` | cazador |  |
| `no_trade` | sin oficio | the source says so |

### codes trade_basis

| Code | Spanish label | Note |
|---|---|---|
| `rule` | regla | by the rules of tools/trades.py, from the wording entered |
| `reader` | lector | a reader decided it |

### codes translation_kind

| Code | Spanish label | Note |
|---|---|---|
| `ours` | nuestro | A text that we wrote, in Spanish |
| `quotation` | cita | Words of a document or of a work, in the language in which they stand there |

### codes text_status

| Code | Spanish label | Note |
|---|---|---|
| `machine` | máquina | translated by an AI model and not reviewed |
| `reviewed` | revisada | a person has read it beside the original |

### codes stop_meaning

| Code | Spanish label | Note |
|---|---|---|
| `origin` | de donde se dice que es |  |
| `born` | nació |  |
| `baptised` | bautizado |  |
| `married` | se casó |  |
| `died` | murió |  |
| `buried` | enterrado |  |
| `legal_residence` | vecino legal de | A domicile in law, not a presence |
| `lived` | vivió |  |
| `present` | estuvo |  |
| `arrived` | llegó |  |
| `left` | salió |  |
| `passed_through` | pasó por |  |
| `bound_for` | iba hacia | Nobody says they got there |
| `sent_to` | enviado a | An order |
| `sought_in` | buscado en |  |
| `barred_from` | desterrado de |  |
| `not_there` | no estaba |  |
| `stayed_in_institution` | estancia en una institución |  |
| `took_part_in_event` | participó en un hecho ocurrido allí |  |
| `happened` | ocurrió |  |
| `event_alleged` | hecho alegado |  |
| `event_disputed` | hecho discutido |  |
| `event_ordered` | hecho ordenado |  |
| `event_absence` | ausencia dicha |  |
| `event_versions_differ` | las versiones difieren |  |
| `wanted_by_the_court_seated_there` | buscado por el tribunal de allí |  |
| `named_in_a_notice_of_the_court_seated_there` | nombrado en un aviso del tribunal de allí | Victim, witness or somebody only mentioned: not wanted |
| `tried_by_an_authority_seated_there` | juzgado por una autoridad con sede allí |  |
| `decided_there` | se decidió allí |  |
| `decided` | sede de quien decide |  |
| `published` | publicado |  |
| `news_printed_there` | noticia impresa allí |  |
| `order_applied_there` | la orden se aplicó allí |  |
| `took_effect` | tuvo efecto |  |
| `home_of_the_person_concerned` | casa de la persona afectada |  |
| `lived_there` | vivían allí |  |
| `event_place_unexplained` | no se sabe qué es el lugar |  |
| `unknown` | sin saber |  |
| `took_part_in_event_as_affected` | intervino allí en un suceso, como afectado | Whether they were there in person is not known |
| `took_part_in_event_as_victim` | intervino allí en un suceso, como víctima | Whether they were there in person is not known |
| `took_part_in_event_as_petitioner` | intervino allí en un suceso, como solicitante | Whether they were there in person is not known |
| `took_part_in_event_as_accused` | intervino allí en un suceso, como acusado | Whether they were there in person is not known |
| `took_part_in_event_as_convicted` | intervino allí en un suceso, como condenado | Whether they were there in person is not known |
| `took_part_in_event_as_complainant` | intervino allí en un suceso, como denunciante | Whether they were there in person is not known |
| `took_part_in_event_as_claimant` | intervino allí en un suceso, como demandante | Whether they were there in person is not known |
| `took_part_in_event_as_defendant` | intervino allí en un suceso, como demandado | Whether they were there in person is not known |
| `took_part_in_event_as_witness` | intervino allí en un suceso, como testigo | Whether they were there in person is not known |
| `took_part_in_event_as_summoned` | intervino allí en un suceso, como citado | Whether they were there in person is not known |
| `took_part_in_event_as_judge` | intervino allí en un suceso, como juez | Whether they were there in person is not known |
| `took_part_in_event_as_enforcer` | intervino allí en un suceso, como ejecutor | Whether they were there in person is not known |
| `took_part_in_event_as_protector` | intervino allí en un suceso, como protector | Whether they were there in person is not known |
| `took_part_in_event_as_beneficiary` | intervino allí en un suceso, como beneficiario | Whether they were there in person is not known |
| `took_part_in_event_as_author` | intervino allí en un suceso, como autor | Whether they were there in person is not known |
| `took_part_in_event_as_signatory` | intervino allí en un suceso, como firmante | Whether they were there in person is not known |
| `took_part_in_event_as_clerk` | intervino allí en un suceso, como escribano | Whether they were there in person is not known |
| `took_part_in_event_as_countersigner` | intervino allí en un suceso, como refrendador | Whether they were there in person is not known |
| `took_part_in_event_as_mentioned` | intervino allí en un suceso, como mencionado | Whether they were there in person is not known |
| `event_established` | lugar de un suceso constatado | Not an established event: it puts nobody there |
| `event_attempted` | lugar de un suceso intentado | Not an established event: it puts nobody there |
| `place_of_birth` | lugar anotado para: nacimiento | The place goes with that statement: it does not say that the person was there |
| `place_of_baptism` | lugar anotado para: bautismo | The place goes with that statement: it does not say that the person was there |
| `place_of_marriage` | lugar anotado para: matrimonio | The place goes with that statement: it does not say that the person was there |
| `place_of_death` | lugar anotado para: defunción | The place goes with that statement: it does not say that the person was there |
| `place_of_burial` | lugar anotado para: entierro | The place goes with that statement: it does not say that the person was there |
| `place_of_age` | lugar anotado para: edad | The place goes with that statement: it does not say that the person was there |
| `place_of_native_of` | lugar anotado para: natural de | The place goes with that statement: it does not say that the person was there |
| `place_of_vecino_of` | lugar anotado para: vecino de | The place goes with that statement: it does not say that the person was there |
| `place_of_resides_in` | lugar anotado para: reside en | The place goes with that statement: it does not say that the person was there |
| `place_of_was_in` | lugar anotado para: estuvo en | The place goes with that statement: it does not say that the person was there |
| `place_of_occupation` | lugar anotado para: oficio | The place goes with that statement: it does not say that the person was there |
| `place_of_marital_status` | lugar anotado para: estado civil | The place goes with that statement: it does not say that the person was there |
| `place_of_group` | lugar anotado para: grupo | The place goes with that statement: it does not say that the person was there |
| `place_of_called` | lugar anotado para: llamado | The place goes with that statement: it does not say that the person was there |
| `place_of_charged_with` | lugar anotado para: acusado de | The place goes with that statement: it does not say that the person was there |
| `place_of_language` | lugar anotado para: lengua | The place goes with that statement: it does not say that the person was there |
| `place_of_appearance` | lugar anotado para: aspecto | The place goes with that statement: it does not say that the person was there |
| `place_of_dress` | lugar anotado para: traje | The place goes with that statement: it does not say that the person was there |
| `place_of_signature` | lugar anotado para: firma | The place goes with that statement: it does not say that the person was there |
| `place_of_property` | lugar anotado para: bienes | The place goes with that statement: it does not say that the person was there |
| `place_of_health` | lugar anotado para: salud | The place goes with that statement: it does not say that the person was there |
| `place_of_sentence` | lugar anotado para: condena | The place goes with that statement: it does not say that the person was there |
| `place_of_testimony` | lugar anotado para: declara | The place goes with that statement: it does not say that the person was there |
| `place_of_custom` | lugar anotado para: costumbre | The place goes with that statement: it does not say that the person was there |
| `place_of_condition` | lugar anotado para: situación | The place goes with that statement: it does not say that the person was there |
| `place_of_sex` | lugar anotado para: sexo | The place goes with that statement: it does not say that the person was there |
| `place_of_gender_reading` | lugar anotado para: lectura de género | The place goes with that statement: it does not say that the person was there |
| `place_of_other` | lugar anotado para: otro | The place goes with that statement: it does not say that the person was there |
| `place_of_size` | lugar anotado para: tamaño | The place goes with that statement: it does not say that the person was there |
| `place_of_nature_is` | lugar anotado para: es de tipo | The place goes with that statement: it does not say that the person was there |
| `place_of_occurred_on` | lugar anotado para: ocurrió en fecha | The place goes with that statement: it does not say that the person was there |
| `place_of_occurred_at` | lugar anotado para: ocurrió en lugar | The place goes with that statement: it does not say that the person was there |
| `place_of_reality_is` | lugar anotado para: realidad | The place goes with that statement: it does not say that the person was there |
| `place_of_started_by` | lugar anotado para: iniciado por | The place goes with that statement: it does not say that the person was there |
| `place_of_threatens` | lugar anotado para: amenaza con | The place goes with that statement: it does not say that the person was there |
| `place_of_law_applied` | lugar anotado para: ley aplicada | The place goes with that statement: it does not say that the person was there |
| `place_of_at_stake` | lugar anotado para: en juego | The place goes with that statement: it does not say that the person was there |
| `place_of_proof` | lugar anotado para: prueba | The place goes with that statement: it does not say that the person was there |
| `place_of_father_of` | lugar anotado para: padre de | The place goes with that statement: it does not say that the person was there |
| `place_of_mother_of` | lugar anotado para: madre de | The place goes with that statement: it does not say that the person was there |
| `place_of_spouse_of` | lugar anotado para: cónyuge de | The place goes with that statement: it does not say that the person was there |
| `place_of_partner_of` | lugar anotado para: pareja de | The place goes with that statement: it does not say that the person was there |
| `place_of_betrothed_to` | lugar anotado para: prometido de | The place goes with that statement: it does not say that the person was there |
| `place_of_sibling_of` | lugar anotado para: hermano de | The place goes with that statement: it does not say that the person was there |
| `place_of_relative_of` | lugar anotado para: pariente de | The place goes with that statement: it does not say that the person was there |
| `place_of_godparent_of` | lugar anotado para: padrino de | The place goes with that statement: it does not say that the person was there |
| `place_of_guardian_of` | lugar anotado para: tutor de | The place goes with that statement: it does not say that the person was there |
| `place_of_master_of` | lugar anotado para: amo de | The place goes with that statement: it does not say that the person was there |
| `place_of_employer_of` | lugar anotado para: patrón de | The place goes with that statement: it does not say that the person was there |
| `place_of_teacher_of` | lugar anotado para: maestro de | The place goes with that statement: it does not say that the person was there |
| `place_of_business_partner_of` | lugar anotado para: socio de | The place goes with that statement: it does not say that the person was there |
| `place_of_travels_with` | lugar anotado para: viaja con | The place goes with that statement: it does not say that the person was there |
| `place_of_lives_with` | lugar anotado para: convive con | The place goes with that statement: it does not say that the person was there |
| `place_of_accuses` | lugar anotado para: acusa a | The place goes with that statement: it does not say that the person was there |
| `place_of_tied_to` | lugar anotado para: vinculado a | The place goes with that statement: it does not say that the person was there |
| `place_of_possibly_same` | lugar anotado para: quizá el mismo | The place goes with that statement: it does not say that the person was there |
| `place_of_takes_part_in` | lugar anotado para: participa en | The place goes with that statement: it does not say that the person was there |
| `place_of_member_of` | lugar anotado para: miembro de | The place goes with that statement: it does not say that the person was there |
| `place_of_stays_in` | lugar anotado para: permanece en | The place goes with that statement: it does not say that the person was there |
| `place_of_part_of` | lugar anotado para: parte de | The place goes with that statement: it does not say that the person was there |
| `place_of_continues` | lugar anotado para: continúa | The place goes with that statement: it does not say that the person was there |
| `place_of_cause_of` | lugar anotado para: causa de | The place goes with that statement: it does not say that the person was there |
| `place_of_follows` | lugar anotado para: sigue a | The place goes with that statement: it does not say that the person was there |
| `place_of_responds_to` | lugar anotado para: responde a | The place goes with that statement: it does not say that the person was there |
| `place_of_carries_out` | lugar anotado para: ejecuta | The place goes with that statement: it does not say that the person was there |
| `place_of_revokes` | lugar anotado para: revoca | The place goes with that statement: it does not say that the person was there |
| `place_of_contradicts` | lugar anotado para: contradice | The place goes with that statement: it does not say that the person was there |
| `place_of_cites` | lugar anotado para: cita | The place goes with that statement: it does not say that the person was there |
| `denied_origin` | alguien niega: de donde se dice que es |  |
| `denied_born` | alguien niega: nació |  |
| `denied_baptised` | alguien niega: bautizado |  |
| `denied_married` | alguien niega: se casó |  |
| `denied_died` | alguien niega: murió |  |
| `denied_buried` | alguien niega: enterrado |  |
| `denied_legal_residence` | alguien niega: vecino legal de |  |
| `denied_lived` | alguien niega: vivió |  |
| `denied_present` | alguien niega: estuvo |  |
| `denied_arrived` | alguien niega: llegó |  |
| `denied_left` | alguien niega: salió |  |
| `denied_passed_through` | alguien niega: pasó por |  |
| `denied_bound_for` | alguien niega: iba hacia |  |
| `denied_sent_to` | alguien niega: enviado a |  |
| `denied_sought_in` | alguien niega: buscado en |  |
| `denied_barred_from` | alguien niega: desterrado de |  |
| `denied_not_there` | alguien niega: no estaba |  |
| `denied_stayed_in_institution` | alguien niega: estancia en una institución |  |
| `denied_took_part_in_event` | alguien niega: participó en un hecho ocurrido allí |  |
| `denied_happened` | alguien niega: ocurrió |  |
| `denied_event_alleged` | alguien niega: hecho alegado |  |
| `denied_event_disputed` | alguien niega: hecho discutido |  |
| `denied_event_ordered` | alguien niega: hecho ordenado |  |
| `denied_event_absence` | alguien niega: ausencia dicha |  |
| `denied_event_versions_differ` | alguien niega: las versiones difieren |  |
| `denied_wanted_by_the_court_seated_there` | alguien niega: buscado por el tribunal de allí |  |
| `denied_named_in_a_notice_of_the_court_seated_there` | alguien niega: nombrado en un aviso del tribunal de allí |  |
| `denied_tried_by_an_authority_seated_there` | alguien niega: juzgado por una autoridad con sede allí |  |
| `denied_decided_there` | alguien niega: se decidió allí |  |
| `denied_decided` | alguien niega: sede de quien decide |  |
| `denied_published` | alguien niega: publicado |  |
| `denied_news_printed_there` | alguien niega: noticia impresa allí |  |
| `denied_order_applied_there` | alguien niega: la orden se aplicó allí |  |
| `denied_took_effect` | alguien niega: tuvo efecto |  |
| `denied_home_of_the_person_concerned` | alguien niega: casa de la persona afectada |  |
| `denied_lived_there` | alguien niega: vivían allí |  |
| `denied_event_place_unexplained` | alguien niega: no se sabe qué es el lugar |  |
| `denied_unknown` | alguien niega: sin saber |  |
| `denied_took_part_in_event_as_affected` | alguien niega: intervino allí en un suceso, como afectado |  |
| `denied_took_part_in_event_as_victim` | alguien niega: intervino allí en un suceso, como víctima |  |
| `denied_took_part_in_event_as_petitioner` | alguien niega: intervino allí en un suceso, como solicitante |  |
| `denied_took_part_in_event_as_accused` | alguien niega: intervino allí en un suceso, como acusado |  |
| `denied_took_part_in_event_as_convicted` | alguien niega: intervino allí en un suceso, como condenado |  |
| `denied_took_part_in_event_as_complainant` | alguien niega: intervino allí en un suceso, como denunciante |  |
| `denied_took_part_in_event_as_claimant` | alguien niega: intervino allí en un suceso, como demandante |  |
| `denied_took_part_in_event_as_defendant` | alguien niega: intervino allí en un suceso, como demandado |  |
| `denied_took_part_in_event_as_witness` | alguien niega: intervino allí en un suceso, como testigo |  |
| `denied_took_part_in_event_as_summoned` | alguien niega: intervino allí en un suceso, como citado |  |
| `denied_took_part_in_event_as_judge` | alguien niega: intervino allí en un suceso, como juez |  |
| `denied_took_part_in_event_as_enforcer` | alguien niega: intervino allí en un suceso, como ejecutor |  |
| `denied_took_part_in_event_as_protector` | alguien niega: intervino allí en un suceso, como protector |  |
| `denied_took_part_in_event_as_beneficiary` | alguien niega: intervino allí en un suceso, como beneficiario |  |
| `denied_took_part_in_event_as_author` | alguien niega: intervino allí en un suceso, como autor |  |
| `denied_took_part_in_event_as_signatory` | alguien niega: intervino allí en un suceso, como firmante |  |
| `denied_took_part_in_event_as_clerk` | alguien niega: intervino allí en un suceso, como escribano |  |
| `denied_took_part_in_event_as_countersigner` | alguien niega: intervino allí en un suceso, como refrendador |  |
| `denied_took_part_in_event_as_mentioned` | alguien niega: intervino allí en un suceso, como mencionado |  |
| `denied_event_established` | alguien niega: lugar de un suceso constatado |  |
| `denied_event_attempted` | alguien niega: lugar de un suceso intentado |  |
| `denied_place_of_birth` | alguien niega: lugar anotado para: nacimiento |  |
| `denied_place_of_baptism` | alguien niega: lugar anotado para: bautismo |  |
| `denied_place_of_marriage` | alguien niega: lugar anotado para: matrimonio |  |
| `denied_place_of_death` | alguien niega: lugar anotado para: defunción |  |
| `denied_place_of_burial` | alguien niega: lugar anotado para: entierro |  |
| `denied_place_of_age` | alguien niega: lugar anotado para: edad |  |
| `denied_place_of_native_of` | alguien niega: lugar anotado para: natural de |  |
| `denied_place_of_vecino_of` | alguien niega: lugar anotado para: vecino de |  |
| `denied_place_of_resides_in` | alguien niega: lugar anotado para: reside en |  |
| `denied_place_of_was_in` | alguien niega: lugar anotado para: estuvo en |  |
| `denied_place_of_occupation` | alguien niega: lugar anotado para: oficio |  |
| `denied_place_of_marital_status` | alguien niega: lugar anotado para: estado civil |  |
| `denied_place_of_group` | alguien niega: lugar anotado para: grupo |  |
| `denied_place_of_called` | alguien niega: lugar anotado para: llamado |  |
| `denied_place_of_charged_with` | alguien niega: lugar anotado para: acusado de |  |
| `denied_place_of_language` | alguien niega: lugar anotado para: lengua |  |
| `denied_place_of_appearance` | alguien niega: lugar anotado para: aspecto |  |
| `denied_place_of_dress` | alguien niega: lugar anotado para: traje |  |
| `denied_place_of_signature` | alguien niega: lugar anotado para: firma |  |
| `denied_place_of_property` | alguien niega: lugar anotado para: bienes |  |
| `denied_place_of_health` | alguien niega: lugar anotado para: salud |  |
| `denied_place_of_sentence` | alguien niega: lugar anotado para: condena |  |
| `denied_place_of_testimony` | alguien niega: lugar anotado para: declara |  |
| `denied_place_of_custom` | alguien niega: lugar anotado para: costumbre |  |
| `denied_place_of_condition` | alguien niega: lugar anotado para: situación |  |
| `denied_place_of_sex` | alguien niega: lugar anotado para: sexo |  |
| `denied_place_of_gender_reading` | alguien niega: lugar anotado para: lectura de género |  |
| `denied_place_of_other` | alguien niega: lugar anotado para: otro |  |
| `denied_place_of_size` | alguien niega: lugar anotado para: tamaño |  |
| `denied_place_of_nature_is` | alguien niega: lugar anotado para: es de tipo |  |
| `denied_place_of_occurred_on` | alguien niega: lugar anotado para: ocurrió en fecha |  |
| `denied_place_of_occurred_at` | alguien niega: lugar anotado para: ocurrió en lugar |  |
| `denied_place_of_reality_is` | alguien niega: lugar anotado para: realidad |  |
| `denied_place_of_started_by` | alguien niega: lugar anotado para: iniciado por |  |
| `denied_place_of_threatens` | alguien niega: lugar anotado para: amenaza con |  |
| `denied_place_of_law_applied` | alguien niega: lugar anotado para: ley aplicada |  |
| `denied_place_of_at_stake` | alguien niega: lugar anotado para: en juego |  |
| `denied_place_of_proof` | alguien niega: lugar anotado para: prueba |  |
| `denied_place_of_father_of` | alguien niega: lugar anotado para: padre de |  |
| `denied_place_of_mother_of` | alguien niega: lugar anotado para: madre de |  |
| `denied_place_of_spouse_of` | alguien niega: lugar anotado para: cónyuge de |  |
| `denied_place_of_partner_of` | alguien niega: lugar anotado para: pareja de |  |
| `denied_place_of_betrothed_to` | alguien niega: lugar anotado para: prometido de |  |
| `denied_place_of_sibling_of` | alguien niega: lugar anotado para: hermano de |  |
| `denied_place_of_relative_of` | alguien niega: lugar anotado para: pariente de |  |
| `denied_place_of_godparent_of` | alguien niega: lugar anotado para: padrino de |  |
| `denied_place_of_guardian_of` | alguien niega: lugar anotado para: tutor de |  |
| `denied_place_of_master_of` | alguien niega: lugar anotado para: amo de |  |
| `denied_place_of_employer_of` | alguien niega: lugar anotado para: patrón de |  |
| `denied_place_of_teacher_of` | alguien niega: lugar anotado para: maestro de |  |
| `denied_place_of_business_partner_of` | alguien niega: lugar anotado para: socio de |  |
| `denied_place_of_travels_with` | alguien niega: lugar anotado para: viaja con |  |
| `denied_place_of_lives_with` | alguien niega: lugar anotado para: convive con |  |
| `denied_place_of_accuses` | alguien niega: lugar anotado para: acusa a |  |
| `denied_place_of_tied_to` | alguien niega: lugar anotado para: vinculado a |  |
| `denied_place_of_possibly_same` | alguien niega: lugar anotado para: quizá el mismo |  |
| `denied_place_of_takes_part_in` | alguien niega: lugar anotado para: participa en |  |
| `denied_place_of_member_of` | alguien niega: lugar anotado para: miembro de |  |
| `denied_place_of_stays_in` | alguien niega: lugar anotado para: permanece en |  |
| `denied_place_of_part_of` | alguien niega: lugar anotado para: parte de |  |
| `denied_place_of_continues` | alguien niega: lugar anotado para: continúa |  |
| `denied_place_of_cause_of` | alguien niega: lugar anotado para: causa de |  |
| `denied_place_of_follows` | alguien niega: lugar anotado para: sigue a |  |
| `denied_place_of_responds_to` | alguien niega: lugar anotado para: responde a |  |
| `denied_place_of_carries_out` | alguien niega: lugar anotado para: ejecuta |  |
| `denied_place_of_revokes` | alguien niega: lugar anotado para: revoca |  |
| `denied_place_of_contradicts` | alguien niega: lugar anotado para: contradice |  |
| `denied_place_of_cites` | alguien niega: lugar anotado para: cita |  |

### codes stop_presence

| Code | Spanish label | Note |
|---|---|---|
| `stated` | dicho por la fuente |  |
| `implied` | se deduce de participar |  |
| `origin` | origen |  |
| `legal` | domicilio legal |  |
| `after_death` | después de morir |  |
| `unknown` | no se sabe si estuvo |  |
| `no` | no estuvo por esto |  |

### codes step_how

| Code | Spanish label | Note |
|---|---|---|
| `recorded_journey` | viaje contado por la fuente |  |
| `told_order` | orden contado |  |
| `from_origin` | desde el origen |  |
| `date_order` | unido por nosotros según las fechas |  |
| `maybe_not_first` | quizá no fue la primera parada | From the birthplace to a stop that may not be the first: no line is drawn |
| `order_unknown` | orden desconocido |  |

### codes stop_order

| Code | Spanish label | Note |
|---|---|---|
| `start_of_life` | principio de la vida |  |
| `date` | por la fecha |  |
| `told_order` | orden contado |  |
| `unknown` | sin orden |  |

### codes name_basis

| Code | Spanish label | Note |
|---|---|---|
| `stated` | lo dice la lectura |  |
| `found_in_passage` | la forma está en un texto copiado de ese documento |  |
| `only_source` | único documento de esa ficha |  |
| `not_recorded` | no consta | Nobody noted which document writes it so |

### codes concerns

| Code | Spanish label | Note |
|---|---|---|
| `marginalisation` | marginación | A group name, a measure against a group, or a charge for what people believed, were or how they lived (17 codes) stands behind the event. Worked out by the program, never entered |
| `life` | vida | None of those is recorded. There may be another charge, such as theft or killing |

### codes concerns_because

| Code | Spanish label | Note |
|---|---|---|
| `charge` | un cargo | One of the 17 charges for what people believed, were or how they lived |
| `measure` | una medida | An effect aimed at a group |
| `name_in_source` | un nombre que da una fuente | A document, a scholar or a catalogue gives a group name to somebody the event is about, or the words copied from its document have it |
| `name_our_reading` | un nombre que ponemos nosotros | The group name is there only by our own reading |

### codes institution_kind

| Code | Spanish label | Note |
|---|---|---|
| `inquisition_council` | Consejo de la Inquisición | The Suprema, above the tribunals |
| `inquisition_tribunal` | tribunal de la Inquisición | One of its district courts |
| `royal_council` | consejo real | A council that advised, judged or governed for the king: of Castile, of Aragon, of the Indies, of War |
| `high_court` | chancillería o audiencia | A court of appeal |
| `trial_court` | juzgado | The court of a town or district that tried a case first |
| `local_justice` | justicia local | A corregidor, alcalde, veguer, baile or other officer who judged in a town |
| `military_court` | tribunal militar |  |
| `church_court` | tribunal eclesiástico | The court of a bishop or his vicar |
| `bishopric` | obispado | The bishop, his chapter and his offices, when not judging |
| `parish` | parroquia |  |
| `religious_house` | convento u orden |  |
| `town_council` | concejo o ayuntamiento |  |
| `provincial_body` | autoridad provincial |  |
| `estates` | Cortes o juntas | An assembly of estates, valleys or provinces, and its standing committee |
| `chancery` | cancillería o registro | The office that wrote, sealed or registered the king's letters |
| `treasury` | hacienda | Whoever counted or collected for the crown, a town or a tribunal |
| `house_of_trade` | casa de contratación |  |
| `government` | Gobierno |  |
| `police` | policía o Guardia Civil |  |
| `prison` | cárcel |  |
| `hospital` | hospital |  |
| `school` | colegio o seminario |  |
| `guild` | gremio |  |
| `confraternity` | cofradía |  |
| `notary` | escribano o notario |  |
| `lordship` | señorío | A lord and his officers |
| `press` | prensa |  |
| `company` | empresa | An employer, a mine, a theatre |
| `association` | asociación |  |
| `other` | otra |  |

### codes institution_unit

| Code | Spanish label | Note |
|---|---|---|
| `one_body` | una sola | One body that can be pointed to: the tribunal of Toledo, the council of Rentería |
| `system` | un conjunto | Several bodies that acted as one, when the document does not say which: the Inquisition as a whole |
| `unsure` | sin saber |  |

### codes institution_relation

| Code | Spanish label | Note |
|---|---|---|
| `answers_to` | responde ante | The body above it, which could order it or ask it for accounts |
| `appeals_go_to` | se apela ante | Whoever hears the appeals against it |
| `section_of` | es parte de | A chamber, office or prison of a larger body |
| `seat_at` | tiene su sede en | The town where it sat. A relation, because a court moves, and because its own documents often do not say where it sits |
| `jurisdiction_over` | tiene jurisdicción sobre | The territory it could act in |
| `jurisdiction_in` | entiende de | The matters or persons it could act on: matters of faith, thefts, the clergy |
| `continues` | continúa a | The same office under another name or after a reform |
| `split_from` | se separó de |  |
| `works_with` | actúa con | Two bodies that do a thing together, neither above the other |

### codes power

| Code | Spanish label | Note |
|---|---|---|
| `summon` | citar |  |
| `search_and_arrest` | buscar y prender |  |
| `hold_in_prison` | tener preso |  |
| `question` | interrogar |  |
| `torture` | dar tormento |  |
| `judge` | juzgar |  |
| `hear_appeals` | ver apelaciones |  |
| `sentence_to_death` | condenar a muerte |  |
| `sentence_to_galleys_or_labour` | condenar a galeras o trabajos |  |
| `flog_or_shame` | azotar o avergonzar en público |  |
| `banish` | desterrar |  |
| `fine` | multar |  |
| `confiscate` | confiscar bienes |  |
| `tax` | cobrar impuestos |  |
| `register_people` | hacer listas de personas |  |
| `inspect` | visitar e inspeccionar |  |
| `make_rules` | dictar normas |  |
| `forbid_a_way_of_life` | prohibir un modo de vida | Dress, language, trade, roaming, living together |
| `admit_or_exclude` | admitir o excluir | From a town, office, trade, church or brotherhood |
| `license` | dar licencia |  |
| `declare_who_somebody_is` | declarar qué es alguien | Its word made somebody an Old Christian, a neighbour, a gitano or a slave before the law |
| `free` | dejar libre | From prison or slavery |
| `pardon` | perdonar |  |
| `absolve` | absolver | Of a charge, or of a sin |
| `relieve` | socorrer |  |
| `take_children` | quitar los hijos |  |
| `other` | otro |  |

### codes power_stance

| Code | Spanish label | Note |
|---|---|---|
| `has` | lo tiene | The source gives it this power, or shows it being used without dispute |
| `claims` | lo pretende | The body says that it may, and nobody else says so here |
| `denied` | se lo niegan | A party, a rule or a higher body says that it may not |
| `taken_away` | se lo quitan | It had it until then |

### codes institution_role

| Code | Spanish label | Note |
|---|---|---|
| `summoned` | citó | Called or looked for somebody |
| `charged` | acusó |  |
| `investigated` | investigó |  |
| `judged` | juzgó | Tried the case. It says nothing of the end |
| `decided` | decidió | Gave the sentence, order or ruling |
| `confirmed` | confirmó | A higher body that upheld it |
| `overturned` | revocó |  |
| `ordered` | ordenó |  |
| `carried_out` | ejecutó |  |
| `granted` | concedió |  |
| `refused` | denegó |  |
| `asked` | pidió | The body is the one that asks, complains or goes to law |
| `was_asked` | recibió la petición |  |
| `protected` | protegió |  |
| `spoke` | habló | The words of the claim are its own |
| `wrote_down` | lo puso por escrito |  |
| `other` | otro |  |

### codes act_basis

| Code | Spanish label | Note |
|---|---|---|
| `in_the_words` | está en las palabras | The words of the source name the body or its officer |
| `from_the_case` | por la causa | The source does not say it there: it is the body that was dealing with the case |
| `from_the_seat` | por la sede | We know only the town where it was decided |
| `from_the_shelfmark` | por la signatura | A guess from the series that keeps the document, without the document saying so |

### codes maker_role

| Code | Spanish label | Note |
|---|---|---|
| `made` | hizo el documento | The body whose office wrote it |
| `made_for` | se hizo para | The body that asked for it or received it |
| `published` | lo publicó |  |
| `keeps` | lo guarda | The archive that has it today |

### codes mention_field

| Code | Spanish label | Note |
|---|---|---|
| `speaker` | quien habla |  |
| `decided_by` | quien decide |  |
| `effect_agent` | quien causa el efecto |  |

### codes agent_kind

| Code | Spanish label | Note |
|---|---|---|
| `crown` | corona |  |
| `court` | tribunal |  |
| `inquisition` | Inquisición |  |
| `church` | Iglesia |  |
| `town_council` | concejo o ayuntamiento |  |
| `army_or_police` | ejército o policía |  |
| `guild_or_confraternity` | gremio o cofradía |  |
| `neighbours` | vecinos |  |
| `kin` | parientes |  |
| `owner_or_employer` | dueño o patrón |  |
| `other` | otro |  |
| `not_stated` | la fuente no lo dice | The reader looked and the source does not say. Empty means that nobody has entered it |

### codes study

| Code | Spanish label | Note |
|---|---|---|
| `agotes` | agotes |  |
| `xuetas` | chuetas |  |
| `conversos_lepers` | conversos, cofradías y leproserías |  |
| `moriscos` | moriscos |  |
| `enslaved` | esclavitud |  |
| `gitanos_quincalleros` | gitanos y quincalleros |  |
| `quinquis` | quinquis y mercheros |  |
| `vaqueiros` | vaqueiros de alzada |  |
| `itinerants` | oficios itinerantes |  |
| `work_and_lawsuits` | trabajo, conventos y pleitos | What was being read: documents of courts, convents and employers. It never says what a person was |
| `inquisition` | Inquisición |  |
| `medicine` | medicina y hospitales |  |
| `wars` | guerras y bandolerismo |  |
| `local_economy` | economía local |  |
| `climate` | clima y desastres |  |
| `indies` | Indias |  |
| `outside_lineage` | marginalidades fuera del linaje |  |
| `offices` | autoridades |  |
| `several` | varios |  |

### codes name_type

| Code | Spanish label | Note |
|---|---|---|
| `main` | principal |  |
| `in_our_records` | en nuestras fichas | How our records write the name of an institution. Not the spelling of a document |
| `spelling` | grafía |  |
| `alias` | alias |  |
| `before_baptism` | antes del bautismo |  |
| `nickname` | apodo |  |
| `false_name` | nombre falso |  |
| `married_name` | nombre de casada |  |

### codes life_clash

| Code | Spanish label | Note |
|---|---|---|
| `place` | lugar | Two places on one day |
| `age` | edad | Ages or dates of birth that cannot both hold |
| `sex` | sexo | The documents class them differently |
| `date` | fecha | One is dead or not yet born when the other acts |
| `other` | otro |  |

### codes hypothesis_side

| Code | Spanish label | Note |
|---|---|---|
| `for` | a favor |  |
| `against` | en contra |  |

### codes decision_type

| Code | Spanish label | Note |
|---|---|---|
| `same_person` | misma persona | ids, probability 95 or more |
| `not_same` | no es la misma | ids |
| `same_life` | vida unida | main, members, probability from 80 to 94 that all are one person. They stay apart as persons |
| `same_event` | mismo evento | ids, probability 95 or more |
| `not_same_event` | no es el mismo evento | ids |
| `same_collective` | mismo colectivo | ids, probability 95 or more |
| `not_same_collective` | no es el mismo colectivo | ids |
| `refute` | refuta | targets: claims, events or collectives that were our error. Not for what somebody said and later denied: that is change_status, overruled |
| `change_status` | cambia el estado | targets and status; by if something took its place |
| `tie` | vínculo | subject, predicate, object, probability, arguments |
| `text` | texto | person and the new text |
| `reassign` | reasigna | targets (claims), from and to: moves claims after a joining is undone |
| `withdraw` | retira | batch or targets: takes out something entered by mistake. The file stays |
| `cancel` | anula | cancels: the decision that no longer holds |

### codes group_axis

| Code | Spanish label | Note |
|---|---|---|
| `COM` | Comunidad o linaje señalado | Community or lineage marked out |
| `REL` | Religión u origen religioso | Religion or religious origin |
| `LEG` | Estatuto jurídico | Legal status |
| `ORI` | Origen o color dicho | Origin or colour as stated |
| `OCC` | Oficio | Occupation |
| `MOV` | Movilidad | Mobility |
| `HEA` | Enfermedad y cuerpo | Illness and body |
| `GEN` | Sexualidad, matrimonio y nacimiento | Sexuality, marriage and birth |
| `DIS` | Disidencia perseguida | Persecuted dissent |
| `POV` | Pobreza | Poverty |

### codes place_type

| Code | Spanish label | Note |
|---|---|---|
| `village` | pueblo |  |
| `town` | villa |  |
| `city` | ciudad |  |
| `hamlet` | aldea |  |
| `region` | región |  |
| `district` | comarca |  |
| `island` | isla |  |
| `country` | país |  |
| `neighbourhood` | barrio |  |
| `other` | otro |  |
| `port` | puerto |  |
| `kingdom` | reino |  |
| `province` | provincia |  |
| `sea` | mar |  |
| `building` | edificio |  |
| `mountain` | monte |  |
| `river` | río |  |
| `county` | condado |  |
| `duchy` | ducado |  |
| `lordship` | señorío |  |
| `parish` | parroquia |  |
| `department` | departamento |  |
| `diocese` | diócesis |  |
| `empire` | imperio |  |
| `colony` | colonia |  |

### codes voice

| Code | Spanish label | Note |
|---|---|---|
| `period` | de la época | Somebody of the time says it, in the document itself |
| `period_as_reported` | de la época, según otro | Somebody of the time says it, but we have it through a catalogue, an index or a study |
| `modern` | moderna | A scholar or a cataloguer says it |
| `ours` | nuestra | It is our own reading |
| `not_recorded` | no consta | Nobody has noted who says it |

### codes named_by

| Code | Spanish label | Note |
|---|---|---|
| `period` | de la época | Somebody of the time gives the name, in the documents of this event |
| `period_as_reported` | de la época, según otro | The same, but we have it through a catalogue, an index or a study |
| `in_the_passage` | en el pasaje copiado | A passage copied from the document of this event has the word. Nobody has noted who says it, nor of whom: read the passage |
| `only_in_another_paper` | solo en otro documento | Somebody of the time calls one of them so, but not in the documents of this event |
| `modern` | moderna | A scholar or a cataloguer gives it |
| `not_recorded` | no consta | Nobody has noted who gives it |
| `ours` | nuestra | Nobody recorded in this event gives it, and no passage copied from its document has the word: it is where we file it |

### codes case_measure

| Code | Spanish label | Note |
|---|---|---|
| `offence` | cargo | What the person is charged with |
| `denied_offence` | cargo negado | Somebody says that they did not do it |
| `outcome` | final | How the case ended |
| `denied_outcome` | final negado | Somebody says that it did not end so |
| `penalty` | castigo | A punishment asked for, ordered or carried out: read detail |
| `denied_penalty` | castigo negado | Somebody says that it did not happen |
| `threatened_penalty` | castigo con que se amenaza | What a law or an order threatens: it fell on nobody |
| `conditional_penalty` | castigo bajo condición | Ordered against somebody only if something happens, such as breaking the banishment. Whether it was ever carried out is not said: never count it as a punishment. The condition is in penalties |
| `harm` | daño | What the person suffered |
| `denied_harm` | daño negado | Somebody says that they did not suffer it |

### codes event_size_state

| Code | Spanish label | Note |
|---|---|---|
| `one_figure` | una cifra | Everybody who gives a figure gives the same |
| `range` | entre dos cifras | From the lowest to the highest that one speaker allows |
| `rival_figures` | cifras rivales | The sources give different figures: show them all |
| `words_only` | solo palabras | "Many", "some": no number |
| `parts_only` | solo partes | There are figures for a part of them, not for the whole |
| `size_of_a_group_in_it` | tamaño de un grupo que participó | The recorded size of a group that took part, not of the event |
| `no_figure` | sin cifra anotada | Nobody has entered one. The text of the event may give a number |

### codes office_basis

| Code | Spanish label | Note |
|---|---|---|
| `stated` | lo dice la fuente | The source says who decided |
| `judge_in_the_case` | juez del caso | Whoever judged the event to which the sentence belongs |
| `judge_of_the_case_we_matched` | juez del caso que emparejamos | The sentence names no event: we took the only case of that person in that document whose dates allow it |
| `seat_only` | solo la sede | We know only the town of the court |

### codes birth_basis

| Code | Spanish label | Note |
|---|---|---|
| `documented` | documentada | A source gives the date of birth |
| `baptism` | por el bautismo | The date of the baptism: born then or a few days before |
| `before_baptism` | antes del bautismo | Born some time before a baptism that was not that of a newborn child |
| `computed` | calculada por la edad | Worked out from an age that somebody gives: one or several years wide |
| `computed_ages_disagree` | calculada por edades que no concuerdan | Worked out from ages that do not agree with one another: read them |

### codes composed_by

| Code | Spanish label | Note |
|---|---|---|
| `party` | la persona interesada | The person concerned chose the words, also through a notary |
| `lawyer` | un letrado o procurador |  |
| `authority` | una autoridad |  |
| `not_stated` | no consta |  |

### codes reaches_us

| Code | Spanish label | Note |
|---|---|---|
| `copied` | copiado | The text itself is there |
| `retold` | contado por otro | Somebody else reports it: "he said that…" |
| `not_stated` | no consta |  |

### codes discourse

| Code | Spanish label | Note |
|---|---|---|
| `legal` | legal | Courts, and the making of general rules: laws, petitions to the Cortes, ordinances. A document copied into a lawsuit too |
| `administrative` | administrativo | The crown and its officers dealing with one case |
| `religious` | religioso | Sermons, catechisms, letters and writings of the Church |
| `scholarly` | erudito | Studies and treatises |
| `press` | prensa y debate público | Press and public debate, pamphlets too |
| `literary` | literario | Novels, tales, plays, poems, sketches |
| `oral` | oral | Songs, sayings and tales passed on by word of mouth |
| `private` | privado | Letters and documents not meant for others |

### codes argument_text_kind

| Code | Spanish label | Note |
|---|---|---|
| `petition` | petición |  |
| `claim` | demanda |  |
| `answer` | contestación |  |
| `reply` | réplica |  |
| `appeal` | recurso |  |
| `ruling` | sentencia |  |
| `order` | orden |  |
| `letter` | carta |  |
| `report` | informe |  |
| `statement` | declaración |  |
| `deed` | escritura |  |
| `testament` | testamento |  |
| `power_of_attorney` | poder |  |

### codes reasons_given

| Code | Spanish label | Note |
|---|---|---|
| `given` | las da | The decision gives its reasons |
| `none_given` | no da ninguna | The decision was read whole and gives no reason |
| `left_out_by_edition` | la edición la quita | What we read is an edition or a summary that leaves the reasons out. The document may give them: say in the note which edition it is |

### codes argument_kind

| Code | Spanish label | Note |
|---|---|---|
| `origin` | origen | Birth, descent, homeland |
| `character` | carácter o costumbres | Habits, language, way of living |
| `offence` | delito o condena | An offence charged to the person, or a punishment already received: theft, flight, rebellion, galleys, banishment broken. Also when it is denied. The damage or danger itself is harm |
| `comparison` | comparación |  |
| `harm` | daño o peligro | Danger or damage, to them or by them |
| `status` | condición | Free, enslaved, resident, a body or not |
| `right` | derecho | Custom, possession, title, proof, law |
| `worth` | valía | Honour, religion as merit |
| `measure` | medida | What should be done |
| `motive` | motivo | Why somebody does it |

### codes work_form

| Code | Spanish label | Note |
|---|---|---|
| `novel` | novela | A long story in prose |
| `short_novel` | novela corta | A short novel, as those of Cervantes |
| `tale` | cuento o leyenda | A short story or legend |
| `play` | teatro | Written to be performed |
| `poem` | poema | In verse, to be read |
| `song` | canción | In verse, to be sung |
| `sketch` | cuadro de costumbres | A picture of customs |
| `essay` | ensayo | An essay with literary aim |
| `other` | otra | Another form: say which in the note |

### codes work_truth

| Code | Spanish label | Note |
|---|---|---|
| `fiction` | ficción | The work is presented as invented |
| `presented_as_true` | dice que ocurrió | The work says that it happened |
| `mixed` | mezcla | Invented things mixed with things presented as true |

### codes work_read

| Code | Spanish label | Note |
|---|---|---|
| `whole` | entera | Read whole |
| `part` | en parte | Read in part: the note says which |
| `not_opened` | sin abrir | Not opened |

### codes work_read_from

| Code | Spanish label | Note |
|---|---|---|
| `image` | imagen | Read on the image of the page |
| `ocr` | texto de máquina | Read in a text made by a machine, and nobody has looked at the image yet |

### codes edition_kind

| Code | Spanish label | Note |
|---|---|---|
| `first` | primera | First edition |
| `later` | posterior | A later edition of its time |
| `collected` | obras reunidas | In collected works |
| `facsimile` | facsímil | A facsimile |
| `modern` | moderna | A modern edition |
| `unknown` | no se sabe | Not known |

### codes character_kind

| Code | Spanish label | Note |
|---|---|---|
| `fictional` | inventado | Invented by the work |
| `real_person_in_fiction` | persona real en una ficción | Somebody who existed, as the work imagines them |
| `presented_as_real` | la obra dice que existe | The work tells of them as somebody who exists or existed. It is what the work claims, and nobody has checked it: a real person whom we have found goes in real_actor_id |
| `unclear` | no está claro | The work does not let us know |

### codes character_sex

| Code | Spanish label | Note |
|---|---|---|
| `male` | hombre | A man |
| `female` | mujer | A woman |
| `unknown` | no se dice | Not said |
| `group` | grupo | Several people together |

### codes work_place_kind

| Code | Spanish label | Note |
|---|---|---|
| `real` | real | The place exists |
| `invented` | inventado | The place is invented |
| `not_located` | sin localizar | We do not know which place it is |

### codes work_place_role

| Code | Spanish label | Note |
|---|---|---|
| `set_there` | ocurre allí | The scene happens there |
| `told_of` | se cuenta | Somebody tells of it |

### codes voice_in_work

| Code | Spanish label | Note |
|---|---|---|
| `author` | autor | The author, in their own name |
| `narrator` | narrador | The voice that tells the story |
| `character` | personaje | A character. It is not what the author thought |
| `stage_direction` | acotación | A stage direction |
| `lyric` | voz lírica | The voice of a poem or song |
| `quoted_text` | texto citado | A text quoted inside the work |

### codes name_use

| Code | Spanish label | Note |
|---|---|---|
| `applied` | aplicado a otros | The speaker puts others under the name, or in the group without saying the name |
| `claimed` | asumido | The speaker takes it for themselves, or speaks as one of the group |
| `denied` | negado | The speaker denies the name itself, and not something tied to it |
| `given_up` | abandonado | The speaker gives it up |
| `mocked` | burlado | The speaker mocks the name itself, and not something tied to it |
| `replaced` | cambiado por otro | The speaker puts another word in the place of the name |
| `forbidden` | prohibido | Somebody forbids the use of the name |
| `untouched` | sin tocar | The words do nothing with the name |

### codes attribute_stance

| Code | Spanish label | Note |
|---|---|---|
| `affirmed` | afirmado | The speaker ties it to the name |
| `denied` | negado | The speaker says that it is false. The name can stand |
| `mocked` | burlado | The speaker mocks it, or those who believe it |
| `reported` | contado | The speaker tells that others say it, without taking it up |

### codes attribute_of

| Code | Spanish label | Note |
|---|---|---|
| `all` | de todo el grupo | Of every one of the group. If denied: none of them is so |
| `not_all` | no de todos | Denied of every one, and so granted of some |
| `these` | solo de estas personas | Only of those spoken of |

### codes argument_side

| Code | Spanish label | Note |
|---|---|---|
| `for` | a favor | Of those to whom the name is applied |
| `against` | en contra | Against those to whom the name is applied |
| `neither` | ni a favor ni en contra |  |
| `unclear` | no está claro |  |

### codes argument_act

| Code | Spanish label | Note |
|---|---|---|
| `states` | afirma o niega | It says that something is so, or that it is not |
| `doubts` | duda |  |
| `asks` | pide |  |
| `orders` | manda |  |

### codes argument_link_kind

| Code | Spanish label | Note |
|---|---|---|
| `answers` | contesta | It replies on the same point |
| `decides_on` | decide sobre | A ruling or an order settles it |
| `takes_up` | retoma | It gives the same reason again, or relies on it |

### codes argument_link_basis

| Code | Spanish label | Note |
|---|---|---|
| `stated` | lo dice el documento | The document itself says that one replies to the other |
| `inferred` | lo deduce un lector | A reader saw it |

### codes reading_level

| Code | Spanish label | Note |
|---|---|---|
| `document_tells` | lo cuenta el documento | The document tells what was done with the word |
| `words_show` | lo muestran las palabras | The words themselves show it |
| `cannot_tell` | no se puede saber | What we have read does not tell |

### codes reading_state

| Code | Spanish label | Note |
|---|---|---|
| `proposal` | propuesta | Nobody has accepted it yet |
| `accepted` | aceptada | A person has accepted it |
| `rejected` | rechazada | A person has rejected it |

### codes text_state

| Code | Spanish label | Note |
|---|---|---|
| `as_transcribed` | tal como se transcribió | The whole passage |
| `left_out_belongs_to_somebody_else` | es de otra edición | The words come from somebody else's edition: only the reference is here |

### codes saying_force

| Code | Spanish label | Note |
|---|---|---|
| `tells` | cuenta | Says how things are, were or will be. Answers and accusations too |
| `asks` | pregunta | Wants to know |
| `orders` | ordena | Has or claims the power to be obeyed |
| `requests` | pide | Asks for something without that power |
| `promises` | promete | Binds itself to something |
| `threatens` | amenaza | Announces a harm if something is done or not done |
| `exclaims` | exclama | A cry, a curse, an insult |

### codes saying_role

| Code | Spanish label | Note |
|---|---|---|
| `speaker` | quien habla | Whose voice it is |
| `composer` | quien compone | Made the words, for a voice that may be another's |
| `writer` | quien escribe | Wrote them down |
| `for_whom` | en nombre de quién | On whose behalf or in whose favour they are said |
| `addressee` | a quién se dirige | To whom they are said |

### codes obtained

| Code | Spanish label | Note |
|---|---|---|
| `inquiry` | averiguación | Witnesses, informers, visits |
| `examination` | examen | Conduct measured against a norm |
| `confession` | confesión | The person is made to speak of themself |
| `unasked` | por iniciativa propia | A petition, plea or letter of their own |
| `not_stated` | no consta | The words do not show it |

### codes grammatical_voice

| Code | Spanish label | Note |
|---|---|---|
| `yo` | yo | First person singular |
| `we_group` | nosotros, un grupo | The we of a group of people |
| `we_office` | nosotros, un cargo | The we of a king, a bishop or a court |
| `nobody` | nadie | No first person in the words |

### codes statement_kind

| Code | Spanish label | Note |
|---|---|---|
| `called` | se le llama | IS. The words say what name somebody has, uses or is given: calls herself, is known as, «se dizen» |
| `classed` | es de una clase | IS. Somebody is put in a kind of people: a people, a faith, an estate, a colour. Whoever says it puts them there |
| `becomes` | pasa a ser | DOES. Turns into, starts or stops being or doing something |
| `undergoes` | le ocurre | DOES. Something happens to the subject |
| `acts` | hace | DOES. The subject does, says or behaves |
| `tied` | está ligado | IS. A tie or a situation: son of, owes to, lives in, holds an office, is a member of a confraternity or a company |
| `like` | es así | IS. A quality, a condition, a state of mind |
| `link` | enlace | Joins two statements |
| `unclear` | no está claro | None fits, or two fit equally |

### codes holds

| Code | Spanish label | Note |
|---|---|---|
| `once` | una vez | HOW OFTEN. One deed or one occasion |
| `often` | a menudo | HOW OFTEN. A habit, or something repeated. Never by itself a trait of birth |
| `for_now` | por ahora | HOW LONG. Has begun and can end |
| `lasting` | duradero | HOW LONG. Presented as stable, with no end in view |
| `by_nature` | por naturaleza | WHY IT HOLDS. The words present it as born, inseparable or destined. It goes before the others |
| `not_said` | no se dice | The words do not show it, or it would have to be argued |

### codes norm

| Code | Spanish label | Note |
|---|---|---|
| `none` | ninguna | No rule, permission, power or capacity is told |
| `must` | debe | A duty that the text tells. Denied: need not |
| `may` | está permitido | A permission that the text tells. Denied: it is not allowed, and the words do not say whether a ban exists |
| `banned` | está prohibido | An express ban that the text tells: prohibited, vedado, that nobody dare. Denied: there is no such ban |
| `power` | tiene facultad | The legal power to do something so that it holds. Denied: it has no effect, which is not the same as forbidden |
| `can` | es capaz | A capacity. Denied: is unable |

### codes statement_amount

| Code | Spanish label | Note |
|---|---|---|
| `none` | no se dice | The words give no amount of the subject |
| `all` | todos | Every one. Denied: not all |
| `some` | algunos | At least one. Denied: nobody |
| `one` | uno | One |
| `several` | varios | More than one, many too |

### codes statement_stance

| Code | Spanish label | Note |
|---|---|---|
| `affirms` | afirma | Says that it is so |
| `denies` | niega | Says that it is not so |
| `conditional` | en condicional | Stands inside an "if". The speaker says neither that it is so nor that it is not. Never a suspicion or an admission |
| `questions` | pregunta | Asks whether, who or why |
| `leaves_open` | deja abierto | Tells it without saying whether it is so |
| `calls_for` | pide que sea | DIRECTS. Orders, asks for or wants it done. Says nothing about whether it is so |
| `forbids` | prohíbe | DIRECTS. Orders or asks that it is not done. A ban that somebody only tells is norm = banned |

### codes stance_record_how

| Code | Spanish label | Note |
|---|---|---|
| `same` | lo mismo | The other record rests on the same words: one thing, kept twice |
| `tells` | cuenta | This voice tells that event |

### codes statement_link

| Code | Spanish label | Note |
|---|---|---|
| `reason_for` | es razón de | The first is given as the reason of the second |
| `even_if` | aunque | The second holds although the first does |
| `instead_of` | en lugar de | The first is put in the place of the second |
| `follows` | viene después | The first comes after the second in time |
| `contradicts` | contradice | They cannot both be so |
| `explains` | explica | The first makes the second clear |
| `example_of` | es ejemplo de | The first is one case of the second |
| `more_exact_than` | es más exacto que | The first says the second with more detail |
| `compares` | compara | The one is set beside the other as alike |
| `condition_for` | es condición de | If the first, then the second. Whoever affirms it affirms the tie, and neither end |
| `purpose_of` | es el fin de | The first is what the second is done for |
| `contrasts` | contrasta | But: the one is set against the other |
| `fulfils` | cumple | The first is done in fulfilment of the second |

### codes marker_effect

| Code | Spanish label | Note |
|---|---|---|
| `weakens` | debilita | It seems, perhaps, hardly |
| `strengthens` | refuerza | In truth, a hundred times |
| `hearsay` | de oídas | Told by others, or a name only repeated |
| `contrary_to_fact` | contrario al hecho | Said of a case that the speaker holds to be false |

### codes marker_reach

| Code | Spanish label | Note |
|---|---|---|
| `stated` | seguro | It surely covers that stance |
| `open` | abierto | The words allow that it does and that it does not |

### codes unknown_mark

| Code | Spanish label | Note |
|---|---|---|
| `not_stated` | no consta | The document does not say it |
| `illegible` | ilegible | It is there and cannot be read |
| `undecided` | sin decidir | The words allow more than one answer |
| `not_read` | no leído | It is in a part that was not read or copied |

### codes rule_response

| Code | Spanish label | Note |
|---|---|---|
| `accepts` | la acepta | Leaves the rule standing: obeys it, says that it does not reach them, or begs for milder treatment. accepts_how says which. Ibáñez: conversa |
| `honours_not_applied` | la honra y no la aplica | Says that the order is respected or obeyed, and that it is not to be carried out here, for whatever reason. Neither obeying nor refusing. No name of Ibáñez is put on it |
| `refuses` | la rechaza | Does not comply, or turns its values round, without honouring it. Ibáñez in 1994: perversa. In 1979 that word means a game that needs the rule |
| `questions_ground` | cuestiona su fundamento | Attacks its reason, or the right to make it. Ibáñez: subversiva |
| `shows_impossible` | muestra que no se puede cumplir | Shows that nobody can obey it, or that obeying leaves one guilty anyway. Ibáñez: reversiva |
| `cannot_tell` | no se puede saber | There is an answer to a rule, and it is not clear which |

### codes rule_accepts

| Code | Spanish label | Note |
|---|---|---|
| `carries_out` | la cumple | Does what the rule orders, or helps to |
| `asks_mercy` | pide clemencia | Asks for mercy, permission or an exception, or makes the fault small |
| `outside_it` | dice que no le alcanza | Says that the rule does not reach this person or this deed |
| `other` | de otro modo | Leaves the rule standing in none of these ways |

### codes question_met

| Code | Spanish label | Note |
|---|---|---|
| `answered` | respondida | What was asked is given, also if whoever asks does not believe it, or if more is added |
| `beside` | respuesta que no viene al caso | Something is said, and what was asked is still not given |
| `cannot_say` | no sabe o no puede | They say, or the text says, that they do not know or are not able |
| `wont_say` | no quiere responder | They say, or the text says, that they do not want to answer |
| `silent` | calla | The text says that they said nothing, and speaks neither of will nor of ability |
| `not_told` | no se cuenta | The text gives no reply, and does not say that they stayed quiet. It is no silence of theirs |

### codes phrase_about

| Code | Spanish label | Note |
|---|---|---|
| `group` | del grupo | Of the group: of all or some of those who bear the name, or of something tied to them, such as their goods or what is done to them |
| `these` | de estas personas | Of several people, and not of the group |
| `person` | de una persona | Of one person, and not of the group |

### codes profile_aspect

| Code | Spanish label | Note |
|---|---|---|
| `sex` | sexo | Whether a man, a woman or several people speak |
| `rank` | condición | The standing that the text gives, in the order of its time |
| `living` | de qué vive | What they live from, in the text |

### codes profile_phase

| Code | Spanish label | Note |
|---|---|---|
| `all_through` | siempre | The same from beginning to end |
| `at_first` | al aparecer | How they first appear |
| `at_end` | al final | How they end, or who they turn out to be when the truth comes out |

### codes profile_sex

| Code | Spanish label | Note |
|---|---|---|
| `male` | hombre | A man. Also an office that only men could hold then: king, judge, soldier, priest |
| `female` | mujer | A woman |
| `group` | varias personas | Several people, or a body such as a city or a court |
| `not_stated` | no se dice | The text does not show it |
| `no_sex` | no tiene | Nobody in particular speaks: a text, an animal, the voice of a narrator |

### codes profile_rank

| Code | Spanish label | Note |
|---|---|---|
| `enslaved` | en esclavitud | Held as a slave at that moment |
| `freed` | liberto | Was a slave and is free now |
| `ruler` | soberano | King, queen, prince of a ruling house, sultan |
| `clergy` | clero | Priest, friar, nun, bishop, lay brother |
| `noble` | nobleza | Title, knight, gentleman, or a noble line told in the text. "Don" alone is not enough |
| `commoner` | pueblo llano | None of the above, and the text shows them living by trade, service, work, arms or begging, in a lesser office, or rich without nobility. Theft alone gives no rank |
| `mixed` | varias | A group whose members have different ranks |
| `not_stated` | no se dice | A person or a group, and the text shows none of these |
| `no_rank` | no tiene | Not a person: a city, a court, the voice of a narrator or a song, God, an animal, a text |

### codes profile_living

| Code | Spanish label | Note |
|---|---|---|
| `office` | cargo | Rules, judges, governs, or is paid by the crown or a town. Also whoever accuses for it |
| `arms` | armas | Soldier, captain, guard |
| `church` | Iglesia | Lives from the Church |
| `learning` | letras | Writer, poet, doctor, notary, advocate for a client, scholar |
| `trade` | comercio | Buys and sells, keeps a shop or an inn, smuggles, lends |
| `carrying` | transporte | Boat, mules, carts, messages |
| `craft` | oficio manual | Makes or repairs things |
| `land` | campo | Field or herd |
| `service` | servicio | Serves in a house or for a master. Also a foreman |
| `show` | espectáculo | Dances, sings, tells fortunes |
| `sex_trade` | vender sexo o mediar en ello | Lives from selling sex or from arranging it: whoever sells it on their own account, the go-between, whoever lives off somebody else who does. The text shows the money, the goods or the trade: to be called whore or bawd is not enough. Whoever is sold by others and gets nothing is not here: not_stated, or slave_work if enslaved, and what is done to them goes in the statements |
| `healing` | curar y asistir partos sin título | Midwife, saludadora, whoever cures with herbs, words or hands and has no title. A doctor or surgeon with a title is learning |
| `property` | rentas | Rents, an estate, inherited money |
| `begging` | limosna | Begs |
| `taking` | robo | Robbery, theft, piracy |
| `slave_work` | trabajo en esclavitud | Enslaved, and the text shows no other work |
| `kept` | en casa de los suyos | The text shows them living in the house of family or husband. To be named as a wife or mother is not enough |
| `mixed` | varias cosas | A group that lives from different things, none above the others |
| `not_stated` | no se dice | A person or a group, and the text does not show it |
| `no_living` | no tiene | Not a person, as in no_rank |

### codes judgement_matter

| Code | Spanish label | Note |
|---|---|---|
| `power` | poder | What the speaker is to those spoken of, in the act of saying these words |
| `favour` | a favor o en contra | How the speaker shows those spoken of, by these words in this place |
| `treated` | trato en la obra | How the work as a whole treats this character |

### codes judgement_power

| Code | Spanish label | Note |
|---|---|---|
| `self` | de sí mismo | Speaks of themselves, or of a group to which they belong |
| `owner` | amo | Owns them, or is their master or employer |
| `decides` | decide | Can order, judge, punish, arrest or free them, or makes law about them |
| `asks_power` | pide al poder | Accuses, reports, petitions or pleads about them before somebody who decides, for or against |
| `under` | depende | Serves them, is held by them or depends on them |
| `beside` | al lado | Lives, works, deals, loves, travels or fights beside or against them, with no power given by office |
| `tells` | cuenta | Only tells or studies: narrator, author, scholar, collector |
| `not_stated` | no se dice | The text does not show it |

### codes judgement_favour

| Code | Spanish label | Note |
|---|---|---|
| `good` | a favor | Praises, defends, pities as wronged, denies a charge, asks for something for them, or claims the name with pride |
| `bad` | en contra | Blames, insults, mocks, suspects, belittles, or gives a harmful trait or a ban as deserved |
| `mixed` | las dos cosas | Both, each in its own words, and neither only a step to the other |
| `neither` | ni lo uno ni lo otro | Names, describes or tells without praising or blaming |
| `cannot_tell` | no se puede saber | Praise and blame are both possible, and the text does not settle it |

### codes judgement_treated

| Code | Spanish label | Note |
|---|---|---|
| `well` | bien | Shown as admirable, wronged or in the right |
| `badly` | mal | Shown as harmful, ridiculous or in the wrong |
| `mixed` | las dos cosas | Clearly both |
| `neither` | ni lo uno ni lo otro | Only passes by, or has a function and no judgement |
| `cannot_tell` | no se puede saber | There are signs both ways that do not settle it |

### codes judgement_covers

| Code | Spanish label | Note |
|---|---|---|
| `whole` | la obra entera | The whole work was read |
| `part` | una parte | Only a part of the work was read, and the judgement is about that part |

### codes voice_person

| Code | Spanish label | Note |
|---|---|---|
| `is` | es | The voice is this person, this body or this character |
| `one_of` | es una de ellas | Several speak together, or a body does, and this is one of them |
| `through` | lleva la voz | Carries the words of the voice because it is their task, such as an attorney who signs the petition |
| `for` | habla por | The voice speaks in the name of this person, who does not speak here |

### codes page_counts

| Code | Spanish label | Note |
|---|---|---|
| `printed` | impresa | The number printed on the paper |
| `file` | del archivo | The order of the page inside the file that we link to, counting from 1. The number printed on the paper is another |
| `issue` | del número | The order of the page inside that issue of the newspaper, which may be longer than the file |
| `image` | imagen | An image of the archive |
| `leaf` | folio | A leaf of the document |
| `entry` | ficha | No page: the entry of the catalogue |
| `page` | página | A page, and nobody said whether it is the printed number or the order in the file |
| `other` | otra cosa | Something else: a number of a list, a chapter, words that are no number |

### codes page_how

| Code | Spanish label | Note |
|---|---|---|
| `words` | lo dice la página | The page says so: "p. 12 del PDF", "img 3" |
| `file_name` | por el nombre del archivo | The name of the file gives the printed pages that it holds, and the number fits only as one of the two. We did not open the file to see it |

### codes voice_stands

| Code | Spanish label | Note |
|---|---|---|
| `own` | voz propia | One of those whom that document or work sets apart speaks, or their husband, wife or child. It says who speaks and puts nobody in a group: whoever answers "we are no gitanos" is an own voice too |
| `for_them` | en su favor | Somebody else speaks for them because it is their task: an attorney, a protector |
| `other` | voz ajena | Somebody else speaks of them |
| `unclear` | no está claro | The document or the work does not say enough |

### codes met_told_by

| Code | Spanish label | Note |
|---|---|---|
| `text` | el texto | The clerk, a witness, the judge or the person's own reported words say how it was met |
| `reader` | quien lee | Only we see it, by setting the reply beside the question |

### codes idea_family

| Code | Spanish label | Note |
|---|---|---|
| `crime` | Delito y peligro | What the idea is about: harm done or feared, and being cleared of it. Not whether it praises or blames |
| `character` | Carácter | What the idea is about: how somebody behaves towards others. Not whether it praises or blames |
| `honour` | Honra y desprecio | What the idea is about: rank, blood, esteem and contempt. Not whether it praises or blames |
| `goods` | Bienes y trabajo | What the idea is about: what somebody has and works at. Not whether it praises or blames |
| `faith` | Fe y magia | What the idea is about: belief, devotion, curses and magic. Not whether it praises or blames |
| `freedom` | Libertad y lugar | What the idea is about: being free or not, and belonging to a place or not. Not whether it praises or blames |
| `body` | Cuerpo y talento | What the idea is about: looks, wits and skill. Not whether it praises or blames |
| `suffering` | Sufrimiento | What the idea is about: what somebody bears or fears. Not whether it praises or blames |

### codes idea

| Code | Spanish label | Note |
|---|---|---|
| `thief` | ladrón | Steals, or is said to live by it |
| `liar` | embustero | Deceives, pretends to be what they are not |
| `beggar` | mendigo | Begs |
| `idle` | ocioso | Does not work |
| `bad` | malo | Morally bad, with no more said |
| `trustworthy` | de fiar | Keeps secrets, tells the truth |
| `clever` | listo | Sharp, cunning, ahead of their years |
| `dull` | torpe | Foolish, slow |
| `fanatic` | fanático | Blind in belief |
| `free` | libre | Nobody's slave, or not bound |
| `enslaved` | esclavo | Held as a slave |
| `poor` | pobre | Lacks what is needed to live |
| `rich` | rico | Has plenty |
| `wretched` | desdichado | Unhappy, wretched, unlucky |
| `unprotected` | desamparado | Without refuge or defence |
| `outcast` | paria | Shut out, set apart |
| `noble` | hidalgo | Of noble condition |
| `low_born` | de baja condición | Of low or humble birth or condition, said as a reproach or as plain fact. Not a low deed, nor the stain of descent, nor being poor |
| `clean_blood` | limpio de sangre | Without the descent that the speaker counts as a stain |
| `unworthy` | indigno | Does not deserve something |
| `despised` | tenido en poco | Held in contempt by others |
| `rustic` | rústico | Coarse, of the country |
| `vagrant` | vagabundo | Goes from place to place with no home |
| `criminal` | delincuente | Commits crimes, with no more said |
| `bandit` | bandolero | Robs on the roads, or is outside the law |
| `harmful` | dañino | Hurts others or the kingdom |
| `rebel` | rebelde | Does not obey, defies the law |
| `infamous` | infame | Without honour |
| `tainted` | contagiado | Spoken of as a disease, an infection or a stain that passes on |
| `sorcerer` | hechicero | Works magic or tells the future |
| `honest` | honrado | Lives decently and keeps the law |
| `innocent` | inocente | Has done nothing to be punished for |
| `able` | capaz | Fit for something, such as work |
| `worker` | trabajador | Lives by their own work |
| `armed` | armado | Carries weapons |
| `ill` | enfermo | Spoken of as sick |
| `cursed` | maldito | Under a curse, damned |
| `persecuted` | perseguido | Hunted or oppressed |
| `christian` | buen cristiano | A good Christian |
| `fearful` | temeroso | Lives in fear |
| `artist` | artista | Sings, plays or creates |
| `outsider` | forastero | From elsewhere, or with no homeland |
| `loyal` | leal | Faithful, grateful or true to their own |
| `devilish` | endiablado | Of the devil |
| `apart` | vive aparte | Keeps to their own, or is kept apart |
| `murderer` | asesino | Kills, or is said to |
| `generous` | generoso | Gives freely |
| `greedy` | codicioso | Wants too much |
| `useful` | útil | Brings profit to others or to the land |
| `dirty` | sucio | Dirty |
| `suspect` | sospechoso | Not trusted |
| `drunk` | bebedor | Drinks too much |
| `fugitive` | fugitivo | Has run away |
| `impious` | impío | Against God or the Church |
| `godkiller` | deicida | Killed Christ |
| `vengeful` | vengativo | Bears grudges |
| `good` | bueno | Morally good, with no more said |
| `at_risk` | en peligro | Lives in danger, or with their life at stake |
| `beast_or_thing` | animal o cosa | Called a dog, another animal or a thing, or likened to one |
| `property` | tratado como propiedad | Sold, given, returned, priced, shared out or listed as goods, with no figure of speech. Words that both sell somebody and liken them to an animal take both ideas |
| `equal` | igual | As much a person as anybody, or of the same worth |
| `beautiful` | hermoso | Fair of body or face |
| `brave` | valiente | Has courage |
| `admired` | admirado | Held up for admiration or envy |

### codes pass_section

| Code | Spanish label | Note |
|---|---|---|
| `words` | ¿Qué dice el texto, palabra por palabra? ¿Qué se leyó y qué no? | What does the text say, word for word? What was read, and what was not? |
| `paper` | ¿Quién escribió el documento, lo pidió, lo publicó o lo guarda? | Who wrote the document, asked for it, published it or keeps it? |
| `about_paper` | ¿Dice alguien que el documento es copia, falso o de otra fecha? ¿Qué documentos cita o en cuáles se apoya? | Does anybody say that the document is a copy, forged or misdated? Which documents does it cite or rest on? |
| `people` | ¿Quién aparece, con nombre o descrito, también testigos, escribanos, vecinos o niños, y con qué nombres? | Who is named or described, also as witness, clerk, neighbour or child, and under which names? |
| `life` | Nacimiento, bautismo, edad, matrimonio, muerte; ¿de dónde vienen y de dónde son vecinos? | Birth, baptism, age, marriage, death; where they come from and where they are vecinos? |
| `journeys` | ¿Dónde vivieron, estuvieron, fueron o pasaron, en qué orden, cuánto tiempo y por qué? | Where did they live, stay, go or pass, in which order, for how long and why? |
| `kin` | ¿Quién es padre, madre, cónyuge, hijo, padrino o tutor de quién? ¿Quién vive con quién? | Who is whose father, mother, spouse, child, godparent or guardian? Who lives with whom? |
| `ties` | ¿Quién es amo, patrono, maestro o socio de quién, a quién acusa, con quién se le liga? | Who owns, employs, teaches, trades with, accuses or is tied to whom? |
| `work` | ¿En qué trabajan? ¿Qué otros oficios se nombran? | What do they work at? Which other trades are named? |
| `goods` | ¿Qué sumas, precios, jornales, deudas, casas y bienes, y quién paga? | Which sums, prices, wages, debts, houses and goods, and who pays? |
| `body` | ¿Lengua, aspecto, ropa, salud, costumbres, vivienda, hambre, si firman o leen? | Language, looks, dress, health, custom, housing, hunger, whether they sign or read? |
| `group_names` | ¿Qué nombre de grupo se da a quién, quién lo da y con qué palabra? ¿Lo rechaza alguien? ¿Con qué motivo? | Which name of a group is given to whom, by whom, in which word? Does anybody refuse it? For what reason? |
| `group_basis` | ¿Qué hace que alguien sea uno de ellos, para quien habla? ¿O nadie lo dice? | What makes somebody one of them, for whoever speaks? Or does nobody say it? |
| `group_traits` | ¿Qué se dice que son o hacen quienes llevan el nombre? ¿Lo niega alguien? | What are those who bear the name said to be or to do? Does anybody deny it? |
| `group_follows` | ¿Qué debe seguirse, o se ordena, por llevar el nombre? | What must follow, or is ordered, because of the name? |
| `gender` | ¿Qué liga el texto a ser mujer u hombre? | What does the text tie to being a woman or a man? |
| `events` | ¿Qué pasó, dónde y cuándo, quién intervino y cómo? ¿Hay dos versiones? ¿Sale alguien de la esclavitud o del cautiverio, y de qué modo? ¿Muere alguien mientras lo tienen encerrado? | What happened, where and when, who took part and how? Are there two versions? Does anybody get out of slavery or captivity, and in what way? Does anybody die while held? |
| `effects` | ¿Qué cambió cada decisión o suceso para un grupo? ¿Tuvo efecto en otro lugar? | What did each decision or event change for a group? Did it have its effect somewhere else? |
| `case` | ¿Quién lo empezó y qué se jugaba? ¿Cargo, ley aplicada, prueba, amenaza, decisión, final, pena, daño? | Who began it and what was at stake? Charge, law applied, proof, threat, decision, ending, punishment, harm? |
| `rules` | ¿En qué leyes, privilegios o costumbres se apoya alguien? | Which laws, privileges or customs does somebody lean on? |
| `sizes` | ¿Cuántas personas, casas, lugares o días? | How many people, houses, places or days? |
| `institutions` | ¿Qué juzgado, consejo o parroquia hizo qué, por medio de qué oficio? ¿Qué podía hacer y de quién dependía? | Which court, council or parish did what, through which office? What could it do, and whom did it answer to? |
| `places` | ¿Qué otro nombre tiene aquí un lugar, cómo está escrito, y de qué era parte o de quién dependía? | What other name does a place have here, how is it written, and what was it part of or subject to? |
| `time` | ¿Cuenta el documento los días o los años de otra manera? ¿Se dijo mucho después del hecho? | Does the document count days or years otherwise? Was it said long after the fact? |
| `links` | ¿Qué suceso o afirmación sigue, responde, revoca, repite o contradice a otro? | Which event or statement follows, answers, revokes, repeats or contradicts another? |
| `testimony` | ¿Quién declara, por quién, a quién se lo oyó, en qué acto, y hablaba con libertad? | Who testifies, for whom, from whom did they hear it, in which act, and were they free to speak? |
| `arguments` | ¿Qué razones se dan a favor o en contra, y quién las contesta? | Which reasons are given for or against, and who answers them? |
| `sayings` | Descompuesto: ¿quién dice qué a quién, dentro de las palabras de quién, y lo afirma, lo niega, lo pregunta o lo ordena? | Taken apart: who says what to whom, inside whose words, and do they affirm it, deny it, ask it or order it? |
| `questions` | ¿Qué preguntas se hacen y cómo se responde a cada una? ¿Hay algún silencio? | Which questions are asked, and how is each one met? Is there a silence? |
| `implied` | ¿Qué dan a entender las palabras sin decirlo? ¿Qué dejan abierto? | What do the words hint at without saying it? What do they leave open? |
| `voices` | ¿Quién es cada voz, en las dos lenguas? Si habla de varios grupos, ¿de qué lado está en cada uno? ¿Su sexo, rango y medio de vida? | Who is each voice, in both languages? If it speaks of several groups, on which side is it for each? Their sex, rank and living? |
| `judged` | ¿Tiene quien habla poder sobre aquellos de quienes habla? ¿Les favorecen las palabras? ¿Bajo qué grupo e idea va cada frase? | Does the speaker have power over those spoken of? Do the words favour them? Under which group and idea does each phrase go? |
| `doubts` | ¿Quién puede ser la misma persona? ¿Qué lugar, lazo o lectura es dudoso, y qué otra cosa podría ser? | Who may be the same person? Which place, tie or reading is doubtful, and what else could it be? |
| `no_field` | ¿Qué cuenta el texto que no tiene campo? | What does the text tell that has no field? |
| `the_work` | ¿Qué obra es, de quién, de qué clase, y dice ser verdad? | Which work is it, by whom, of which kind, and does it claim to be true? |
| `characters` | ¿Quién aparece, y lo presenta la obra como real? | Who appears, and does the work show them as real? |
| `episodes` | ¿Qué pasa, en qué orden y dónde? | What happens, in which order and where? |
| `portrayals` | ¿Qué se dice de alguien por el grupo, o del grupo, y quién lo dice? | What is said of somebody because of the group, or of the group, and by whom? |
| `portrayed_traits` | ¿Qué rasgos se dan al grupo y cuáles se niegan? | Which traits are given to the group, and which are denied? |
| `portrayed_basis` | ¿Qué hace que un personaje sea del grupo, para quien habla? | What makes a character one of the group, for whoever speaks? |

### codes pass_answer

| Code | Spanish label | Note |
|---|---|---|
| `filled` | rellenado | The text says something about this, and it was entered |
| `nothing` | aquí no hay nada | Somebody looked, and the text says nothing about this |
| `not_done` | sin hacer | Somebody read the text and did not look for this. why_en says why |
| `not_asked` | sin preguntar | Only in the view v_reading_pass: nobody has answered for this text. The question may be newer than the reading |

### codes left_out

| Code | Spanish label | Note |
|---|---|---|
| `no_statement` | nadie dice nada | A heading, a date, an address, a signature, a page number: words that affirm, deny, ask or order nothing |
| `list` | una línea de una lista | A roll, a census, an inventory: every line says the same of somebody else. The heading and one line are taken apart, and like names that passage |
| `repeated` | las mismas palabras otra vez | Another copy or reading, or a formula that comes back, of a passage that was taken apart. like names it |
| `illegible` | no se lee lo bastante | Too damaged or doubtful to know who says what |

### codes groups

| Code | English | Spanish | What it means here | What it does not include |
|---|---|---|---|---|
| `COM.AGOTE` | Agotes, cagots | Agotes, cagotes | People set apart under the names agote, cagot, capot and similar on both sides of the western Pyrenees. | Not people with leprosy, and not carpenters as such. Putting them under one heading does not claim that all these names cover one population. Agote and Capot are also surnames. |
| `COM.XUETA` | Chuetas, xuetes | Chuetas, xuetes | People of Mallorca set apart as belonging to the families of the Calle del Sagell, whether or not the source uses the word chueta. | Not a religion and not proof of judaizing. Not every converso of Mallorca. Never assigned from a surname alone. |
| `COM.GITANO` | Gitanos | Gitanos | People whom a source calls gitano (the Spanish word for Roma people), egipciano or a related name, or who claim or reject it. | Not itinerants or quinquilleros in general. A denial is recorded as a denial. The name covers different legal situations across the centuries. |
| `COM.MERCHERO` | Mercheros, quinquis | Mercheros, quinquis | People whom a source calls merchero or quinqui as the name of a group, or who use it of themselves. | Not everybody who sold or mended metalware (they are in “Quinquilleros, quincalleros”), and not a claim that the group already existed. |
| `COM.VAQUEIRO` | Vaqueiros de alzada | Vaqueiros de alzada | People of the mountains of Asturias whom a source calls vaqueiros, usually households that moved with their herds. | Not any cowherd: the source must use the word as the name of a people or set them apart from the villagers. |
| `COM.PASIEGO` | Pasiegos | Pasiegos | People of the Pas valleys of Cantabria, called so by a source. | Not every pedlar or wet nurse from the north. |
| `COM.MARAGATO` | Maragatos | Maragatos | People of the Maragatería, in León, called so by a source; many were carriers. | Not every carrier. |
| `COM.BAD_BLOOD` | Lineage said to be stained | Linaje dicho manchado | People whose lineage a source calls stained, bad or not clean, without saying of what. | The words record an insult or a suspicion of others. They say nothing about real descent. If the source says of what, use that group. |
| `COM.OTHER` | Another community set apart | Otra comunidad señalada | People whom a source sets apart as a community under a name that is not in this list. The word is in term. | Not a trade or a legal status. |
| `REL.JEW` | Called Jews | Llamados judíos | People whom a source presents as living in Judaism. | Not converts or their descendants (see “Conversos”), nor somebody insulted as "judío" after baptism: there the stance and the speaker say that it is an insult. |
| `REL.CONVERSO` | Conversos | Conversos | People whom a source presents as converts from Judaism or their descendants. | Not an accusation of judaizing and not a statement of belief. Converts from Islam are not included. |
| `REL.JUDAIZER` | Called judaizers | Llamados judaizantes | People to whom a source gives the name judaizante, or hereje judaizante, as a name for the person. | Not the charge of judaizing: that is an offence, in charged_with or in the case. It does not say that the person kept Jewish practices. |
| `REL.MUDEJAR` | Mudéjares | Mudéjares | Muslims living under Christian rule, so called by a source or a scholar. | Not baptised people (see “Moriscos”). |
| `REL.MUSLIM` | Called Muslims | Llamados musulmanes | People whom a source presents as Muslim by religion: moro, mahometano, de seta de Mahoma. | In many papers moro names an origin or a colour, not a faith: the word is in term. |
| `REL.MORISCO` | Moriscos | Moriscos | People whom a source calls morisco or presents as baptised Muslims or their descendants. | Not unbaptised Muslims, mudéjares or North Africans. It does not mean secret Islam, which is a separate charge. Catalogues sometimes use the word where the paper does not. |
| `REL.SECRET_MUSLIM` | Called secret Muslims | Llamados moros encubiertos | People to whom a source gives a name that says that they lived as Muslims after baptism. | Not the charge itself, which is an offence (secret_islam), and not proof of belief. |
| `REL.RENEGADE` | Called renegades | Llamados renegados | People whom a source calls renegado: said to have left Christianity for Islam, often after being captured. | It is the word of those who judged them. Whether they chose it is another claim. |
| `REL.PROTESTANT` | Called Protestants | Llamados protestantes | People whom a source calls luterano, hugonote, calvinista or protestante. | Courts used luterano loosely. The charge alone is an offence (protestantism). |
| `REL.PENANCED` | People sentenced by the Inquisition | Penitenciados por la Inquisición | People on whom the Inquisition imposed a penance or sentence. | Not people only accused, and not their descendants (see “Descendants of penanced people”). It does not say for what offence. |
| `REL.BEATA` | Beatas | Beatas | People whom a source calls beata: living a religious life in the world, with or without vows. | Not nuns. |
| `REL.EMPAREDADA` | Emparedadas by vow | Emparedadas por voto | People walled in beside a church by their own vow. | Not people shut in by others: that is a harm or a stay. |
| `REL.DESCENDANT_OF_PENANCED` | Descendants of penanced people | Descendientes de penitenciados | People whom a source points to as child or grandchild of somebody sentenced by the Inquisition. | It says nothing about their own faith. |
| `LEG.ENSLAVED` | Enslaved people | Personas esclavizadas | People held as property under the law of their time, during the period the source shows it. | Not freed people (see “Freed people”), captives or galley convicts. It says nothing of colour, origin or faith, which are recorded apart. |
| `LEG.FREED` | Freed people | Personas liberadas | People who had been enslaved and whom the source shows as free: horro, liberto, ahorrado. | Not somebody still claiming freedom. |
| `LEG.CAPTIVE` | Captives | Cautivos | People taken in war or at sea and held for ransom, exchange or sale. | When the source shows them held as property, they are in “Enslaved people”; both can be true at different dates. |
| `LEG.GALLEY_CONVICT` | Galley convicts and forced labourers | Galeotes y forzados | People shown serving a sentence at the oar, in mines, arsenals or presidios. | Not people only sentenced to it: that is a penalty. |
| `LEG.BANISHED` | Banished people | Desterrados | People shown living under banishment. | Not people only sentenced to it: that is a penalty. |
| `LEG.EXPELLED` | Expelled as part of a group | Expulsados como grupo | People made to leave because a measure reached the whole group. | Not an individual sentence. |
| `LEG.FOUNDLING` | Foundlings | Expósitos | Children left to an institution or at a door, whom a source calls expósito or de la piedra, or records as such. | Expósito is also a surname: the surname alone proves nothing. If we deduce it, the speaker is researcher. |
| `LEG.WARD` | People held in encomienda or as wards | Encomendados y tutelados | People placed by law under another: Indigenous people in encomienda, children given out to serve. | Not ordinary servants on contract. |
| `LEG.PRISONER` | Prisoners | Presos | People held in custody at the time the source shows. | Not a lasting condition and not proof of guilt. Galley convicts, slaves and captives are groups of their own. |
| `LEG.FOREIGNER` | Treated as foreigners | Tratados como extranjeros | People whom a source treats as extranjero, or whose right to live or trade is questioned because they came from another kingdom. | Birth abroad alone is a native_of. Natives of the crown of Aragon could be foreigners in Castile. |
| `LEG.NOT_VECINO` | Not recognised as vecinos | No reconocidos como vecinos | People denied, or without, the legal status of vecino where they live. | Not travellers in general. |
| `ORI.NEGRO` | People called negro | Dichos negros | People whom a source calls negro, or by another word used in that sense, such as moreno, prieto or etíope. The exact word is kept in every record where somebody copied it. | Not a synonym of slave. Not a birthplace. Mulato, loro and berberisco are other words, each with its own group. Moreno as a surname is not enough. |
| `ORI.MULATO` | Called mulato | Llamados mulatos | People whom a source calls mulato or mulata. | The word of the source, not a description of ours. |
| `ORI.LORO` | Called loro | Llamados loros | People whom a source calls loro or lora, a colour word used above all for enslaved people. | Its meaning changed with place and date; we do not translate it into an origin. |
| `ORI.BERBERISCO` | Said to come from Barbary | Dichos de Berbería | People whom a source calls berberisco, or moro de Berbería, by origin. | Not a faith: that is “Called Muslims”. Moro alone, without a place, does not enter here. |
| `ORI.TURCO` | Called turco | Llamados turcos | People whom a source calls turco: subjects of the Ottoman sultan, or taken for such. | Courts and captors also used it for any Muslim from the sea. |
| `ORI.INDIGENOUS` | Indigenous people of the Americas, the Philippines and the Pacific | Indígenas de América, Filipinas y el Pacífico | People whom a source calls indio, or by the name of an Indigenous people or office, such as cacique. The exact word is in term. | It gathers very different peoples because the papers did. Never count them as one people. |
| `ORI.CANARIAN` | Indigenous Canarians | Indígenas canarios | People whom a source calls canario, guanche, gomero or similar, as native of the islands before the conquest or their children. | Not later settlers of the islands. |
| `ORI.ARMENIAN` | Called Armenians | Llamados armenios | People whom a source calls armenio. | Some used the name to ask for alms or licences; the claim says who gives it. |
| `ORI.GREEK` | Called Greeks | Llamados griegos | People whom a source calls griego or greciano. | Greciano also served for groups later called gitanos; one word does not prove the other. |
| `ORI.OTHER` | Another origin or colour stated | Otro origen o color dicho | People marked by an origin or a colour that is not in this list. The word is in term. | It is a drawer, not a group: never count its people together. |
| `OCC.QUINCALLERO` | Quinquilleros, quincalleros | Quinquilleros, quincalleros | People whom a source describes by the trade of selling or mending small metalware and trinkets, in a shop or on the road. | It is a trade, not a people. It does not mean merchero or quinqui, and does not imply gitano. Pedlars called only buhoneros are a group of their own, “Pedlars”. |
| `OCC.COPPERSMITH` | Coppersmiths | Caldereros | People described by the trade of making or mending copper vessels. | Not a claim that they were itinerant or gitanos. |
| `OCC.TINSMITH` | Tinsmiths | Hojalateros | People described by the trade of making or mending tinware. | Not a people, and not necessarily itinerant: many tinsmiths had a shop. Coppersmiths (see “Coppersmiths”) are separate. |
| `OCC.PEDLAR` | Pedlars | Buhoneros | People described as selling small goods from place to place, under several words, such as buhonero or tendero ambulante. | Not a people, and not foreign by definition. This group gathers different trades, so the literal word must be read. |
| `OCC.LIVESTOCK_DEALER` | Livestock dealers | Tratantes de ganado | People described as dealing in horses, mules or other animals. | Not herders. |
| `OCC.EXECUTIONER` | Executioners | Verdugos | People who held the post of executioner or town crier with that duty. | Not everybody who carried out a sentence. |
| `OCC.TANNER` | Tanners and related trades | Curtidores y afines | People described by the trades of tanning and dressing hides. | It does not say that the trade was despised there: that needs a source. |
| `OCC.PLAYER` | Players, musicians, puppeteers | Cómicos, músicos, titiriteros | People described by the trade of acting, playing or showing in public. |  |
| `OCC.SHEPHERD` | Shepherds | Pastores | People described by the trade of herding for others or their own flocks. | Vaqueiros have their own group. |
| `OCC.DAY_LABOURER` | Day labourers | Jornaleros | People who lived from work paid by the day. |  |
| `OCC.SERVANT` | Servants | Criados y criadas | People in domestic or personal service, free, for wage or keep. | Not enslaved people in a house. |
| `OCC.LAUNDRESS` | Laundresses | Lavanderas | People described by the trade of washing clothes for others. |  |
| `OCC.MIDWIFE` | Midwives | Comadres y parteras | People described as attending births: comadre, partera, madrina. |  |
| `OCC.HEALER` | Healers without a title | Curanderos | People who cured without the title that the authorities asked for: curandero, ensalmador, algebrista. | Not licensed surgeons or physicians. The charge is an offence (unlicensed_practice, sorcery). |
| `OCC.SALUDADOR` | Saludadores | Saludadores | People called saludador, said to cure rabies with breath or saliva, often paid by town councils. |  |
| `OCC.SEX_SELLER` | Said to sell sex | De quienes se dice que venden sexo | People whom a source describes as selling sex, or calls ramera, pública, enamorada, mujer del partido. | Those words were also thrown as insults at women who did not: see who speaks and with what force. If somebody was made to do it, the harm is forced_prostitution. |
| `OCC.HOSPITAL_KEEPER` | Hospital keepers | Hospitaleros | People in charge of the daily keep of a hospital for the poor or pilgrims. | Not its patrons. |
| `OCC.SMITH` | Itinerant smiths | Herreros ambulantes | Smiths whom a source shows on the road or sets apart from the rest. | Not a settled village smith. |
| `OCC.SOLDIER` | Common soldiers and sailors | Soldados y marineros rasos | People serving in arms or at sea without command. | Not officers. |
| `MOV.ITINERANT` | Itinerant people | Itinerantes | People whose work or life a source places on the road. | Not a community, and not the legal charge of vagrancy (see “Called vagrants”). A single journey is not enough. |
| `MOV.VAGRANT` | Called vagrants | Llamados vagos | People to whom a source gives the name vago, vagamundo or malentretenido, a word with legal effects. | Not everybody who travelled (see “Itinerant people”). The charge itself is recorded as the offence of vagrancy. |
| `MOV.BEGGAR` | Beggars | Mendigos | People whom a source shows asking for alms as a way of living. | Not somebody who once received alms. |
| `MOV.FUGITIVE` | Fugitives | Huidos | People on the run from an owner, a sentence, an army or a persecution. | The charge of escaping is an offence (escape). |
| `HEA.LEPROSY` | Said to have leprosy | De quienes se dice que tienen lepra | People whom a source calls gafo, malato, leproso, or lazarino, or shows living in a leper house as sick. | It is not a diagnosis of ours: several skin diseases got the name, and the accused often denied it. |
| `HEA.MADNESS` | Said to be mad | De quienes se dice que están locos | People whom a source calls loco, furioso, falto de juicio or similar, in court, hospital or family. | Not a diagnosis. In court it could save a life or take away a voice: read who says it and in which act (said_in). |
| `HEA.DISABILITY` | Blind, mute, maimed people | Ciegos, mudos, mancos, tullidos | People whom a source describes by the lack or limit of a sense or a limb. |  |
| `HEA.PLAGUE` | Isolated in an epidemic | Apartados en una epidemia | People shut in, removed or refused entry because of an epidemic, sick or not. |  |
| `HEA.HOSPITALISED` | Poor patients in hospital | Pobres enfermos en hospital | People recorded as patients in a hospital for the poor. |  |
| `HEA.BUBAS` | Said to have bubas | De quienes se dice que tienen bubas | People whom a source says to have bubas or mal francés. | Not a diagnosis of ours. |
| `GEN.SODOMY` | Called sodomites | Llamados sodomitas | People to whom a source gives the name sodomita, puto or similar, as a name for the person. | Not the charge, which is an offence (sodomy), and never a modern sexual identity. |
| `GEN.BIGAMY` | Called twice married | Llamados casados dos veces | People to whom a source gives the name bígamo or casado dos veces, both living. | Not the charge, which is an offence (bigamy). |
| `GEN.CONCUBINAGE` | Called manceba or amancebado | Llamados mancebas o amancebados | People to whom a source gives the name manceba, amancebado, amiga, for living as a couple without marriage. | Not the charge, which is an offence (concubinage). The tie itself is partner_of. |
| `GEN.ILLEGITIMATE` | Called illegitimate | Llamados ilegítimos | People whom a source calls bastardo, natural, espurio or similar, for the marriage of their parents. |  |
| `DIS.SORCERY` | Called sorcerers or witches | Llamados hechiceros o brujos | People to whom a source gives the name hechicera, bruja, sorgina, encantador or similar, as a name for the person. | Not the charge, which is an offence (sorcery, witchcraft), and not people said to be bewitched (hechizados): those are the supposed victims. |
| `DIS.PROPOSITIONS` | Known for forbidden words | Señalados por proposiciones | People whom a source names by the things against the faith that they are said to have said. | Not the charge, which is an offence (propositions). Seldom a name for a person: check before using it. |
| `DIS.BLASPHEMY` | Called blasphemers | Llamados blasfemos | People to whom a source gives the name blasfemo or renegador. | Not the charge, which is an offence (blasphemy). |
| `DIS.AGERMANADO` | Agermanados | Agermanados | People whom a source calls agermanado, or punishes as part of the Germanías of 1519 to 1523. |  |
| `DIS.COMUNERO` | Comuneros | Comuneros | People whom a source calls comunero, or punishes as part of the Comunidades of 1520 and 1521. |  |
| `DIS.BANDIT` | Called bandits | Llamados bandoleros | People to whom a source gives the name bandolero, bandido, salteador or similar. | In Catalonia, Valencia and Mallorca bandolero could mean a member of a noble faction. The charge is an offence (highway_robbery). |
| `DIS.REBEL` | Called rebels | Llamados rebeldes | People to whom an authority gives the name rebelde, faccioso, insurgente or similar. | It is the word of the side that wrote the paper. The charge is an offence (rebellion). Rebelde can also mean absent from a trial. |
| `POV.POOR` | Said to be poor | Dichos pobres | People whom a source calls pobre, or who are declared so by an authority. | Pobre was also a legal claim to avoid costs and a word of pity: see who says it and for what. We never deduce it. |
| `POV.ORPHAN` | Orphans | Huérfanos | Children whom a source shows without one or both parents and in need of keep, guardianship or placement. |  |
| `HEA.SIMPLE` | Said to be simple | Dichos simples | People whom a source calls simple, tonto or fatuo. | Not a diagnosis. People called loco or sin juicio are in “Said to be mad”. |
| `DIS.ALUMBRADO` | Called alumbrado or iluso | Llamados alumbrados o ilusos | People whom a source calls alumbrado, iluso or feigned saint. | It does not say that visions were feigned. Not every beata. The charge alone is an offence, not a group. |
| `REL.HERETIC` | Called heretic | Llamados herejes | People whom a source calls heretic without saying more. | It does not say what the person believed. If the source names a kind, the person goes in the group of that kind. |
| `GEN.PROCURESS` | Called procuress or go-between | Llamadas alcahuetas o terceras | People whom a source calls alcahueta or tercera. | The charge alone is an offence, not a group. |
