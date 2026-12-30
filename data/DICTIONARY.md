# What is in this public copy

`marginalia-public.sqlite` holds the same rows as `tables/*.jsonl`, with views and indexes. Every person appears with the names that the documents give. `text_state` says whether the text of a passage is here, or was left out because it belongs to a modern edition or study.

Two cautions before counting: this is what we have read, not a sample of the past; and a name in `groups` or `v_group_claims` is what somebody called somebody.

## Identifiers

The same thing has the same identifier in every copy, also when its texts change. When two records are found to be one person, event, collective or place, the old identifier leads to the new one in `redirects`. What is withdrawn as a mistake disappears.

## How to search a name in any spelling

`names.search_key`: small letters, no accents, one space between words. `names.loose_key` puts old spellings together. To compare, do the same to what the reader types: first small letters without accents, with ç read as z; then these replacements, in this order; then double letters become one.

```
ph\b  ->  ''
ph  ->  'f'
th  ->  't'
ss  ->  's'
ll  ->  'l'
nn|ny  ->  'n'
rr  ->  'r'
qu(?=[ei])  ->  'k'
q  ->  'k'
c(?=[ei])|z|ç  ->  's'
c(?!h)  ->  'k'
x|g(?=[ei])|j  ->  'i'
y  ->  'i'
v|u(?=[aeio])  ->  'b'
(?<!c)h  ->  ''
ii  ->  'i'
\b(de|del|la|las|los|el|y|i|dit|dicho)\b  ->  ''
```

For example: "Joseph Cortés" gives `iose kortes`; "Ximénez" gives `imenes`; "Catharina Bonnín" gives `katarina bonin`; "Hernández" gives `ernandes`. It finds candidates; it proves nothing.

## actors

Everybody and every body that a claim can speak of, in one list: people, and collectives of every kind, from the women of a street to a royal council. An actor is whoever can do something, suffer something, own something or be spoken of. The word is that of the study of networks, and not the trade of the stage. A summary worked out from the claims. kind and form say what each one is. Some fields are only for people, or only for collectives: there, empty means that it does not apply, and never that it is unknown. Never add the two kinds: a parish is not one more human being

- `id`: Identifier: P-… for a person, C-… for a collective
- `kind`: person or collective
- `form`: What sort of actor it is. A program works it out from kind, from type and from whether the body is described as an institution
- `label`: What to show. Of a person, the name, or a description in square brackets for people without a name. Of a collective, its description in Spanish, ours
- `label_en`: The same in English, if it is not only a name. Empty = show label
- `label_status`: How the English label was made: machine or reviewed. Empty = there is none, or we do not know who wrote it
- `name`: Name as best known; empty if the source gives none. Only for people: empty for a collective, because it does not apply
- `sex`: Of a person, the working index of sex, taken from how sources class them; "disputed" when claims with predicate sex disagree or say that it changed. Of a collective, male, female or mixed. Empty = not recorded
- `level`: Why we follow it: as a main subject, as somebody connected, or as background. It says nothing about being marginalised
- `study`: Reading campaigns through which it came in. It says what we were reading, never what the person or the group was. Empty for background
- `groups`: Names of groups applied to it and how: affirmed_by_self, self_under_coercion (only under duress), attributed, reported_only, compared (only likened to them), disputed, overruled, denied, doubted, analytical (only we or modern scholars say it)
- `active_from`: First date at which a source places it in life, or shows the collective acting
- `active_to`: Last date at which a source does so. Never after death_to
- `verification`: Best reading behind it: reread (a comparison is recorded), image, htr_ocr or indirect
- `n_sources`: Different sources behind the claims about it
- `disputed`: 1 if some claim about it is disputed
- `summary_es`: Short summary in Spanish (the original). Written by us
- `summary_en`: Its English translation
- `life_story_es`: Life story in Spanish (the original). Written by us from the claims
- `life_story_en`: Its English translation
- `translation_status`: Of the summary and the story: machine or reviewed; empty if there is no translation
- `not_to_confuse_with`: Similar people or bodies that are another
- `birth_from`: Earliest possible birth date. Only for people: empty for a collective, because it does not apply
- `birth_to`: Latest possible birth date. Only for people: empty for a collective, because it does not apply
- `birth_basis`: documented, baptism, computed (from stated ages), computed_ages_disagree, before_baptism. Only for people: empty for a collective, because it does not apply
- `death_from`: Earliest possible date of death. Only for people: empty for a collective, because it does not apply
- `death_to`: Latest possible date of death. Only for people: empty for a collective, because it does not apply
- `death_basis`: Force of the claim that gives the death: recorded, alleged…. Only for people: empty for a collective, because it does not apply
- `life_id`: The joined life this record belongs to, if any. To count human beings, count COALESCE(life_id, id) where kind is person: the records of one life are then one. Only for people: empty for a collective, because it does not apply
- `type`: Kind of collective, as our records class it. Only for collectives: empty for a person, because it does not apply
- `place`: Where the collective is or was, by its name today. The places of a person are in stops. Only for collectives: empty for a person, because it does not apply
- `place_id`: Place located. Only for collectives: empty for a person, because it does not apply
- `date_text`: When the collective is described, as entered. When it is seen acting is in active_from and active_to. Only for collectives: empty for a person, because it does not apply
- `date_from`: Earliest date of the description. Only for collectives: empty for a person, because it does not apply
- `date_to`: Latest date of the description. Only for collectives: empty for a person, because it does not apply
- `source_id`: Source of the description. Only for collectives: empty for a person, because it does not apply
- `standing`: 1 if it can be counted. Only for collectives: empty for a person, because it does not apply
- `institution_kind`: What kind of institution. Empty = nobody has described it as one. Only for collectives: empty for a person, because it does not apply
- `institution_unit`: One body, or a whole that we cannot tell apart. Only for institutions: empty for the rest, because it does not apply
- `institution_note_es`: Note about the institution, in Spanish. Only for institutions: empty for the rest, because it does not apply
- `institution_note_en`: Its English translation. Only for institutions: empty for the rest, because it does not apply

## argument_links

Which argument answers, settles or repeats which other.

- `id`: Identifier AL-…
- `from_id`: The later argument
- `to_id`: The argument that it answers, decides on or takes up
- `kind`: What it does with the other
- `basis`: Whether the document itself ties them, or a reader did
- `found_by`: How many independent readers found it, 1 or 2
- `note_es`: Note, in Spanish

## argument_readings

What an argument does, and not only what it says. A proposal of a reader, with what speaks against it. Only a person can accept it.

- `id`: Identifier AR-…
- `argument_ids`: The arguments that it rests on
- `level`: What the reading can lean on
- `does_es`: What it does, in Spanish
- `does_en`: The same, in English
- `against_es`: What speaks against the reading
- `against_en`: The same, in English
- `would_disprove_es`: What would show that it is wrong
- `would_disprove_en`: The same, in English
- `reader`: Who proposes it
- `read_on`: When
- `state`: Whether a person has accepted it
- `checked_by`: The person who accepted or rejected it
- `checked_on`: When

## argument_texts

One occasion on which somebody gives reasons: a claim, an answer, a ruling, a petition. docs/ARGUMENTS.md explains how the four tables of arguments are made and what they cannot show.

- `id`: Identifier AT-…
- `batch`: File it came in
- `position`: Order in the file: the order in which the document gives them
- `source_id`: The document
- `images`: The images of the document where the text is
- `speaker_label`: Who speaks, as a name or a description
- `speaker_persons`: Identifiers of the speakers who have a record
- `composed_by`: Who chose the words
- `reaches_us`: Whether the text itself is there, or somebody else reports it
- `kind`: Kind of text
- `for_whom`: On whose behalf
- `to_whom`: To whom
- `date_text`: When, as we write it
- `date_from`: Earliest date
- `date_to`: Latest date
- `place`: Where, in words
- `place_id`: Where, if the place is in our list
- `answers`: Identifiers of the texts that it replies to or decides on
- `reasons`: Only for decisions read whole: whether they give reasons. Nobody guesses a reason that is not given
- `discourse`: In what setting the words were used: not the trade of the speaker, nor the kind of book where we read them. Empty until somebody has read the text for it
- `discourse_sure`: How clear the setting is, 1 to 3
- `discourse_why_es`: Why this setting, in Spanish
- `discourse_why_en`: The same, in English
- `asks_es`: What the speaker wants, in Spanish
- `asks_en`: The same, in English
- `note_es`: Note, in Spanish
- `note_en`: Its English translation

## arguments

One reason, claim, denial, request or order that turns on somebody belonging to a group, with the exact words. It is always somebody's, and never a fact about a person or a group. It gives nobody a name, and their number measures nothing.

- `id`: Identifier AG-…
- `batch`: File it came in
- `position`: Order in the file: the order in which the document gives them
- `text_id`: The occasion on which it was said
- `source_id`: The document
- `image`: The image of the document
- `words`: The exact words, letter by letter
- `gist_es`: A paraphrase in one plain sentence. It only helps to read the words
- `gist_en`: The same, in English
- `group_named`: The name that the text uses for the group, as it writes it. Empty if it names none
- `kind`: What the reason rests on
- `side`: For or against those to whom the name is applied, in this dispute
- `act`: What the speaker does with it
- `even_if`: 1 if it is said only for the sake of argument ("even if he were a gitano"). Never an admission
- `sure`: 1 to 3: how clear it is that the words say this
- `found_by`: How many independent readers found it, 1 or 2
- `differences`: Where two readers did not agree, both answers
- `note_es`: Note, in Spanish

## basis_readings

Which mentions of a group were read to find on what basis it is defined, and what the reading gave, also when the words do not say. One row for each mention. It is the total against which group_bases can be counted: a mention without a row here has not been read for this.

- `claim_id`: The claim in which the group is named
- `event_id`: The event in which it is named, such as a law
- `argument_id`: The argument in which it is named
- `source_id`: The document
- `group_code`: The group, by our code
- `group_named`: The name that the speaker uses, as written
- `result`: said, silent or unclear
- `words_seen`: How much was read to say so
- `same_words_as`: Another claim resting on the same words, where the rows of group_bases stand. Several people named in one line share one ground: count it once
- `found_by`: How many independent readers read it
- `note`: Note

## cases

Charges, endings, punishments and harms in one list: the view v_cases, saved.

- `measure`
- `code`
- `amount`
- `quantity_min`
- `quantity_max`
- `unit`
- `detail`
- `joint`
- `derived`
- `words`
- `our_words`
- `who_id`
- `who_kind`
- `sex`
- `event_id`
- `event_found_by_us`
- `date_from`
- `date_to`
- `office`
- `office_basis`
- `papers_of`
- `claim_id`
- `source_id`
- `page`
- `status`
- `standing`
- `modality`
- `speaker`
- `voice`
- `stance`

## characters

Those who appear in a work. Never persons of the database.

- `id`: Identifier CH-…
- `batch`: File it came in
- `position`: Order in the file
- `work_id`: The work
- `name`: Name as the work gives it, or a description
- `other_names`: Other names in the work
- `kind`: Invented, or a real person put into a fiction
- `sex`: As the work presents them
- `age`: Age, in the words of the work
- `groups`: The groups that the work gives them: {code, word, said_by, passage_id}
- `summary_es`: Who they are in the work, in Spanish. Ours
- `summary_en`: The same, in English
- `pages`: Where they appear
- `turns_out_es`: What the work reveals at the end, in Spanish
- `turns_out_en`: The same, in English
- `real_actor_id`: The person or the one particular collective of the database that they are taken from. Only a pointer: what the work tells never enters that record, and a pointer to a collective says nothing about any of its members. A whole people is not a collective: it goes in groups
- `real_person_id`: The same if it is a person; empty for a collective
- `real_person_basis_es`: Who makes the identification, and how sure it is

## claim_codes

Household, housing, tax status, literacy, hunger, what a speaker says about consent, and what a proof was. No row means not recorded.

- `claim_id`: Claim it details
- `code`: Situation
- `figure`: Figure, for household.size
- `words`: Words of the source, if given

## claim_links

How one claim depends on another.

- `claim_id`: Claim
- `relation`: Superseded by, rests on, rival of, same statement
- `other_id`: The other claim

## claim_trades

Trades that can be counted. The wording of the source stays in claims.value; this is our sorting of it, and one wording can give several. A trade with no row here is one that no rule knows: it is not "no trade".

- `claim_id`: Claim of predicate occupation
- `code`: Kind of trade, ours
- `basis`: Who sorted it

## claims

The centre of the database. One row = one source says one thing about a person, an event or a collective. Claims that turn out false stay, marked.

- `id`: Identifier H-…. Given once and never changed, even if the claim is corrected
- `subject`: Who or what the claim is about
- `predicate`: What is said: a property (age, occupation), a tie (mother_of), a part in an event, or a statement about an event or collective. Read it as: subject IS predicate object
- `object`: The other person, event or collective, if any
- `value`: The content: free text in Spanish, in our words, or a code (see each predicate)
- `term`: The word of the source for it, found inside a quotation of the report
- `term_unconfirmed`: A word offered as the source's that does not appear inside any quotation. Do not count it as vocabulary of the period
- `contrast`: The opposite word, when somebody denies a name: term "converso", contrast "cristiano viejo"
- `sort_date`: Middle of the range, or the sort_date of the event. Only for putting things in order
- `tie_kind`: On tied_to: kind of tie. On father_of and mother_of: birth, adoptive, foster or step; empty = not stated
- `date_text`: Date of the FACT, as entered
- `date_from`: Earliest date
- `date_to`: Latest date
- `date_kind`: What a range means
- `date_end`: End, as entered
- `date_end_to`: Latest end
- `date_said`: When it was said, if that is not the date of the fact
- `said_from`: Earliest date on which it was said
- `said_to`: Latest date
- `date_as_written`: The date as the document gives it, when it counts the year or the days otherwise. date is then the same day in OUR reckoning (year from 1 January)
- `calendar`: How the document counts, when it is not the ordinary way. It explains date_as_written: date is already converted
- `date_basis`: How the date is known. Empty = whoever entered it did not say
- `sequence`: Order in the speaker's own account, when the stays have no dates, or of the stops of a journey
- `presence`: On was_in, resides_in and stays_in: what the source says about being there. Empty = simply that they were, or lived, there
- `journey`: Name shared by the stops of ONE journey that the source tells. Without it, two places are joined only by us, in order of date
- `duration`: How long, as told: "doce años"
- `place_words`: The place as the document writes it
- `place_text`: The place by its name today, or the clearest name we can give
- `place_id`: Place located. Empty if there are rival places: see place_readings
- `place_confidence`: 0 to 100: is it that place? Empty = no doubt was recorded. 50 = the reader marked the place as doubtful: it keeps its place_id, so show the doubt beside it
- `source_id`: Source; empty only for ties we infer
- `page`: Page, folio or image
- `method`: How the source was read
- `reading_confidence`: 0 to 100: is the text read correctly? Empty = the reader did not say
- `interpretation_confidence`: 0 to 100: is the meaning right? Empty = the reader did not say
- `modality`: With what force it is said
- `speaker`: Who says it
- `speaker_id`: The speaker, if in the database: a person, or an office
- `speaker_name`: The speaker in words, if not. "not named in the report" = somebody looked
- `on_behalf_of`: For whom the speaker speaks (a lawyer, a guardian): identifier or words
- `coercion`: Whether the speaker was under duress. Empty = nobody noted it
- `stance`: Whether the speaker affirms, denies, doubts… Where assumed names it, "affirms" was supplied by the program: show it as stance_shown of v_group_claims does
- `grounds`: Reasons the speaker gives for the name or the charge
- `said_in`: The act in which it was said: the hearing, the petition, the sentence
- `decided_by`: Who decided or ordered it: identifier of an office or person, or words
- `basis`: On ties: written in the source or inferred by us. Also "inferred" on other claims that we deduce
- `probability`: 0 to 100, for inferred ties and for doubts about identity. Empty = no estimate
- `arguments`: Arguments for and against
- `status`: Whether it stands, and if not, whose word or error it was
- `undermined`: Why its support has fallen, if it has
- `standing`: 1 if it can be counted. 0 if it was our error, was superseded or overruled, lost its support, or is only a question. USE THIS TO FILTER
- `evidence`: What the claim rests on in the source layer
- `reason`: Why it was corrected, refuted, superseded or overruled
- `alternative_reading`: Another possible reading
- `assumed`: Fields the reader left out and the program filled: modality, stance, place_role, speaker_id… A default, not a reading
- `made_by`: Reader, builder (from the block of an event or collective) or decision
- `voice`
- `why`: Why they moved, stayed or left, according to the speaker of the claim, in our words. Empty = nobody says it, or nobody noted it
- `heard_from`: From whom the speaker heard it: identifier or words

## corrections

Errors found and corrected, with their cause.

- `about`: What it corrects: a person, event, collective, source (F-) or claim (H-)
- `what`: What was wrong
- `before`: Before
- `after`: After
- `cause`: Cause
- `reason`: Reason
- `corrected_on`: Date

## entities

Every person, event and collective in one list, so that any claim can point to any of them.

- `id`: Identifier: P- person, E- event, C- collective. If two are joined, the one that was public first stays, and records or versions says where the other went
- `kind`: person, event or collective
- `label`: Name, title or description to show

## episodes

What happens in a work, in order. Never events of the database.

- `id`: Identifier EP-…
- `batch`: File it came in
- `position`: Order in the file
- `work_id`: The work
- `story_order`: Order in the story
- `title_es`: Title, in Spanish. Ours
- `title_en`: The same, in English
- `what_es`: What happens, in Spanish. Ours
- `what_en`: The same, in English
- `by_ids`: Characters who do it
- `to_ids`: Characters to whom it is done
- `acts`: What kind of act, with the codes used for real events, so that both can be compared and never added
- `place`: Place, as the work gives it
- `place_kind`: Whether the place exists
- `place_role`: Whether the scene happens there or is only told
- `place_id`: The place in our list, only if it is real. For a map of its own
- `story_time`: Time inside the story. Never a date of history
- `pages`: Where in the edition
- `passage_ids`: Passages that tell it

## event_groups

Index of the groups that an event touches, for finding events. It is not a statement by a source: for who applied a name to whom, use v_group_claims.

- `event_id`: Event
- `group_code`: Group
- `basis`: participant (somebody who takes part carries the name), impact (the event is aimed at the group), absence (the source says they were NOT there), our_reading, or named_in_its_papers (nobody put the group on the event: the program took it from a document of this event that gives the name to somebody it is about; never from a surname, from a scholar, from us, from a name denied or doubted, nor from what another document calls them)
- `named_by`: Whose word the name is, at best, for this event: period, period_as_reported, modern, ours, not_recorded, in_the_passage (a passage copied from the document of this event has the word, but nobody has noted who says it nor of whom) or only_in_another_paper (the period does call one of them so, but not in the documents of this event: it may be years later). ours = nobody recorded in this event says it and no copied passage has the word: the code is our reading. Show it beside every count of events by group

## event_impacts

What an event changed, for whom, and by what means.

- `id`: Identifier
- `event_id`: Event
- `group_code`: Group affected, if it was aimed at one
- `applies_to_sex`: Filled if a speaker says that the rule or harm falls on women, or on men, as such. Never our inference: that is a claim gender_reading
- `compared_with`: Who, in the words of the report, was treated otherwise in the same matter
- `domain`: Side of life affected
- `direction`: Better, worse or neither
- `mechanism`: By what means
- `grounds`: Reasons a speaker gives
- `speaker`: Who gives those reasons, or says on whom it falls
- `scope_ordered`: Reach as ordered
- `scope_documented`: Reach as documented
- `basis`: Text, documented consequence or inference
- `target`: Who or what was affected, in our words
- `agent`: Who did it, in our words
- `agent_kind`: What kind of body or person did it, as the reader found it. Empty = nobody has entered it; not_stated = the source does not say. Never guessed from the type of event. Since release 6.0.45, so older effects are empty

## event_sizes

How big each event was, by whoever says it: the view v_event_size_range, saved.

- `event_id`
- `aspect`
- `unit`
- `per`
- `sex`
- `reach`
- `lowest`
- `highest`
- `open_below`
- `open_above`
- `approximate`
- `different_figures`
- `speakers`
- `sources`
- `origins`
- `state`

## events

One event, after joining versions judged to be the same event. A SUMMARY: date, place, reality and size are claims, each with its source (occurred_on, occurred_at, reality_is, size).

- `id`: Identifier E-…
- `title_es`: Title in Spanish. Ours
- `title_en`: Title in English
- `type`: Kind of event
- `subtype`: Free detail of the kind; "requisitoria" marks a wanted notice in a gazette
- `freedom`: In what way somebody gets out of slavery or captivity here, or is refused it. Also on a lawsuit, a rule or a sale, whose type stays. Empty if the event decides nothing about that. Being let out of prison or the galleys is not entered here. Since release 6.0.100
- `date_text`: Date as entered. If versions disagree, all of them, separated by /
- `sort_date`: Middle of the range, moved where needed so that an event never comes before what it follows or answers. Only for putting things in order
- `date_from`: Earliest date in any standing version
- `date_to`: Latest date in any standing version
- `date_end_to`: Latest end
- `date_kind`: What a range of dates means; empty if the date is not a range
- `date_disputed`: 1 if versions give dates that cannot both be true
- `place`: Place, by its name today
- `place_id`: Place located
- `place_role`: What that place is: where it happened, where it was decided…
- `place_affected`: Place where it took effect, if another. If there are several, all of them, and each has its own row in v_event_places
- `place_affected_id`: That place, located. Empty if there are several
- `place_disputed`: 1 if versions give different places for the same role. See v_event_places
- `reality`: Whether it happened, was only ordered, alleged…
- `concerns`: marginalisation = a group name, a measure against a group, or one of the 17 charges for what people believed, were or how they lived (vagrancy, sodomy, bigamy, concubinage, adultery, procuring, prostitution, cross-dressing, sorcery, witchcraft, false sanctity, judaizing, secret Islam, Protestantism, propositions, blasphemy, other heresy) stands behind the event; life = none of those is recorded, though there may be another charge, such as theft or killing. Worked out by the program from what is entered, the same way for everybody. A group name counts wherever it comes from: a reader put it on the event, a measure names it, or the documents of the event use it (event_groups.basis = named_in_its_papers). So a wanted notice for a theft counts when it calls the person itinerant, and not when it only gives a trade. Until release 6.0.35 names found only in the documents did not count. Harm done to somebody is not marginalisation by itself. To find every event with a charge use offences, not this column
- `concerns_because`: Which reasons put the event under marginalisation, worked out by the program and never entered. A list; no value when concerns = life. A group at which a measure is aimed counts as measure and not again as a name. An event with only a name is not thereby ordinary: in a lawsuit for freedom the name is the whole matter. Since release 6.0.45
- `offences`: What a case, rule or measure is about, in our coding. It names nobody: who was charged is in the claims
- `speaker`: Who tells it
- `level`: Why we follow it
- `description_es`: What happened, in Spanish. Ours
- `description_en`: The same in English
- `translation_status`: machine or reviewed; empty if there is no translation
- `source_id`: Source of the main version
- `page`: Page, folio or image
- `method`: How the source was read
- `status`: Whether it stands
- `standing`: 1 if it can be counted. 0 if it was our error, was superseded, or lost its support
- `n_versions`: Versions joined
- `response`: Answer to a petition, if known

## group_attributes

A trait or a deed that a speaker ties to those who bear the name of a group: that they steal, that they are clean, that they dance. It is neither what makes somebody one of them (group_bases) nor what should be done with them (group_consequences). To deny a trait is not to deny the name.

- `claim_id`: The claim in which it is said
- `event_id`: The event in which it is said, such as a law
- `argument_id`: The argument in which it is said
- `source_id`: The document
- `page`: Where in the document
- `group_code`: The group, by our code. Empty if our list has none
- `group_named`: The name that the speaker uses, as written. Empty if they use none
- `what_es`: The trait, in a few plain words, in Spanish. Ours
- `what_en`: The same, in English
- `words`: The exact words
- `told`: Whether the words tie it to the name, or a reader does
- `stance`: What the speaker does with it: affirms, denies, mocks or reports it
- `of_whom`: Of the whole group, not of all, or only of these people. Always there when it is denied
- `speaker`: Who says it
- `speaker_name`: Name or description of whoever says it
- `sure`: 1 to 3: how clear it is that the words say this
- `found_by`: How many independent readers found it
- `note`: Note

## group_bases

On what basis somebody defines a group, or says that a person is one of it: blood, trade, way of life… One row for each basis, so one act can have several. It is what that speaker says, never what the group was. What WE conclude is not here: it stays in claims.grounds, with the speaker researcher.

- `claim_id`: The claim in which it is said
- `event_id`: The event in which it is said, such as a law
- `argument_id`: The argument in which it is said
- `source_id`: The document
- `page`: Where in the document
- `group_code`: The group, by our code. Empty if our list has none for the name, such as "castellano"
- `group_named`: The name that the speaker uses, as written. Empty if they use none
- `basis`: What the definition rests on
- `words`: The exact words
- `told`: Whether the words say it, the name carries it, or a reader deduced it
- `use`: What the speaker does with it: it defines, it is a sign, it proves, or it is rejected
- `speaker`: Who says it
- `speaker_name`: Name or description of whoever says it
- `sure`: 1 to 3: how clear it is that the words say this
- `found_by`: How many independent readers found it
- `note`: Note

## group_consequences

What a speaker says must follow, or orders, because somebody is called by the name of a group. It is the second half of group_bases: basis to name, and name to consequence. No row means that nobody noted one, not that there was none.

- `id`: Identifier GC-…
- `claim_id`: The claim in which it is said
- `event_id`: The event in which it is said, such as a law
- `argument_id`: The argument in which it is said
- `source_id`: The document
- `page`: Where in the document
- `group_code`: The group, by our code. Empty if our list has none, or if a joined name ("xitano e bagabundo") takes two
- `group_named`: The name that the speaker uses, as written
- `domain`: What part of life it touches. Empty if the words do not say: "castigado"
- `direction`: Whether the consequence itself is for worse or for better, also when it is contested or undone
- `words`: The exact words
- `told`: Whether the words tie it to the name, or a reader does
- `stance`: Asserted, contested or undone
- `even_if`: 1 if the name is granted only for the sake of argument. Never an admission
- `undoes_id`: The consequence that this one takes back
- `basis_words`: The words of the ground to which the document itself ties it, if it does
- `speaker`: Who says it here
- `speaker_name`: Name or description of whoever says it
- `act_by`: Who did the act, when the speaker only tells it
- `only_known_from_this_side`: 1 if we know it only through a party with an interest in it
- `sure`: 1 to 3: how clear it is that the words say this
- `found_by`: How many independent readers found it
- `note`: Note

## groups

Names that sources apply to people. A name applied, never an essence.

- `code`: Code. Its first part is in the list group_axis
- `name_en`: Label in English
- `name_es`: Label in Spanish
- `definition_en`: Definition in English
- `definition_es`: Definition in Spanish
- `not_included_en`: What it does not mean, in English
- `not_included_es`: What it does not mean, in Spanish
- `who_uses_the_word_en`: Who uses the word in what we have read, in English
- `who_uses_the_word_es`: The same in Spanish
- `reviewed`: 1 if a person has reviewed the definition; 0 if only an AI model wrote it

## harms

What a person is said to have suffered, in an event or during a stay.

- `claim_id`: Claim that joins person and event or place. Its speaker says who tells it
- `code`: Harm
- `words`: Words of the source, found inside a quotation
- `our_words`: The same in our words, or words that could not be confirmed

## idea_words

The word with which a text says an idea, as written.

- `text_id`: The text
- `statement_id`: The statement
- `idea`: The idea
- `word`: The word, as written
- `against`: 1 if whoever denies the statement says the idea by it: «no tuue dineros», which denies that somebody had money, under poor. Usually the statement is the contrary of the idea

## institution_acts

Which institution, through which office and which person, did what in an event or a claim. basis says how we know that it was that body: its words, the case, only the town, or a guess from the shelfmark.

- `id`: Identifier IA-…
- `claim_id`: The claim it is about
- `event_id`: Or the event
- `institution_id`: The institution. Empty if only its officer is named
- `body_named`: The body, as the source writes it
- `office`: The office of whoever acted, as written: juez de instrucción interino
- `person_id`: Whoever acted for it, if in persons
- `person_named`: Or the name, as written
- `role`: What it did
- `basis`: How we know that it was this body
- `source_id`: Source
- `page`: Where in the source
- `words`: The words of the source
- `our_words`: What the source says, in our words
- `sure`: 3 the source says it outright, 2 it follows, 1 doubtful
- `note`: Note

## institution_mentions

Where our records already named an institution in words or by its identifier: the speaker of a claim, who decided, who caused an effect. The program writes it, by comparing those words with institution_names, letter by letter without accents.

- `institution_id`: The institution
- `field`: In which field
- `record_id`: The claim, or the effect (event_impacts)
- `words`: The words that named it. Empty if it was the identifier

## institution_powers

What an institution could do to somebody, claimed that it could, or was told that it could not, each with its source. It is not a list of what it did: that is in v_institution_effects.

- `id`: Identifier IP-…
- `institution_id`: The institution
- `power`: What it could do
- `stance`: Whether it has it, claims it or is denied it
- `over_whom`: To whom
- `limits`: With what limit
- `date_text`: When, as entered
- `date_from`: Earliest date
- `date_to`: Latest date
- `date_kind`: What a range means
- `date_end`: End, as entered
- `date_end_to`: Latest end
- `rule_event_id`: The rule that it rests on
- `source_id`: Who says so
- `page`: Where in the source
- `words`: The words of the source
- `our_words`: What the source says, in our words
- `sure`: 3 the source says it outright, 2 it follows, 1 doubtful
- `note`: Note

## institution_relations

Whom an institution answered to, where its appeals went, what it was a section of, where it sat, over what territory and in what matters it could act. Each with its source and its dates.

- `id`: Identifier IR-…
- `institution_id`: The institution
- `relation`: What it is to the other
- `other_id`: The other institution
- `place_id`: The town of its seat, or its territory
- `place_text`: The place, as entered
- `matter`: The matters or persons it could act on
- `date_text`: When it was so, as entered
- `date_from`: Earliest date
- `date_to`: Latest date
- `date_kind`: What a range means
- `date_end`: End, as entered
- `date_end_to`: Latest end
- `event_id`: The event that brought it about
- `source_id`: Who says so
- `page`: Where in the source
- `words`: The words of the source
- `our_words`: What the source says, in our words
- `sure`: 3 the source says it outright, 2 it follows from what it says, 1 doubtful
- `note`: Note

## interpretations

What a reader infers and the words do not say: irony, what is hinted at, how somebody answers a rule. It is signed, it is never a stance, and another reader may say the opposite in another row.

- `id`: Identifier SI-…
- `text_id`: The text
- `position`: Order in the text
- `about_id`: The saying, statement or stance that it speaks of
- `says_en`: What the reader thinks
- `why_en`: What in the words leads to it
- `sure`: 1 a guess, 2 likely, 3 almost sure
- `rule_en`: If it says how somebody answers a rule: which rule
- `response`: How they answer it. It belongs to these words and never to the person
- `accepts_how`: Only if response is accepts: in what way they leave the rule standing. One answer can do two of them. Empty if nobody has looked
- `words`: The exact words that show the answer
- `reader`: Who infers it
- `read_on`: When
- `state`: Whether a person has accepted it
- `checked_by`: The person who accepted or rejected it
- `checked_on`: When

## judgements

What a reader judges of a phrase (the power of the speaker over those spoken of, and whether the words favour them) or of a character (how the work treats it). It is our judgement and not a fact of the text, so each matter has one value, the readings it comes from, and the reason if they differ. What other characters say of somebody is in the phrases, apart from how the work treats them.

- `id`: Identifier JD-…
- `record_id`: The stance (SC-…), portrayal (PO-…), claim, event or argument that keeps the phrase, or the character (CH-…)
- `words`: The phrase, as v_words_said has it, if the record may keep several. Empty for a stance, a portrayal and a character
- `matter`: What is judged
- `value`: One code of the list of that matter: judgement_power, judgement_favour or judgement_treated
- `reading_1`: What the first reader answered
- `reading_2`: What the second answered, without seeing the first. Both are automatic readers so far
- `covers`: Only for treated: whether the work was read whole
- `why_en`: Why it was settled so, if they differ
- `reader`: Who settles it
- `read_on`: When

## life_clashes

What does not fit between the persons of one joined life. Both statements stay in claims: neither is corrected.

- `life_id`: The life
- `kind`: What clashes
- `person_id`: One of the persons
- `other_person_id`: The other
- `claim_id`: One statement
- `other_claim_id`: The other
- `note`: In words, in Spanish
- `found_by`: reader, or builder when the program found it by itself

## life_persons

Which persons a joined life holds.

- `life_id`: The life
- `person_id`: The person. In one life at most
- `position`: Order in time, by the first date of each
- `is_main`: 1 for the person whose name stands for the life
- `probability`: The chance that this person is the main person of the life. 100 for the main one
- `linked_to`: The person of the same life with whom the link is argued. Empty for the main one
- `link_probability`: The chance that these two alone are one person
- `arguments`: For (+) and against (-), in Spanish

## life_route_steps



- `who_id`
- `who_kind`
- `track`
- `from_position`
- `to_position`
- `from_place`
- `to_place`
- `from_place_id`
- `to_place_id`
- `from_lat`
- `from_lon`
- `to_lat`
- `to_lon`
- `from_meaning`
- `to_meaning`
- `from_date`
- `to_date`
- `to_date_from`
- `to_date_to`
- `how`
- `draw`
- `another_stop_may_fall_between`
- `weakest_presence`
- `lowest_place_confidence`
- `meaning_assumed`
- `same_record`
- `from_claim_id`
- `to_claim_id`
- `from_person_id`
- `to_person_id`
- `rests_on_join`

## life_stops



- `who_id`
- `who_kind`
- `position`
- `order_from`
- `meaning`
- `was_there`
- `stance`
- `date_text`
- `date_from`
- `date_to`
- `began_by`
- `date_kind`
- `date_said`
- `sequence`
- `duration`
- `journey`
- `place_words`
- `place_text`
- `place_id`
- `place`
- `place_type`
- `lat`
- `lon`
- `radius_km`
- `place_confidence`
- `is_one_of_rival_places`
- `meaning_assumed`
- `event_id`
- `claim_id`
- `source_id`
- `page`
- `modality`
- `status`
- `standing`
- `speaker_label`
- `voice`
- `stands`
- `person_id`

## lives

A joined life: two or more persons that are probably one human being, below the 95 that merges records. The persons stay apart, each with its identifier, sources and words, and undoing the life changes nothing else.

- `id`: Identifier V-…
- `main_person_id`: The person whose name and summary stand for the life
- `name`: Name to show
- `probability`: From 80 to 100: the chance that ALL its persons are one, and not only each pair
- `reason`: Why, in Spanish. There is always something beyond the name and the title
- `n_persons`: How many persons it joins
- `decided_on`: Date of the decision

## measures

Figures that size an event or a collective: people, households, places, time. One row per figure, detail of a claim, so each has a speaker and a source. Rival figures are rival rows.

- `id`: Identifier of the entry
- `claim_id`: Claim it details: who says it, where, and whether it still stands
- `aspect`: What was counted
- `amount`: Figure as given: 88 person, 300..400 household, 1500.. person (more than), ..20 person (at most), 300~ person (about), 310|400 person (two readings), ? person (many, no figure)
- `quantity_min`: Lowest figure; empty if there is none
- `quantity_max`: Highest figure; empty if there is none or it is open
- `unit`: What one unit is. Never add or compare across units
- `uncertain`: 1 if approximate or the reading doubtful
- `origin`: Stated by the speaker, calculated, or estimated
- `formula`: How it was calculated or estimated, and from what
- `per`: Rate: per day, month, year
- `sex`: Filled if the figure counts only women or only men
- `part`: 1 if it covers only a part (one kingdom, one day). Leave it out of totals
- `out_of`: Whole it was taken from, if the speaker gives it: 177 house
- `out_of_min`: Lowest figure of that whole
- `out_of_max`: Highest figure of that whole
- `out_of_id`: Collective whose population is the whole. The pairing is our choice, not the speaker's. The share is worked out in v_event_share, for every rival figure
- `words`: Words of the source, found inside a quotation
- `our_words`: The same in our words, or words that could not be confirmed

## meta

About this build: release, licence, how to cite, and what these data cannot show.

- `key`: Key
- `value`: Value

## money

Sums, goods and prices, one row per entry, each the detail of a claim. Rival sums are rival claims: read the speaker before adding.

- `id`: Identifier of the entry
- `claim_id`: Claim it details: who says it, when, and whether it stands
- `counterpart`: The other party, if in the database
- `collected_by`: Who actually collected it, if neither party (a husband who takes his wife's wage)
- `paid_by`: Who paid; on freedom_price always
- `kind`: Kind
- `direction`: Whether the subject receives or pays. Empty = the source does not settle it, or paid_by says it
- `amount`: Amount as counted by the source. "?" = no figure given; "none" = the source says there was nothing
- `quantity_min`: Lowest figure in the smallest unit of the system; empty if it cannot be computed safely
- `quantity_max`: Highest figure in the same unit
- `unit`: That unit: maravedi, dinero… or the good itself
- `system`: Money of account. Never add across systems
- `system_inferred`: 1 if we deduced the system from the place
- `uncertain`: 1 if the figure is approximate, the reading doubtful, or the ratio of the units unchecked
- `per`: Rate: per day, year… Empty = a single sum
- `each`: 1 if the sum is for each member of a collective
- `times`: How many days or units were paid at that rate
- `for_how_many`: How many people one sum pays for, or buys: 11 for eleven people sold together. Empty = one, or not stated: read words
- `payment`: Claimed, ordered, owed, paid… Empty = not recorded
- `asset`: What part of a total it is
- `part`: 1 if it is a part of a total, or the balance left of a debt, given in the same claim; leave it out of sums
- `of_sex`: Filled when the sum is for the women, or for the men, of a mixed group
- `joint`: Shared key when several claims quote one single sum for several people; count it once
- `words`: Words of the source, found inside a quotation
- `our_words`: The same in our words, or words that could not be confirmed as a quotation

## names

Every form of a name, for searching: of people, and of the institutions that our records mention.

- `actor_id`: Whose name it is: a person or a collective
- `person_id`: The same if it is a person; empty for a collective
- `wording`: A form of the name. As the document writes it only when source_basis is stated or found_in_passage
- `type`: What kind of name it is
- `source_id`: The document the form is taken from. Read it with source_basis: only with stated or found_in_passage is it known that the document writes it so
- `source_basis`: How we know the source: stated, found_in_passage, only_source (the record rests on one document, but nobody has checked that it spells the name this way: the form may be ours) or not_recorded
- `speaker`: Who calls the person so, if the reading says it; empty = not noted
- `date_text`: When it was used, if the source says
- `doubtful`: 1 if the reading of the name is doubtful
- `search_key`: The same name without accents or capitals
- `loose_key`: A looser key that puts common old spellings together (Joseph and José, x and j, b and v). It finds; it does not prove

## offences

What a person was charged with or convicted of. A charge, never an identity.

- `claim_id`: Claim that joins person and case. Its modality says if it is a charge or a ruling
- `code`: Offence
- `words`: The charge as worded, found inside a quotation
- `our_words`: The charge in our words, or words that could not be confirmed
- `act`: The act described, if any
- `degree`: Part taken
- `derived`: 1 if a program took it from existing text and nobody has checked it

## outcomes

How a case ended for one person. No row means not recorded, not that there was no ending.

- `claim_id`: Claim that joins person and case; decided_by there says who decided
- `code`: Outcome
- `date_text`: Date as entered
- `words`: Words of the source, found inside a quotation
- `our_words`: The same in our words
- `derived`: 1 if a program took it from existing text and nobody has checked it

## page_numbers

What each page number counts: the page printed on the paper, the order of the page inside the file, an image, a leaf. The program works it out for every page of every document that any table names, and joins it by source_id and page. It changes no page and nobody enters it.

- `source_id`: The document
- `page`: The page, as it is written in the other tables
- `counts`: What the number counts
- `how`: How we know. Empty if we do not
- `printed`: The number printed on the paper, if it is known. The first one if the page names several
- `in_file`: The order of that page inside the file, counting from 1, to open it there: the link of the document, and #page= with this number

## passage_checks

Each time a passage was read again AND the two readings were compared. Rows are only added.

- `passage_id`: First reading
- `second_passage_id`: Second reading, if it differs
- `blind`: 1 if the second reader did not see the first reading
- `result`: Outcome
- `differing_words`: Where the readings differ, and how
- `preferred_passage_id`: Reading preferred after comparing
- `checked_on`: Date

## passage_links

Which passage each statement rests on. The link is our judgement; the passage is not.

- `passage_id`: Passage
- `claim_id`: Claim that rests on it
- `event_id`: Event that rests on it, if it is not a claim
- `impact`: 1 if it supports an impact of the event
- `relation`: Supports or contradicts
- `words`: The part of the passage that matters here
- `words_en`: English translation of that part, ours
- `page`: Page as cited with the claim
- `names_person`: Whether those words name the person the claim is about: in_words, in_passage (they do not, but the rest of the passage does) or not_named (the name stands elsewhere in the document, or only in our report). Worked out by a program from the names we know, so an odd spelling can pass for not_named. Empty if the claim is not about a person. It is no judgement on the claim

## passage_locations

Where in the document the words stand. The same words on two folios have two rows. Rows are only added.

- `passage_id`: Passage
- `page`: Place as cited by the reader
- `folio`: Folio or page, taken from it
- `image_from`: First image, taken from it
- `image_to`: Last image
- `position`: Where on the page: body, margin…
- `hand`: A different hand, as described by the reader
- `transcription_rules`: How the words were copied, and what [...] stands for
- `reader`: What kind of reader wrote them down
- `read_on`: Date of the reading, if recorded

## passages

Words copied from a document of any kind, from a lawsuit to a novel, and nothing else. If edition_id is filled, they are the words of a work, and no claim may rest on them if the work presents itself as invented: no summary, no score, no judgement. Never changed. A better reading is another passage; one that turns out to hold words of ours is withdrawn, with a reason, to the table withdrawn.

- `id`: Identifier T-…; depends on the source and the words, so any change of a letter would give another
- `source_id`: The document the words belong to
- `read_in_source_id`: The edition, study, catalogue or later file where we read them, if it was not the document itself
- `text`: The words, exactly as the reader wrote them down, with the reader's signs
- `languages`: Languages (ISO codes); empty = not recorded
- `words_by`: Whose words they are
- `read_from`: What was looked at to read them
- `edition_id`: For the words of a novel, a play, a song and the like: the copy of the work that they belong to. Empty for any other document
- `file_order`: Order in the file it came in, for the words of a work
- `text_state`

## passages_left_out

Passages of a text that a reader looked at and did not take apart into who says what, with the reason. Those that are neither here nor in saying_texts are still to do: v_passages_apart counts them.

- `passage_id`: The passage, of a document (T-…) or of a literary work (WP-…)
- `why`: The reason
- `like_id`: The passage that was taken apart in its place: one line of the same list, or the same words
- `note_en`: More on it
- `reader`: Who decides it
- `read_on`: When

## penalties

Punishments, one row each, so that they can be counted.

- `claim_id`: Claim that joins person and case; decided_by there says who ordered it
- `kind`: Kind of punishment
- `amount`: Amount or length: 200 lash, 10 year, 2000 maravedi, 1 life
- `quantity_min`: Lowest figure
- `quantity_max`: Highest figure
- `unit`: Unit
- `each`: 1 if it is for each of several people; 0 if for this person, or not stated
- `joint`: Shared key when one punishment (a fine, the costs) falls on several people together
- `state`: Whether it was carried out
- `condition`: For state conditional: only if what
- `words`: Words of the source, found inside a quotation
- `our_words`: The same in our words: from where they were banished, under what threat
- `derived`: 1 if a program took it from existing text and nobody has checked it

## phrase_groups

Under which group a phrase of the network of words is shown, and whether it speaks of the group or only of a person. A reader decides it, because many phrases speak of somebody without naming a group. It is for showing and finding: it puts nobody in a group, and what a person is called is in the claims.

- `id`: Identifier PG-…
- `record_id`: The stance, claim, event, argument or portrayal that keeps the phrase: record_id of v_words_said
- `words`: The words of the phrase, as v_words_said has them
- `group_code`: The group under which it is shown. A phrase may be under more than one
- `about`: Whether it speaks of the group or of a person
- `why_en`: Why, if it is not plain
- `reader`: Who decides it
- `read_on`: When

## place_names

The names that a place has had, each with the document that gives it and the date. The name of today is in places.

- `id`: Identifier PN-…
- `place_id`: Place. Empty if it is not located yet
- `place_text`: The place, as entered
- `name`: The name, letter by letter as the source gives it
- `language`: Language of the name (ISO 639-3)
- `kind`: What kind of name it is
- `date_text`: When it was used, as entered. 1512 = it is found in 1512, and says nothing of the years around it
- `date_from`: Earliest date
- `date_to`: Latest date
- `date_kind`: What a range means
- `date_end`: End, as entered
- `date_end_to`: Latest end
- `source_id`: Who says so
- `page`: Where in the source
- `words`: The words of the source
- `note`: Note

## place_readings

Several possible places for one claim, or a place that goes against the shared list of wordings.

- `claim_id`: Claim
- `place_text`: Name
- `place_id`: Place located
- `confidence`: 0 to 100
- `reason`: Why

## place_relations

What a place was part of, who ruled it, and which court or bishopric it belonged to, each with its source and its dates. province, region and country in the table places are those of today: these are those of the time.

- `id`: Identifier PR-…
- `place_id`: Place. Empty if it is not located yet
- `place_text`: The place, as entered
- `relation`: What it is to the other
- `other_place_id`: The larger territory, the earlier site, the other place
- `other_text`: The other place, as entered
- `collective_id`: Or the court, lord, chapter or other body
- `date_text`: When it was so, as entered. 1659-11-07.. = from that day on; 1512 = it was so in 1512, and nothing more
- `date_from`: Earliest date
- `date_to`: Latest date. Empty with a date_from = nothing here says when it ended
- `date_kind`: What a range means
- `date_end`: End, as entered
- `date_end_to`: Latest end
- `event_id`: The event that brought it about: a treaty, a sale, a division
- `source_id`: Who says so
- `page`: Where in the source
- `words`: The words of the source
- `our_words`: What the source says, in our words, if they cannot be copied
- `sure`: 3 the source says it outright, 2 it follows from what it says, 1 doubtful
- `note`: Note

## place_wordings

Each name of a place used in the claims, and where it was located, unless a claim says otherwise in place_readings.

- `wording`: As entered
- `n`: Times used
- `place_id`: Place
- `confidence`: 0 to 100; empty = no doubt was recorded
- `reason`: Why it could not be located, or why there is doubt

## places

Places, located. All coordinates come from the memory of an AI model unless checked = 1.

- `id`: Identifier L-…
- `name`: Name today
- `name_en`: The usual name of today in English, if it is another. Empty: the same as name
- `type`: Kind
- `province`: Province
- `province_en`: The same in English, if it is another
- `region`: Region
- `region_en`: The same in English, if it is another
- `country`: Country
- `country_en`: The same in English, if it is another
- `lat`: Latitude
- `lon`: Longitude
- `radius_km`: How far the point may be from the truth, or from the edge of a large place
- `checked`: 1 if checked against a gazetteer

## portrayals

One thing that a work says about somebody because of the group, or about the group, with the exact words and whoever says them.

- `id`: Identifier PO-…
- `batch`: File it came in
- `position`: Order in the file
- `work_id`: The work
- `passage_id`: Where the words stand
- `words`: The exact words
- `voice_in_work`: Author, narrator or character: three different voices
- `speaker_id`: The character who speaks
- `speaker_es`: Who speaks, if they have no record
- `about_ids`: Characters of whom it is said
- `groups`: Groups of whom it is said
- `group_named`: The name used, as written. Empty if none is there
- `race_word`: The word raza or its forms, as written. Empty if it is not there
- `name_use`: What the speaker does with the name
- `attributes`: What is tied to the name: what_es, what_en, words, stance (attribute_stance), of_whom (attribute_of), note_es
- `bases`: On what basis these words define the group: basis (grounds), words, told (basis_told), use (basis_use), sure, note_es
- `gist_es`: One plain sentence, in Spanish. Ours
- `gist_en`: The same, in English
- `sure`: 1 to 3: how clear it is that the words say this
- `found_by`: How many independent readers found it, 1 or 2
- `note_es`: Note, in Spanish

## primary_sources

The document behind what we read, when we read a study, a web page or a catalogue entry that cites it: which document it is, and who says so. With a claim or an event, it backs that one; with neither, everything that rests on the source. It is a reference, not a reading: nobody of ours has seen that document unless primary_source_id has claims read in its image.

- `claim_id`: The claim it backs
- `event_id`: The event it backs
- `source_id`: What we read, which cites the document
- `primary_source_id`: The document, if it is one of our sources
- `reference`: The document as it is cited: archive, shelfmark, folio. Empty if primary_source_id says it all
- `page`: Where in the document
- `url`: Its address, if it has one that opens the document or its record
- `stated_by`: Who gives the reference: scholar, cataloguer, press, or researcher when it is us who found it
- `note`: How far it was checked, or what is missing in the reference

## profiles

Sex, rank and living of a character or of a voice, as the text shows them: exactly one value for each, or two if it changes. A literary voice that is a character has none of its own: it shares that of the character. In a document it belongs to the voice in that document, because the same person may be enslaved in one document and free in another. A name never gives a rank or a living.

- `id`: Identifier PF-…
- `about_id`: The character (CH-…) or the voice (VO-…)
- `aspect`: Which of the three. The sex of a character is in characters
- `phase`: Whether the value holds all through, when they first appear, or at the end
- `value`: One code of the list of that aspect: profile_sex, profile_rank or profile_living
- `words`: The exact words that show it. If it is empty and a value is given, it rests on our summary of the work or the document
- `why_en`: Why, if it is not plain
- `reader`: Who judges it
- `read_on`: When

## question_replies

How a question was met. One row for each question and each answer to it. A silence has a question and no answer, so it can be found here and nowhere else. A question without a row has not been looked at: it says nothing about the reply.

- `id`: Identifier SQ-…
- `text_id`: The text
- `position`: Order in the text
- `question_id`: The question, or the words with which somebody is pressed to speak. Empty if the document tells how a question was met and never writes the question: then asked_en says what was asked
- `asked_en`: What was asked, in English and as far as the words show. Never empty if question_id is
- `asker`: Who asked, if the text says so. Only if question_id is empty: otherwise the roles of the question say it
- `asked`: Who was asked. As asker, and never empty if question_id is
- `asked_who_id`: The person or collective of the database who was asked, or a character of a work (CH-…). As asker
- `answer_id`: The saying that answers it. Empty if no words of an answer are in the text
- `met`: How it was met, about the main thing asked
- `told_by`: Whether the text says how it was met, or only the reader sees it
- `words`: The exact words that say how it was met. Never empty if told_by is text
- `reader`: Who judges it
- `read_on`: When
- `note_en`: Any doubt, and what the judge made of the reply

## reading_pass

What a reader answered to each question of the one pass over a text (docs/READING_PASS.md): filled, nothing here, or not done and why. So an empty table can be told from one that nobody looked at. A text without a row was read before the question was asked, or is still to be read again for it: v_reading_pass shows it as not_asked.

- `id`: Identifier RP-…
- `source_id`: The document
- `work_id`: Or the literary work
- `section`: The question
- `answer`: filled, nothing or not_done
- `why_en`: Why it was not done
- `reader`: Who read it
- `read_on`: When

## readings

Which images of a source were read, which were not, and what was not found there. With this, a silence can count.

- `source_id`: Source
- `images_read`: Images, folios or pages read
- `images_not_read`: Those left unread
- `not_found`: What was looked for and does not appear
- `copied`: How much of the document we copied. It is not text_state, which only says whether the public copy shows the words. Empty = nobody noted it
- `not_copied`: Which part was not copied, and what it holds
- `reader`: Kind of reader
- `read_on`: Date

## redirects

From every old identifier to the one in use, `entity_id`. For people it has every record, and `person_id` says the same as `entity_id`. For events, collectives and places it has only those that were joined to another, and `person_id` is empty. `kind`: person, event, collective or place.

- `record_id`
- `person_id`
- `entity_id`
- `kind`

## route_steps

The steps between places: the view v_route_steps, saved.

- `who_id`
- `who_kind`
- `track`
- `from_position`
- `to_position`
- `from_place`
- `to_place`
- `from_place_id`
- `to_place_id`
- `from_lat`
- `from_lon`
- `to_lat`
- `to_lon`
- `from_meaning`
- `to_meaning`
- `from_date`
- `to_date`
- `to_date_from`
- `to_date_to`
- `how`
- `draw`
- `another_stop_may_fall_between`
- `weakest_presence`
- `lowest_place_confidence`
- `meaning_assumed`
- `same_record`
- `from_claim_id`
- `to_claim_id`

## rules_invoked

A rule that somebody leans on in a document: a law, a privilege, a statute, a custom. What it orders is told as the one who invokes it tells it. That somebody invokes a rule does not show that it existed, that it said so, or that it was obeyed.

- `claim_id`: The claim in which it is invoked
- `event_id`: The event in which it is invoked, if it is not in a claim
- `source_id`: The document in which it is invoked
- `page`: Where in the document
- `rule`: Which rule: kind, who gave it, date, as far as the document says
- `rule_event_id`: The rule itself, if it is one of our events
- `rule_source_id`: The document or edition of the rule itself, if we have it
- `given_as`: How the document gives it: copied, summarised, only named
- `rule_read`: Whether we have read the rule itself
- `words`: What it orders, in the words of the document that invokes it
- `our_words`: What it orders, in our words
- `invoked_by`: Who invokes it
- `invoked_by_name`: Name or description of whoever invokes it
- `only_known_from_this_side`: 1 if we know the rule only because this party, with an interest in the case, cites it
- `note`: Note

## sample_places

Every place of a sample, in the order of the draw, with the document that fills it. A share is counted on the places, from the first one on and with no gap: v_samples says how far that goes. A stand-in keeps the classes in proportion and nothing else.

- `id`: Identifier SP-…
- `sample_id`: The sample
- `position`: Place in the order of the draw
- `how`: Whether the file drawn is read, another stands in for it, or nothing does
- `classes`: What the file drawn is by the list, with the names that the sample uses: {"offence": "Bigamy", "period": "1551-1600"}. It is the sorting of the archive, and not ours
- `drawn_ref`: Number that the archive gives to the file drawn
- `drawn_shelfmark`: Its shelfmark
- `drawn_title`: Its title, as the archive writes it
- `drawn_dates`: Its dates, as the archive writes them. Empty = none
- `read_ref`: Number of the file to read. Empty if the place is empty
- `read_shelfmark`: Its shelfmark
- `read_title`: Its title
- `read_dates`: Its dates
- `why_empty_en`: Why nothing can be read for this place
- `source_id`: Our document, once it is here. The program finds it by read_ref. To be here is not to be read: v_sample_places says whether we hold words of it

## samples

Lists of documents from which some were drawn by lot. Only what was drawn by lot, and read in the order of the draw, lets us say how common something was in the whole list.

- `id`: Identifier SA-…
- `name_en`: Name, in English
- `name_es`: The same, in Spanish
- `unit_en`: What one unit is: a file of a trial, which may try several people, and not a person
- `population`: How many units the list had when the lots were drawn
- `size`: How many places were drawn
- `list_en`: Which list it is
- `list_url`: Link to it
- `list_taken_on`: When it was copied
- `left_out_en`: What was taken out of the list before, and why
- `rule_en`: The rule, written before the draw
- `rule_es`: The same, in Spanish
- `seed`: What makes the draw repeatable
- `drawn_on`: When it was drawn
- `limits_en`: What the sample cannot show
- `limits_es`: The same, in Spanish

## saying_roles

Who takes part in a saying, and how.

- `saying_id`: The saying
- `role`: What they do in it
- `position`: Order among those with the same role
- `who`: As the reader names them, in English, with the names as written
- `who_id`: A person, a collective or an event of the database, or a character of a work (CH-…), who is nobody real
- `who_group`: The group, if the words speak of it as a whole

## saying_texts

A text that a reader has broken down into who says what: one or more passages read together. docs/SAYINGS.md explains these tables. Nothing here is a claim of the database, and no count of claims, people or events may read it: it is another reading of words that are already there.

- `id`: Identifier ST-…
- `batch`: File it came in
- `position`: Order in the file
- `source_id`: The document, of any kind. For a literary work, the book that carries it
- `edition_id`: The copy of a literary work. Empty for any other document: this, and not source_id, tells them apart
- `passage_ids`: Passages of the document, in order
- `work_passage_ids`: Passages of the edition, in order
- `readers`: How many readers broke it down separately before it was agreed
- `reader`: Who signs the agreed reading
- `read_on`: When
- `note_en`: What was hard, what is left out, and what was decided by whom

## sayings

Somebody says something to somebody. A new saying begins when the voice, the listener or the force changes.

- `id`: Identifier SY-…
- `text_id`: The text
- `position`: Order in the text
- `inside_id`: The saying that tells this one. Empty only for the outermost voice, and each text has one
- `words`: Exact words that open it. Empty if the voice shows only in the heading of the document
- `force`: What the speaker does by saying it
- `obtained`: How these words were got from the speaker. On the main saying only
- `grammatical_voice`: Who says I or we. On the outermost saying only
- `answers_id`: The question, or the words, that this saying answers. Empty if it answers nothing, or if what it answers is not in the text

## searches

Searches made, also those that found nothing, and how much was read. Without them a blank area looks like an absence, and a wave of reading looks like a wave of persecution.

- `id`: Identifier
- `question`: What was sought
- `where_searched`: Where
- `series`: The series read, if it was one: Gaceta de Madrid
- `territory`: Places it covers, by name; empty = not recorded
- `date_from`: First date covered
- `date_to`: Last date covered
- `route`: How
- `terms`: Words searched
- `units_total`: Units in that series and period (issues, files, folios); empty = unknown
- `units_read`: Units read; empty = unknown
- `units_with_findings`: Units in which something was found; empty = unknown
- `chosen_by`: How what was looked at was chosen: by a word, in order, at random, because something pointed there. Empty = nobody has said yet; not_known = asked, and nobody noted it
- `unit`: What one unit is in the three counts: an issue, an image, a file
- `count_note`: What is not known of the counts, and why
- `status`: How it ended
- `limits`: Limits of the search

## source_makers

Which institution made a document, asked for it, published it or keeps it. It is not who speaks in it: the writ of a court carries the words of both sides.

- `source_id`: The document
- `institution_id`: The institution
- `kind`: Only its kind, if we do not know which one
- `role`: What it had to do with the document
- `basis`: How we know
- `words`: The words that say it
- `sure`: 3 the document says it, 2 it follows, 1 doubtful
- `note`: Note

## source_read_in

The study, edition or other work through which we know a document that we have not read ourselves. source_id is the document, and read_in_source_id is the work that we opened. A document may have several. Without a row, nobody has said it, or we read the document.

- `source_id`: The document
- `read_in_source_id`: The study or other work in which we read of it

## source_remarks

What somebody, or we, say about a document: that it is forged, misdated, a copy of another; notes from reading it.

- `source_id`: Document
- `kind`: What is said of it
- `value`: Detail
- `other_source_id`: The document it is a copy of
- `words`: Words of whoever says it
- `speaker`: Who says it. Empty = a note of ours
- `reason`: Reasons

## sources

Every text that somebody opened or that we know of: a lawsuit, a letter, a newspaper, a novel, a play, a study, a catalogue. type says what sort of thing it is, and role what it is to us. One row for each copy, so a book that carries three plays is one row, and the plays are in works. Nothing here is a judgement of ours except where said.

- `id`: Identifier F-…. Given once and never changed, even if the reference is corrected
- `shelfmark`: Archive reference
- `title`: Title. Often a description given by the archive or by us, not the document's own
- `type`: Kind of source
- `date`: Date; if readers date it differently, the range that holds them all
- `date_from`: Earliest date that the date allows. Worked out from it
- `date_to`: Latest date
- `url`: Web address
- `pares_id`: Identifier in PARES, the portal of the Spanish archives
- `variants`: Other ways its reference has been written in our reports
- `reuse`: On what terms its words may be published
- `credit`: The credit line the archive or publisher asks for
- `found_by`: The search that led to it. Empty = nobody noted it
- `role`: What it is to us: a document of the time, literature, a modern study, a finding aid or a report of ours. Empty = nobody has judged it, as with a book that may be old or modern
- `role_from`: Whether a rule took the role from the type, or a reader judged it

## stance_markers

A word such as "it seems" that weakens or strengthens a stance.

- `id`: Identifier SK-…: one word that reaches several stances has several rows
- `text_id`: The text
- `words`: The word, exact
- `effect`: What it does
- `stance_id`: The stance that it touches
- `reach`: Whether it surely touches it

## stance_records

What another table of the database already keeps of a stance: an argument, a passage of a literary work, or the event that it tells. Nothing is said twice: it is one thing, kept twice.

- `stance_id`: The stance
- `record_id`: Identifier of the other record: AG-… (arguments), PO-… (portrayals) or E-… (events)
- `how`: same: the two rest on the same words, so never add them. tells: this voice tells that event, and other voices may tell it otherwise
- `text_id`: The text

## stances

What a saying does with a statement: affirms it, denies it, puts it in an "if", orders it… One statement may have many, from different voices. Different voices that disagree both stay.

- `id`: Identifier SC-…
- `text_id`: The text
- `position`: Order in the text
- `saying_id`: Who says it, and to whom
- `statement_id`: What is said
- `stance`: Yes, no, inside an if, asked, left open, or let it be so. calls_for and forbids direct somebody: they are not truth values
- `words`: The exact words. They stand letter by letter in one of the passages
- `claim_id`: The claim of the database that rests on the same words and says the same, if somebody has compared them. The two are one thing said once: never add them

## statements

One thing that can be said, apart from who says it and from whether they say yes or no. Two sayings about the same thing meet here. The main denial is never here: it is the stance. A statement is not true because it is in this table.

- `id`: Identifier SM-…, made from what it says: equal parts give one statement. Each belongs to its document or edition, unless it speaks of somebody identified and says something that can be compared: only those can be shared by several documents
- `scope`: The document or edition that it belongs to. Empty if it can be shared
- `subject`: Of whom or what, in English. Names, and words that class people, as written
- `subject_ids`: Persons, collectives or events of the database, or characters (CH-…)
- `subject_group`: The group that the words name as a whole. It puts nobody in it
- `subject_statement_id`: If the subject is another statement
- `relation`: The verb or the tie. In a link, a code of statement_link
- `object`: What is said, or the other end of the tie
- `object_ids`: As subject_ids
- `object_group`: As subject_group
- `object_statement_id`: If the object is another statement: she said that…
- `kind`: What kind of thing is said. DOES is acts, undergoes or becomes. IS is called, tied or like
- `holds`: How long or how firmly the words say that it holds. Empty in a link
- `norm`: Only if the text tells of a rule, a permission, a power or a capacity. Empty in a link
- `amount`: How many of the subject: a code of statement_amount, or a number. Empty in a link
- `pieces`: When, where, how, with what, for what, except
- `ideas`: Ideas that it uses, such as thief or poor. The word as written is in idea_words
- `from_id`: A link: its first end. Empty if the text asks for it
- `from_denied`: A link: 1 if the first end is taken as denied
- `to_id`: A link: its second end. Empty if the text asks for it
- `to_denied`: A link: 1 if the second end is taken as denied

## stops

The places of each person, group and event: the view v_stops, saved.

- `who_id`
- `who_kind`
- `position`
- `order_from`
- `meaning`
- `was_there`
- `stance`
- `date_text`
- `date_from`
- `date_to`
- `began_by`
- `date_kind`
- `date_said`
- `sequence`
- `duration`
- `journey`
- `place_words`
- `place_text`
- `place_id`
- `place`
- `place_type`
- `lat`
- `lon`
- `radius_km`
- `place_confidence`
- `is_one_of_rival_places`
- `meaning_assumed`
- `event_id`
- `claim_id`
- `source_id`
- `page`
- `modality`
- `status`
- `standing`
- `speaker_label`
- `voice`
- `stands`

## support_gaps

Why a statement has no words that support it, for those that somebody sorted when the search for pages stopped (28 December 2026). A claim without a row here is not thereby supported: look for a passage_links row with relation supports.

- `claim_id`: Claim, always one that stands
- `code`: Why. When a passage that supports the claim is linked, its row leaves, except page_says_otherwise, which only a reader closes. own_deduction is given only where evidence is inferred
- `decided_by`: reader: the reason was read line by line; rule: a program sorted it from the reports, checked only on samples, so some rows can be under the wrong code
- `report`: Folder in contributions/ whose report.md tells more, where there is one

## trait_ideas

The idea under which a reader puts a trait that another table keeps (group_attributes, or the attributes of portrayals), so that it can be set beside the words of the texts broken down. The trait stays where it is.

- `record_id`: The claim, event, argument or portrayal that keeps the trait
- `words`: The exact words of the trait, as kept there. Together with record_id they say which trait
- `idea`: The idea. Ours
- `against`: 1 if the trait says the contrary of the idea: "they do not live cleanly", under honest
- `reader`: Who chose the idea
- `read_on`: When

## translations

English for the free Spanish texts of the tables, by the Spanish text itself, so that it serves wherever that text stands. What is not here has not been translated: show the Spanish, marked as Spanish. Titles and summaries have their own columns _en, which win.

- `text_es`: Text in Spanish, exactly as in the table
- `text_en`: English
- `status`: Who has read it
- `kind`: Whose words the first column holds: ours, or those of a document, which may be in another language than Spanish. Join by the text and by kind, because the same word may be ours in one place and of a document in another

## unknowns

What the text leaves unanswered, and why. An empty field says nothing: this table says that somebody looked.

- `id`: Identifier SU-…
- `text_id`: The text
- `position`: Order in the text
- `about_id`: The text, saying, statement or stance
- `what_en`: What is not known
- `mark`: Why
- `note_en`: More on it

## unverified_quotes

Text that a batch offered as a quotation and that could not be confirmed as the words of a source. Not evidence until a reader confirms it.

- `claim_id`: Claim
- `event_id`: Event
- `source_id`: Source it is attributed to
- `page`: Page
- `why`: Why it was not accepted

## vocabulary

Every controlled code used in the tables, with its label in both languages.

- `vocabulary`: Name of the list
- `code`: Code
- `label_en`: Label in English
- `label_es`: Label in Spanish
- `definition_en`: Definition, where the label is not enough
- `family`: The wider heading under which a list shows this code: a code of the list named <vocabulary>_family. Empty if the list has no families

## voice_people

Who a voice is, among the persons, the bodies and the characters that have a record. What is true of somebody (sex, living, rank) is kept once, on that record, and all the voices joined to it share it: «Daniel» and «Daniel Morton» are two voices and one character. Without a row, nobody has joined the voice, or it is nobody in particular, such as a narrator.

- `voice_id`: The voice
- `who_id`: The person (P-…) or body (C-…), or the character of the same work (CH-…)
- `how`: Whether it is they who speak, one of several, whoever carries the words, or the one they speak for
- `why_en`: Why we hold them to be the same, if it is not plain
- `reader`: Who decides it
- `read_on`: When

## voice_sides

On which side a voice stands for one of the groups that it speaks of, when a reader has judged it for that group. voices.stands is one value for the whole document, and one voice may be an own voice for one group and somebody else for another: Christian captives who speak of Muslims. Without a row, nobody has judged that group apart, and voices.stands is all that there is. It says who speaks and puts nobody in a group.

- `voice_id`: The voice
- `group_code`: The group of which it speaks
- `stands`: Where it stands with respect to that group
- `why_en`: Why
- `reader`: Who judges it
- `read_on`: When

## voices

A name in both languages for each voice in the network of words, and where it stands: whether it is one of those whom the document sets apart, somebody who speaks for them, or somebody else. It belongs to one speaker in one document or work. The name as the reader or the document has it stays in its own table. Nothing here puts anybody in a group.

- `id`: Identifier VO-…
- `source_id`: The document. Empty for a literary work
- `work_id`: The literary work. Empty for a document
- `speaker`: Who speaks, letter by letter as v_words_said has it
- `name_es`: The name to show, in Spanish
- `name_en`: The same, in English
- `stands`: Where the voice stands with respect to those whom the document or the work sets apart
- `year`: The year of the words, if it is known. Empty for a literary work
- `through_es`: Whose text carries these words to us, if it is not their own: a royal writ that copies the lawsuit. In Spanish
- `through_en`: The same, in English
- `why_en`: Why it stands there, if it is not plain
- `reader`: Who judges it
- `read_on`: When

## work_editions

The copy of a work that was opened: which document carries which work. A book with three plays has three rows with one source_id, and a work read in two books has two rows.

- `id`: Identifier WE-…
- `batch`: File it came in
- `position`: Order in the file
- `work_id`: The work
- `title`: Title of the book, as printed
- `place`: Place of printing
- `printer`: Printer or publisher
- `year`: Year printed on it
- `edition_kind`: First, later, collected, facsimile, modern
- `url`: Link that opens it
- `page_images_es`: How a page is found among the images, in Spanish
- `opened_on`: When it was opened
- `read_from`: Image, or text read by a machine
- `reuse`: Whether its text may be copied
- `holder`: Who keeps the copy
- `note_es`: Note, in Spanish
- `source_id`: The document: the book, among all the others

## works

Novels, tales, plays, songs and the like that speak of a group. A work shows what was written, and not what happened. The book that carries it is one of the documents (sources), and its words are among the passages. Its characters and scenes are not persons or events of the database, and no figure or network may mix them.

- `id`: Identifier WK-…
- `batch`: File it came in
- `position`: Order in the file
- `title`: Title
- `part_of`: The book it belongs to
- `author`: Author, as we write the name
- `form`: Kind of work
- `language`: Language
- `written`: When it was written, as we write the date
- `first_printed`: When it was first printed
- `dates_note_es`: Note about the dates, in Spanish
- `truth`: Whether the work presents what it tells as invented or as true
- `discourse`: In what setting the words were used
- `read`: How much of it was read
- `read_note_es`: Exactly what was read, in Spanish
- `groups`: Groups that the work speaks of
- `summary_es`: Summary, in Spanish. Ours
- `summary_en`: The same, in English
- `refers_to`: Records of the database that the work is about, each with its reason: {id, why_es}

## Views

- `persons`: The people of actors: one row per person. It was a table until people and collectives were put together, and keeps its columns.
- `collectives`: The collectives of actors: a confraternity, a gang, a tribunal, "the women of the town". It was a table until people and collectives were put together, and keeps its columns: description_es and description_en are label and label_en.
- `institutions`: The collectives of actors that are described as an institution: a court, a council, a tribunal, a parish. It was a table, and keeps its columns. Whom it answered to, where it sat and what it could do are in institution_relations and institution_powers.
- `institution_names`: The names under which our records mention an institution: the rows of names that belong to a collective. It was a table, and keeps its columns.
- `work_passages`: The words copied from literary works, with their page: the rows of passages that have an edition_id. It was a table until all documents were put together, and keeps its columns.
- `v_life`: One person, everything in order: what, when, where, who says it and from which source. ORDER BY position. Rows with standing = 0 are shown so that nobody is surprised; leave them out to count. (denied) before what means that the speaker says it is NOT so. A place where nobody says they were is named for what it was: barred_from, sent_to, bound_for, sought_in or not_there, never was_in; was_there says it for every place, as in v_stops.
- `v_stops`: SAVED also as the table stops, the same rows: use that one to count over everybody. EVERY PLACE in the record of a person, a collective or an event, one row each, for drawing it on a map and following it through time. meaning says what the place was for them; was_there says whether that puts them there: stated, implied (nobody says it in so many words, but something shows it: they married or took part in something that happened there, the text of the event shows them there, or we deduce it from what the source tells), origin, legal (a domicile in law), after_death, unknown or no. The seat of a court, the town where a notice was printed, a destination nobody says was reached and a place of banishment are "no"; so are a place somebody denies, an event held after the person had died or in their absence, and any place where another claim says that they were not_there on those dates (a wedding by proxy). The steps of one journey keep their own order, whatever document tells each of them. The seat of a court is implied only for somebody whom the text brings before it, in an event with no other place. When only a program worked out what the place was (meaning_assumed = 1), was_there is unknown and no line is drawn. ORDER BY position; order_from says where the order comes from. began_by = the latest day on which it can have begun; for somebody who took part in a long event on an unknown day, its last day. A stop that WE deduced has no source_id: place_claim_id leads to the source of the place.
- `v_route_steps`: From one stop to the next, for drawing lines. how says what joins them: recorded_journey (the source tells the journey), told_order (one speaker, or one document whose voices agree, gives the order), from_origin (from the only birthplace anybody states to the stop that is certainly the first of all we know), date_order (joined only by us, because one is known to have begun before the other, or they had left the one by the day they were in the other), maybe_not_first (from the birthplace to a stop that may not be the first) or order_unknown. draw = 0 where no line should be drawn: the last two, or an end with no place on the map. another_stop_may_fall_between = 1: the order of these two is known, but another recorded stop, dated less closely or not at all, may belong between them: draw it as a broken line. No line leaves a place of death, and none leaves a birthplace when two are stated. Witnesses or documents that tell the same journey differently have a track each. A line is never the road they took. track keeps apart where they were (dated) and where they were domiciled in law (domicile): being a vecino of a town does not prove being in it. SAVED also as the table route_steps, the same rows: use that one to count over everybody. Rival places and stops where nobody puts them there are left out: see v_stops.
- `v_group_moves`: How the people of a group moved, between which places and in which decade of arrival. people is the number the answer rests on: those recorded here, never the size of a movement. A name is an attribution: named_by says whether the period or we gave it.
- `v_same_place`: POSSIBLE coincidence of two people: same place, dates that overlap. It does not say that they met. same_event = 1 when both took part in one event. Look at place_type (a country is not a meeting place) and at the width of the dates.
- `v_claims_short`: START HERE to read claims: the same rows as the table claims, one for each, with the names in place of the identifiers and only the columns that nearly every claim has. told_by is the speaker by name, or else by kind. words are those of the document that support the claim, where we have them. also_filled names the other columns of claims that say something in this row, such as coercion or said_in: look them up there by claim_id. What the program supplied by default is not named there. A group is shown by its code: the table groups gives its name. standing = 1 for what can be counted.
- `v_testimony`: Who said what about whom: every claim whose speaker is known by name, and every accusation. "not named in the report" means that somebody looked.
- `v_event_persons`: Who took part in each event, and in what role. The number of rows is the number of people NAMED HERE, never the size of the event.
- `v_event_places`: Every place of every event, with what the place is and who says so.
- `v_event_reach`: Where each event reached: the places that its own record gives (reach = the place role: decided, took_effect, happened…) and, apart, the homes of the people it touched (reach = home_of_person). A home is not a claim about the event: it says where the people judged, helped or punished lived, as their sources give it. Use it to draw a decision on the land it fell on and not only on the seat of the court.
- `v_sizes`: Every figure that sizes an event or a collective, one row each, with who says it. The last rows are durations worked out from the dates. The number of people named in the database is not here on purpose: it is never the size of an event.
- `v_event_size_range`: For the map and the timeline: one row per event, aspect, unit and reach, from the lowest to the highest figure still standing. state says how to draw it. Every event is here; no_figure means that nobody has ENTERED one: the text of the event may still give a number, and it does not mean that it was small. size_of_a_group_in_it = the recorded size of a collective that took part, one row per role: never add them.
- `v_event_share`: Share of a whole, worked out here and never stored: the figure against the whole its speaker gives, or against every figure for the population of the group. Both sides keep their speaker. Same unit only. years_apart is the distance between the event and the population figure: a share over many years apart means little.
- `v_ties`: Ties between people and collectives, with both names. basis_assumed = 1: the reader did not say how the tie is known, and the program put "written", because readers are told to say it when a tie is inferred; it is so for nearly all of them, so "written" means that nobody declared an inference. possibly_same is left out: it is a doubt about identity, not a tie. A tie that somebody denies is left out too: see v_testimony. kin_only_in_words = 1 when the record of either person names relatives in words that are not entered as people: they are not alone because this list is short.
- `v_parentage`: Parent and child. probability is empty when nobody estimated it: "written" is not "certain". rivals = how many different people are given for the same place of father or mother, this one included.
- `v_group_claims`: Every time somebody applies a group name to a person or collective: who says it, when, with what force and why. voice: period, period_as_reported (we have it through a catalogue or study), modern, ours, not_recorded. words_by says who wrote the words we have: archive_staff beside a speaker of the period means that an indexer reports what that person wrote. stance_shown is the stance to show and to count: not_stated = no reader said whether the speaker affirms the name, and the affirms kept in stance was supplied by the program; our_filing = nobody says it, it is where we file one of our own collectives.
- `v_terms`: Words used for each group, by whose word it is. Rows with no group_code are the other words that class a person (called): Old Christian, neighbour of good name, of sound mind. Only words found inside a quotation, and only from speakers who do not deny them; what they oppose to it is in contrast. first_applied_here is the first time the word is APPLIED TO SOMEBODY in this database; the word may stand earlier in a passage or a law: look for it in passages.text too (example query "First time a word is seen"). stances are the ones to show, as in stance_shown of v_group_claims: not_stated = the program had supplied affirms.
- `v_group_counts`: People behind each group name, by who applies it. word_not_copied = somebody of the period says it, but the word itself has not been copied: do not quote it. Counts say what was read, not how common anything was. One person can be in several columns.
- `v_cases`: Charges, endings, punishments and harms in one list, one row each: who, sex, office, date, who says it. measure = offence, outcome, penalty or harm; denied_offence and the like are what somebody says did NOT happen: never count them as charges. office comes from decided_by or, if empty, from whoever judged the case (office_basis says which: stated, judge_in_the_case or seat_only, where all we know is the town of the court). threatened_penalty is what a law or order says will be done, to nobody in particular. conditional_penalty was ordered against somebody only if something happens, such as breaking the banishment: count it apart, because nothing here says that it was carried out. Saved also as the table cases, the same rows and faster. papers_of is the archive series that tells it: it is not the court that decided, but it is known for nearly every row. event_found_by_us = 1: the claim names no event, and it is the only case of that person in that document.
- `v_money`: Every sum with who says it, for whom, when and from which source. Rival statements of one sum are rival rows: do not add them. To add up, take standing = 1, part = 0, one system, one unit, one kind, one speaker per case, and count each joint key once.
- `v_initiatives`: What people and collectives we follow started themselves: petitions, complaints, claims, protection. Background figures are left out. Being the author of an act of violence is not here.
- `v_same_institution`: Pairs of people recorded in the same institution at overlapping dates, once each. Same place; contact not documented.
- `v_co_accused`: Pairs of people accused in the same case, once each. It does not show that they knew each other.
- `v_by_sex_and_group`: Women and men who carry the same name, compared: charges, endings, punishments, harms, money and situations, each with its denominator, one reading area at a time. people_with_the_name = everybody of that sex who carries it in this database; sources_on_them = documents behind them. named_by says whose label it is. area = the reading campaign through which the person first came in: compare women and men inside one area, because we read different documents in each. Fewer women in the documents does not mean that fewer women were affected.
- `v_kin_without_the_name`: Kin of people who carry a group name, who do not carry it themselves in anything we have read. Wives known only through their husbands are here. It does NOT say that the name belonged to them.
- `v_group_bases`: ON WHAT BASIS EACH SPEAKER DEFINES A GROUP, one row for each basis. said_by tells the speaker of the document (speaker) from a modern scholar or cataloguer (modern) and from us (us): never count them together. words is empty where only a code was noted, before December 2026. A name without a row has no basis noted yet: that is not the same as a speaker who gives none.
- `v_basis_readings`: HOW OFTEN THE WORDS SAY ON WHAT BASIS, one row for each mention of a group that was read for this. Count silent as an answer. A mention that is not here was not read: never count it as silent. bases holds the grounds found, with what the speaker does with each. Several rows can rest on the same words: count said_in to count each statement once. These are the documents somebody kept and we read, not all that were said.
- `v_basis_name_consequence`: FROM THE GROUND TO THE NAME AND TO WHAT FOLLOWS, one row for each consequence and each basis of the same name said in the same place. tied_by = document when the document itself ties that ground to the consequence; us when only we set the two side by side; empty when no basis of that name was noted there. Rows multiply when a text has several of each: count consequence_id, never rows.
- `v_group_attributes`: WHAT IS SAID OF THOSE WHO BEAR A NAME, in the documents and in literature, one row for each trait and group. level tells them apart: never add them up, for a character of a novel is not a witness. stance is what that speaker does with the trait; it says nothing of whether it was true.
- `v_denials`: WHAT IS DENIED, in four kinds that must not be mixed: name (the name does not apply), ground (the reason given for the name), trait (the name stands, and what is said of those who bear it is rejected), treatment (what should follow from the name is rejected). level tells documents from literature. A denial is somebody's word, and shows neither that they were nor that they were not.
- `v_sex_as_reason`: Where a speaker gives being a woman or a man as a reason, with the other reasons beside it; and where somebody argues that it was one (gender_reading). found_in tells them apart. case_id groups rows from one case.
- `v_claim_evidence`: Each claim beside the words it rests on, in the whole passage and in the part that matters, with where they stand, whether they were read again and which reading is preferred. Start here to check a claim.
- `v_to_transcribe`: What is missing in the source layer, document by document: claims whose words nobody has copied, quotations to confirm, and claims read in an image with no page. Those with most claims first.
- `v_sources`: Each document with how close we have come to it, whether somebody contests it, and what rests on it: documents, literature, studies and catalogues alike, told apart by role and type. work_ids: the literary works that it carries, and work_written when they were written or first printed, for date is the year of the copy that we opened. A document with no claims and no work was read and gave nothing.
- `v_untranslated`: Free Spanish texts that a page would show and that have no English yet, by field. n = different texts.
- `v_six_questions`: One row for each event, question and answer: 1 set_apart_by_institution, 2 set_apart_by_community, 3 own_name (a participant accepts a name, in the document that puts them in the event), 4 name_refused (the same, denying it or its grounds), 5 took_part_or_let_in (admitted, recognised, exempted, or a wage, trade, loan, rent, dowry or annuity), 6 neither. Every event has at least six rows, so count events with COUNT(DISTINCT event_id), never rows. not_stated means that nothing here answers the question, and never no. In 1 and 2, either (a guild or confraternity), other_author (an owner, an employer, other) and author_not_stated stand under both questions: do not add 1 and 2. yes_under_constraint: coercion is filled. In 6 there is no yes, because a program cannot tell: nothing_recorded (concerns = life) or only_a_name (only a name and no effect: somebody has to read it). found_in and ref_id lead to the row that answers
- `v_group_reading`: For each group and each voice that gives the name (named_by): how many sources give it, how each was read at best (on image, in automatic text, or sources_not_opened = known only through a study, a catalogue, an index or a search), and how many people and collectives carry it. NEVER add rows: one source and one person can stand under several voices. Sources, passages, people and collectives are four measures. passages_in_those_sources counts all their copied passages, not only those with the name. first_date and last_date are the dates of the names, not the span of the group. More sources for one group may only mean that more was kept, put online or read. Always show named_by
- `v_place_history`: What is recorded of each place through time: its names, and what it was part of, who ruled it, which court or bishopric it belonged to. One row for each name or relation, each with its source. Where nothing is recorded there is no row, and that says nothing about the place.
- `v_place_at`: For each dated place in the record of somebody, a collective or an event: what that place was part of, who ruled it, which court or bishopric it belonged to AT THAT DATE. A village takes what is recorded of the county that it was part of: steps says how many relations were followed, and relation_ids which. holds is the weakest of them all. Two rows with the same relation and different others are two rulers, or two sources that disagree. No row = nothing recorded for that date, never that nobody ruled there.
- `v_times`: EVERY DATE of the database in one shape. time_of keeps apart three times that must never be mixed: when the thing happened (historical), when it was said or written down (documentary), and when we read or corrected it (research). what says what the date is of; record_id is the row it comes from and about_id who or what it dates. precision is worked out from the two limits. Claims without a date are not here. A claim that does not stand is here, with standing = 0. NEVER count rows as facts: one event can have several dated claims.
- `v_institutions`: Each institution in one row: its kind, its place, whom it answered to and where it sat as far as a source here says so, and how much of the database rests on it. papers_made_sure counts only documents that say who made them; papers_made_guess, those that we assign by their shelfmark. Never add the counts: one act can be told by several sources.
- `v_source_institution`: The institution that made each document: one row for each document and body. basis = from_the_shelfmark is a guess and must be shown as one. It is not who speaks in the document. A document without a row has no maker entered.
- `v_institution_acts`: Everything that an institution is recorded as doing, in one shape: the acts read for this purpose (institution_acts) and the mentions found in the fields of claims and effects (institution_mentions). record_id is the act, the claim or the effect. A claim with voice of an institution is something it said, and never proof that it is true.
- `v_institution_effects`: From the institution to whom it touched: which body took part in an event, by which rule if one was invoked, and what is recorded there of each person (charge, ending, punishment, harm) or of a group (effect). It says that both are recorded in one event. Whether the body itself decided the punishment is said by role: summoned and spoke do not mean that it did.
- `v_naming_and_power`: For each time that somebody of the period names a person or a collective, what the voice that names could do and what is recorded as happening to the one who is named, in the same document. institution is known only where a record names it. charged and suffered are what the same source tells of the same person: they came together, and nothing here says that the name was the cause. nothing_recorded never means that nothing happened.
- `v_stances`: One row for each stance: the words, who speaks, inside whose saying, what is said and whether they affirm it, deny it, put it in an if, call for or forbid it. who and what are in English, words as written. does_or_is is worked out from kind. These are not claims: never add them to claims.
- `v_statement_voices`: Statements on which more than one stance is taken: who affirms and who denies the same thing. One row for each stance.
- `v_questions_answers`: Each thing said in an answer, beside the question or the words that it answers. brought_by_asker is 1 if whoever asked had already put the same statement: the idea is theirs, and the answer only takes it or refuses it. met: how the question was met, if somebody has looked. A silence has no answer, so it is only in v_questions_met.
- `v_questions_met`: How each question was met, silences too: who asks whom, the words of both, and how the text or the reader says that it was met. question_id is empty if the document never writes the question. To count questions, use DISTINCT COALESCE(question_id,id): one question can have several answers. Only questions that somebody has looked at are here.
- `v_tellings`: Each voice that tells an event, with its words: two rows of one event are two accounts of one deed. reality is that of the event, and stance is what this voice says. Only texts that have been broken down are here.
- `v_name_beside_own_words`: The name that somebody else gives a person, beside each thing that the person says of themselves in the same document. It only puts them side by side: it does not say that one answers the other. own_is_a_name is 1 if what they say of themselves is a name or a group too. If a person has only 0, that is what we recorded, and not proof that they said nothing about the name. speaker = self says whose words they are and not who wrote them down. words and passage are empty where no words have been joined to the claim yet. Each name is repeated for each thing said: count claims with DISTINCT.
- `v_kept_twice`: Every argument and every passage about a group in a literary work, with the number of stances that rest on the same words. stances = 0: that text has not been broken down yet, or a reader left it apart. To count what is said, take these or the stances, never both.
- `v_answers_to_rules`: How somebody answers a rule, as a reader infers it, with the plain name and that of Jesús Ibáñez in 1994, a help for whoever reads him and not a verdict. honours_not_applied has none, on purpose. It belongs to those words and never to the person.
- `v_idea_words`: The words used for each idea, of whom they are said and with what stance. The stance is towards the statement. If against is 1, whoever denies the statement says the idea by it, and v_words_said gives the stance towards the idea.
- `v_reading_pass`: For each document and each literary work whose words we hold, every question of the one pass and its answer: filled, nothing, not_done, or not_asked if nobody has answered. not_asked does not say that the table is empty for that text: it may have been filled before the question was put in the list. If two readings answer, the one that found something comes first.
- `v_sample_places`: Each place of each sample, with our document and how far it was read: passages = how many passages of it we hold, questions_answered = 1 if a reader answered every question of the one pass. ready = 1 if the place counts as done: we hold words of its document, or it is empty and will stay so. A document may have been read before the draw: that changes nothing, because only the lot put it here.
- `v_samples`: How far each sample has been read. unbroken = the last place up to which every place is done, from the first one on. ONLY THE PLACES FROM 1 TO unbroken GIVE SHARES OF THE WHOLE, and the ones read further on must be left out until the gap is closed. drawn, stand_ins and empty say what those places are: give them with every share, because a stand-in keeps the classes in proportion and nothing else, and an empty place is an unknown and not a no.
- `v_passages_apart`: How much of each document and each literary work has been taken apart into who says what: passages with words of the text, those taken apart, those left out with a reason, and those still to do. It says what is left of our work, and nothing about the past. The words of an archivist or a scholar are not counted.
- `v_words_said`: THE NETWORK OF WORDS: who says what of whom, in the words of the document, under one plain idea. One row for each idea in each quotation. made_from = text (broken down into who says what) or trait (kept in group_attributes or in a portrayal). level tells documents from literature: never add them. stance: affirms, denies, and also mocked, reported, calls_for, forbids and others. The stance is towards the idea: if against is 1, the words say the contrary of the idea, and affirms and denies, or calls_for and forbids, have already been turned round. The other stances have not, so read them together with against. group_code is the group that the words name; if it is empty, they speak of the persons in subject_ids. told_by: inside whose saying the voice stands. voice_es and voice_en are the name to show, year when it spoke, and carried_by whose text brings the words to us: for a work of literature, its author. stands: own if one of those whom the document sets apart speaks, for_them if somebody speaks on their behalf, other, or unclear. An own voice in a novel is still the work of its author. If voice_en is empty, nobody has looked at that voice yet. who_id is the person, body or character that the voice is (voice_people, how = is). It is empty if several speak, or if nobody has joined it. stands_here: the side of the voice for the group in shown_under. side_judged is 1 if a reader judged that group apart (voice_sides), and 0 if stands_here only repeats stands, the side in the whole document, which may be another for this group. shown_under is the group to show it under: group_code, or if the words name none, the group where a reader put it (phrase_groups). It is empty if nobody has. about: whether the phrase speaks of the group, of these people or of one person, as a reader judged it. It is empty if nobody has, also when the words name the group: «Juan Perez su esclavo» names one and speaks of one person. What is said of one person is not said of the group. A phrase put under two groups has two rows. power: what the speaker is to those spoken of. favour: whether these words favour them, as two readers judged it (judgements). Both are empty if nobody has judged the phrase. The ideas are ours, the texts are chosen, and this is no count of anything.
- `v_voices`: Each voice of the network of words, with what is known of whoever speaks: one row for each. A voice that is a character takes the values of the character. rank_at_end and living_at_end are filled only if they change in the story. rank_words and living_words are the words that show it: if they are empty, the value rests on our summary. not_stated means that somebody looked and the text does not say. An empty value means that nobody has looked. level tells documents from literature: never add them. The voices were chosen, and this is no count of anything.
- `v_characters_shown`: How each character of a work is shown: sex, rank and living, and how the work treats them. Apart from that, how others and they themselves speak of them: the number of phrases that favour them or not. The two may disagree, and that is worth looking at. treated_covers says whether the work was read whole. The characters are nobody real, and the works were chosen: this is no count of anything.
- `v_life_stops`: SAVED also as the table life_stops. The stops of every joined life in one order: who_id is the life (V-…) and person_id says which of its persons each stop belongs to. The rest as in v_stops. Each person keeps the order of its own stops: one without a date stays right after the stop it follows there. On one same day, what had already happened by then (..date) comes before what happened on it. A person without a life is only in v_stops.
- `v_life_route_steps`: SAVED also as the table life_route_steps. The steps between the stops of a joined life, worked out as in v_route_steps. rests_on_join = 1 where the step goes from one person of the life to another: no source tells that stretch, it rests on our joining, so draw it differently.
- `v_evidence_profile`: What each claim rests on: one row for each claim and six questions, each with its own answer. source_access: how near the reader came to the document. transcription: whether its words are copied, and compared. relation: whether somebody judged that the words support it. statement: who says it and with what force (stated, reported, contested, our_inference, modern_author, force_not_noted). identity: whether the person is one record. coordinates: where its point on the map comes from. There is no single score, on purpose. It does not say whether the claim is right. Filter by standing = 1

## Example queries that run here

### A profile: everything recorded about one person, in order

Every row says who speaks and where. Rows with `standing = 0` were refuted or replaced: they are shown so that nobody is surprised. Change the identifier.

```sql
SELECT position,what,was_there,stance,value,other,date_text,date_kind,place,speaker,modality,standing,source_id,page FROM v_life WHERE person_id=:person ORDER BY position
```

### A route: the places of one life, for the map

`was_there` says whether the source puts them there. The seat of a court is `no`. `order_from` says where the order comes from.

```sql
SELECT position,order_from,meaning,was_there,place_text,lat,lon,radius_km,date_text,date_kind,journey,sequence,place_confidence,source_id FROM v_stops WHERE who_id=:person AND stands=1 ORDER BY position
```

### The lines between those places

Draw only `draw = 1`, and draw differently what the source tells (`recorded_journey`, `told_order`) and what only we join (`date_order`, `from_origin`). A line is never the road they took.

```sql
SELECT from_place,from_date,to_place,to_date,how,draw,weakest_presence,track FROM v_route_steps WHERE who_id=:person ORDER BY track,from_position
```

### Kin and other ties, with their time

`possibly_same` is not a tie and is not here. `attested_on` is the date of the document.

```sql
SELECT subject_label,predicate,tie_kind,object_label,value,basis,probability,date_text,attested_on,source_id,status FROM v_ties WHERE :person IN(subject,object) AND standing=1 ORDER BY date_from IS NULL,date_from,attested_on
```

### Every way the name is written, and which document writes it so

To find a person by any spelling, compare `loose_key` with the name in small letters and without accents: it puts Joseph and José, x and j, b and v together. It finds candidates; it does not prove that they are the same person.

```sql
SELECT n.wording,n.type,n.speaker,n.source_basis,n.source_id,s.shelfmark,n.person_id,o.person_id found_by_a_similar_name FROM names n LEFT JOIN sources s ON s.id=n.source_id LEFT JOIN names o ON o.loose_key=n.loose_key AND o.person_id<>n.person_id WHERE n.person_id=:person GROUP BY n.rowid,o.person_id ORDER BY n.type,n.wording
```

### Trades and property through time

`term` is the word of the source for the trade.

```sql
SELECT predicate,value,term,date_text,place_text,speaker,modality,source_id,page FROM claims WHERE subject=:person AND predicate IN('occupation','property','signature','condition') AND standing=1 ORDER BY sort_date IS NULL,sort_date,id
```

### Dealings with authority: charge, ending, punishment, harm

One list. Two rulings of one case may both be here: `standing` leaves out the one that was replaced.

```sql
SELECT measure,code,stance,detail,date_from,office,office_basis,speaker,modality,status,source_id FROM cases WHERE who_id=:person AND standing=1 ORDER BY date_from
```

### What a claim rests on

The words of the document beside the claim. Start here to check us.

```sql
SELECT predicate,value,evidence,relation,words,words_by,read_from,shelfmark,claim_page FROM v_claim_evidence WHERE subject=:person AND standing=1 ORDER BY evidence DESC,claim_id
```

### Who passed through a place

Counts by meaning. A court seat is not a place where people were: `was_there` keeps it apart. Change the place: its identifiers are in `places`.

```sql
SELECT meaning,was_there,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,MIN(date_from) AS first_here,MAX(date_to) AS last_here FROM stops WHERE place_id='L-zaragoza-zaragoza' AND who_kind='person' AND stands=1 GROUP BY 1,2 ORDER BY people DESC,1
```

### How the people of a group moved

`people` is how many recorded people the line rests on. It never measures a migration. `named_by` says whose label it is.

```sql
SELECT named_by,from_place,to_place,how,rests_on,SUM(people) AS people FROM v_group_moves WHERE group_code='OCC.QUINCALLERO' AND from_place_id IS NOT to_place_id GROUP BY 1,2,3,4,5 ORDER BY people DESC,2,3
```

### Who may have been in one place at one time

Possible, never a meeting. The query asks for a town or village and for dates of a year at most.

```sql
SELECT place,place_type,COUNT(DISTINCT MIN(who_id,other_id)||MAX(who_id,other_id)) AS pairs,COUNT(DISTINCT CASE WHEN same_event=1 THEN MIN(who_id,other_id)||MAX(who_id,other_id) END) AS in_one_event FROM v_same_place WHERE place_type NOT IN('country','region','province') AND julianday(overlap_to)-julianday(overlap_from)<=366 GROUP BY 1,2 ORDER BY pairs DESC,1
```

### Where people were born and where they were tried

Only first level places. `tried` is the seat of the court.

```sql
SELECT o.region AS born_in,t.region AS tried_in,COUNT(DISTINCT a.who_id) AS people FROM stops a JOIN stops b ON b.who_id=a.who_id AND b.meaning='tried_by_an_authority_seated_there' JOIN places o ON o.id=a.place_id JOIN places t ON t.id=b.place_id WHERE a.meaning IN('origin','born') AND a.stands=1 AND b.stands=1 AND o.region IS NOT NULL AND t.region IS NOT NULL GROUP BY 1,2 ORDER BY people DESC,1,2
```

### Who applies a group name, and who denies it

Run this before you write that somebody "was" something. The same person can be in several rows.

```sql
SELECT voice,speaker,stance_shown AS stance,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources FROM v_group_claims WHERE group_code='COM.AGOTE' AND standing=1 GROUP BY 1,2,3 ORDER BY people DESC,1,2,3
```

### Which words were used for a group

Only words found between quotation marks, from speakers who apply them. `first_applied_here` is the first date in this database, not in history.

```sql
SELECT term,voice,n,sources,first_applied_here,last_applied_here FROM v_terms WHERE group_code='COM.GITANO' ORDER BY sources DESC,n DESC,term
```

### The first time a word is seen, in the words we have copied

It searches the passages themselves, whoever the word is applied to, and whether it is applied or denied. It is the first time **in what we have copied**, never the first time in history. Change the word: `%` stands for anything. `role` tells documents from novels and studies.

```sql
SELECT COALESCE(s.shelfmark,s.title) AS document,s.role,COALESCE(s.date,'date unknown') AS date_of_the_document,p.words_by,p.read_from,substr(p.text,MAX(1,instr(lower(p.text),'quinquill')-60),150) AS around_the_word FROM passages p JOIN sources s ON s.id=p.source_id WHERE lower(p.text) LIKE '%quinquill%' ORDER BY s.date IS NULL,s.date,p.id
```

### The other words that class a person

The unmarked side: Old Christian, neighbour, of sound mind. Almost nobody writes it down, and that is itself worth knowing.

```sql
SELECT term,voice,n,sources,speakers,stances FROM v_terms WHERE group_code IS NULL ORDER BY n DESC,term
```

### What they opposed to it

The word that a speaker puts in place of a denied name.

```sql
SELECT group_code,contrast,voice AS named_by,COALESCE(speaker,'not recorded') AS speaker,COUNT(*) AS n,COUNT(DISTINCT source_id) AS sources FROM v_group_claims WHERE contrast IS NOT NULL GROUP BY 1,2,3,4 ORDER BY n DESC,1,2,3,4
```

### Who testified, and in whose name

`not named in the report` means that somebody looked. An empty name is still to be looked for.

```sql
SELECT speaker,speaker_name IS NULL AS name_missing,COUNT(*) AS claims,COUNT(DISTINCT about_id) AS about_people,COUNT(DISTINCT source_id) AS sources FROM v_testimony WHERE standing=1 GROUP BY 1,2 ORDER BY claims DESC
```

### What people say of themselves, and whether they were free to speak

`coercion` empty means that nobody noted it, not that the person spoke freely.

```sql
SELECT date_text,coercion,predicate,words,source_id FROM v_testimony WHERE speaker='self' AND coercion IS NOT NULL AND words IS NOT NULL AND predicate='testimony' ORDER BY date_text IS NULL,date_text,claim_id
```

### Measures that touched a group

`reality = ordered`: it was ordered, not that it was done. `place_role` says if the place is where it was decided or where it applied. `named_by` says whose word the name is in that event.

```sql
SELECT e.date_text,e.type,e.reality,g.named_by,e.place,e.place_role,e.title_es,e.source_id FROM events e JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.GITANO' WHERE e.type IN('RULE','MEASURE') AND e.standing=1 AND e.date_from<='1783-12-31' ORDER BY e.sort_date,e.id
```

### What they did, and by what means

`from_text`: the text itself states the effect. An empty `mechanism` means none of the codes, or not known.

```sql
SELECT CASE WHEN g.named_by LIKE 'period%' THEN 'period' ELSE 'others' END AS named_by,i.domain,i.direction,i.mechanism,COUNT(DISTINCT e.id) AS events,COUNT(DISTINCT CASE WHEN i.basis='text' THEN e.id END) AS from_text FROM event_impacts i JOIN events e ON e.id=i.event_id AND e.standing=1 JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.GITANO' WHERE COALESCE(i.group_code,'COM.GITANO')='COM.GITANO' GROUP BY 1,2,3,4 ORDER BY events DESC,1,2,3,4
```

### A petition and the answer to it

Links between events are claims. No link means that nobody has recorded one.

```sql
SELECT e.date_text,e.title_es AS first,r.predicate AS link,a.date_text AS later_date,a.title_es AS later,r.basis,r.speaker FROM claims r JOIN events e ON e.id=r.object JOIN events a ON a.id=r.subject JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.VAQUEIRO' WHERE r.predicate IN('responds_to','carries_out','revokes','contradicts','follows') AND r.standing=1 ORDER BY e.sort_date,a.sort_date,a.id
```

### How large an event was, and who says so

From the lowest to the highest figure. Never the number of people named here.

```sql
SELECT e.date_text,e.title_es,z.aspect,z.unit,z.reach,z.lowest,z.highest,z.state,z.sources FROM v_event_size_range z JOIN events e ON e.id=z.event_id WHERE z.state<>'no_figure' AND z.unit IN('person','household') ORDER BY z.highest DESC,e.id,z.aspect
```

### Punishments, by sex and state

Who was whipped, banished or sent to the galleys. `state` tells an order from what was done, and `conditional` was to fall only if something happened: do not count it as done. `derived` rows were taken by a program from sentences already entered. **It is a floor, not a total**: about half of the people entered as convicted have no punishment here, because the sentence is told only in the text of the event. The next query counts them.

```sql
SELECT code,detail AS state,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(derived) AS derived FROM cases WHERE measure IN('penalty','conditional_penalty') AND standing=1 GROUP BY 1,2,3 ORDER BY people DESC,1,2,3
```

### Convicted, and with no punishment recorded

What the previous query leaves out. The sentence may be in the description of the event.

```sql
SELECT COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS convicted,COUNT(DISTINCT CASE WHEN p.id NOT IN(SELECT x.subject FROM penalties y JOIN claims x ON x.id=y.claim_id) THEN p.id END) AS with_no_punishment_here FROM claims c JOIN persons p ON p.id=c.subject WHERE c.predicate='takes_part_in' AND c.value='convicted' AND c.standing=1 GROUP BY 1 ORDER BY convicted DESC
```

### Punishments, by the documents that tell them and by period

`papers_of` is the archive series, not the court: the documents of a high court also tell the sentences of a village judge. `office_known` counts the rows where somebody says who decided.

```sql
SELECT papers_of,substr(date_from,1,2)||'00s' AS century,code,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(office IS NOT NULL) AS office_known FROM cases WHERE measure='penalty' AND standing=1 GROUP BY 1,2,3 ORDER BY people DESC,1,2,3
```

### Punishments, by who decided

`stated`: the source says who decided. `judge_in_the_case`: whoever judged the event of the sentence. `judge_of_the_case_we_matched`: the sentence names no event, and we took the only case of that person in that document whose dates allow it. Sentences with no office are left out.

```sql
SELECT office,office_basis,code,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources FROM cases WHERE measure='penalty' AND standing=1 AND office IS NOT NULL GROUP BY 1,2,3 ORDER BY people DESC,1,3
```

### Offences, by sex

Most rows come from the wanted notices of one gazette, so this is mainly a picture of that gazette.

```sql
SELECT code,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(derived) AS taken_by_a_program FROM cases WHERE measure='offence' AND standing=1 GROUP BY 1,2 ORDER BY people DESC,1,2
```

### Harms, and who says so

Counts only. Keep `speaker` and `modality` in view: they tell a complaint from a ruling.

```sql
SELECT code,COALESCE(sex,'not recorded') AS sex,speaker,modality,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources FROM cases WHERE measure='harm' AND standing=1 GROUP BY 1,2,3,4 ORDER BY people DESC,1,2,3,4
```

### Sums by kind, inside one system

Never add across `system`, `unit` or `per`. Rival statements of one sum are rival rows.

```sql
SELECT kind,direction,system,unit,per,COUNT(*) AS entries,COUNT(DISTINCT source_id) AS sources,MIN(quantity_min) AS lowest,MAX(quantity_max) AS highest FROM v_money WHERE standing=1 AND part=0 AND system IS NOT NULL GROUP BY 1,2,3,4,5 ORDER BY entries DESC,1,2,3,4,5
```

### Trades of women and of men

`code` is our sorting of the wording of each source, made by rules (`basis`). One person can have several.

```sql
SELECT t.code,COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS people,COUNT(DISTINCT c.source_id) AS sources,COUNT(DISTINCT c.value) AS wordings FROM claim_trades t JOIN claims c ON c.id=t.claim_id AND c.standing=1 JOIN persons p ON p.id=c.subject GROUP BY 1,2 ORDER BY people DESC,1,2
```

### Wages by the day, by sex

`sex` is that of the person, of the crew, or of the part of a mixed crew that the sum pays. `not recorded` means that the account does not say it: never read it as men. Two wages can be compared only when both pay one person: `one_person` = 0 is a sum for a crew, or one that does not say for how many. A boy counts as male: look at `term` in the claims before you speak of men.

```sql
SELECT who_kind,COALESCE(sex,'not recorded') AS sex,CASE WHEN each=1 OR for_how_many=1 OR who_kind='person' AND for_how_many IS NULL THEN 1 ELSE 0 END AS one_person,system,unit,COUNT(*) AS entries,MIN(quantity_min) AS lowest,MAX(quantity_max) AS highest,COUNT(DISTINCT source_id) AS sources FROM v_money WHERE kind='wage' AND per='day' AND standing=1 GROUP BY 1,2,3,4,5 ORDER BY entries DESC,1,2,3,4,5
```

### Stays in convents, hospitals, prisons and refuges

`only_ordered`: sent there, with no record that they arrived.

```sql
SELECT k.type AS institution,c.value AS capacity,COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS people,COUNT(DISTINCT c.source_id) AS sources,COUNT(DISTINCT CASE WHEN c.modality='ordered' THEN p.id END) AS only_ordered FROM claims c JOIN collectives k ON k.id=c.object JOIN persons p ON p.id=c.subject WHERE c.predicate='stays_in' AND c.standing=1 GROUP BY 1,2,3 ORDER BY people DESC,1,2,3
```

### Ties that are not kinship

Being accused in one case, or in one prison, is not a tie.

```sql
SELECT predicate,tie_kind,COUNT(DISTINCT MIN(subject,object)||MAX(subject,object)) AS pairs,COUNT(DISTINCT source_id) AS sources FROM v_ties WHERE standing=1 AND predicate IN('tied_to','partner_of','lives_with','travels_with','business_partner_of','master_of','employer_of','teacher_of','guardian_of','accuses') GROUP BY 1,2 ORDER BY pairs DESC,1,2
```

### Women and men who carry one name, compared

Compare inside one `area`: we read different documents in each. `people_with_the_name` is the denominator and `sources_on_them` is how much we read. Fewer women in the documents does not mean that fewer were affected.

```sql
SELECT area,named_by,measure,code,sex,people_named_here,people_with_the_name,sources_on_them FROM v_by_sex_and_group WHERE group_code='OCC.QUINCALLERO' AND measure='offence' AND code IN('theft','robbery','wounding') ORDER BY area,named_by,code,sex
```

### Charges that may be gendered

One series of documents at a time: of all the women, and all the men, whom it accuses here, how many of this charge, and who words it. `all_accused_of_this_sex` counts everybody accused or convicted there; for `of_them_charge_not_recorded` nobody has entered which charge it was, so every `people` is a floor. **Not a rate of the court**: these are the people we chose to read about.

```sql
WITH o AS (SELECT * FROM cases WHERE measure='offence' AND standing=1 AND who_kind='person'),pa AS (SELECT id,CASE WHEN instr(shelfmark,',')>0 THEN trim(substr(shelfmark,1,instr(shelfmark,',')+COALESCE(NULLIF(instr(substr(shelfmark,instr(shelfmark,',')+1),','),0),length(shelfmark))-1)) ELSE COALESCE(shelfmark,title) END AS papers_of FROM sources),acc AS (SELECT papers_of,sex,who_id FROM o UNION SELECT pa.papers_of,COALESCE(p.sex,'not recorded'),c.subject FROM claims c JOIN persons p ON p.id=c.subject JOIN pa ON pa.id=c.source_id WHERE c.predicate='takes_part_in' AND c.value IN('accused','convicted') AND c.standing=1 AND COALESCE(c.stance,'')<>'denies'),den AS (SELECT papers_of,sex,COUNT(*) AS n,SUM(NOT EXISTS(SELECT 1 FROM o WHERE o.who_id=acc.who_id AND o.papers_of IS acc.papers_of)) AS nc FROM acc GROUP BY 1,2) SELECT o.papers_of,o.code,o.sex,COUNT(DISTINCT o.who_id) AS people,den.n AS all_accused_of_this_sex,den.nc AS of_them_charge_not_recorded,GROUP_CONCAT(DISTINCT o.voice||': '||COALESCE(o.speaker,'nobody')) AS who_says_it,SUM(o.derived) AS taken_by_a_program FROM o JOIN den ON den.papers_of IS o.papers_of AND den.sex=o.sex WHERE o.code IN('sorcery','witchcraft','false_sanctity','sodomy','bigamy','concubinage','adultery','prostitution','procuring','cross_dressing','infanticide','abortion','estupro','sexual_force','sexual_touching','solicitation') GROUP BY 1,2,3 ORDER BY 2,1,3
```

### Belonging: who gives the name to women and to men

`all_of_this_sex` is everybody of that sex of whom somebody says something about that name. `stance_supplied` rows were read as "affirms" by the program.

```sql
WITH g AS (SELECT v.*,COALESCE(p.sex,'not recorded') AS sex FROM v_group_claims v JOIN persons p ON p.id=v.who_id WHERE v.standing=1),t AS (SELECT group_code,sex,COUNT(DISTINCT who_id) AS n FROM g GROUP BY 1,2) SELECT group_code,sex,voice,speaker,stance,COUNT(DISTINCT who_id) AS people,t.n AS all_of_this_sex,COUNT(DISTINCT source_id) AS sources,SUM(COALESCE(assumed LIKE '%stance%',0)) AS stance_supplied FROM g JOIN t USING(group_code,sex) WHERE group_code IN('COM.XUETA','REL.MORISCO','COM.GITANO','REL.CONVERSO','COM.AGOTE') GROUP BY 1,2,3,4,5 ORDER BY 1,2,6 DESC,3,4,5
```

### Belonging: does the child of a named mother, or a named father, carry the name?

Pairs recorded here. It is not a rule of descent: the pairs are few. `named_by` says whose word the name of the parent is, and `child_has_it_from_the_period` counts only children whom somebody of the time calls so. `other_parent_too`: the other parent has the name as well, so the pair says nothing about which of the two passes it on.

```sql
WITH nm AS MATERIALIZED (SELECT who_id AS subject,group_code AS value,MAX(voice LIKE 'period%') AS of_the_time FROM v_group_claims WHERE stance='affirms' AND standing=1 AND who_kind='person' GROUP BY 1,2),pr AS (SELECT nm.value AS group_code,c.predicate,CASE WHEN nm.of_the_time THEN 'period' ELSE 'others' END AS named_by,c.subject,c.object,c.source_id,(SELECT x.of_the_time FROM nm x WHERE x.subject=c.object AND x.value=nm.value) AS kid,EXISTS(SELECT 1 FROM claims d JOIN nm y ON y.subject=d.subject AND y.value=nm.value WHERE d.object=c.object AND d.predicate IN('father_of','mother_of') AND d.predicate<>c.predicate AND d.standing=1) AS both_ FROM claims c JOIN nm ON nm.subject=c.subject WHERE c.predicate IN('father_of','mother_of') AND c.standing=1 AND c.object IS NOT NULL) SELECT group_code,predicate,named_by,COUNT(DISTINCT subject||object) AS pairs,COUNT(DISTINCT CASE WHEN kid IS NOT NULL THEN subject||object END) AS child_has_it_too,COUNT(DISTINCT CASE WHEN kid=1 THEN subject||object END) AS child_has_it_from_the_period,COUNT(DISTINCT CASE WHEN both_ THEN subject||object END) AS other_parent_too,COUNT(DISTINCT source_id) AS sources FROM pr GROUP BY 1,2,3 HAVING pairs>=5 ORDER BY 1,2,3
```

### Kin who do not carry the name

Wives, mothers and children known through somebody else. It does not say that the name was theirs.

```sql
SELECT group_code,named_by,predicate,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT kin_id) AS kin,COUNT(DISTINCT source_id) AS sources FROM v_kin_without_the_name GROUP BY 1,2,3,4 ORDER BY kin DESC,1,2,3,4
```

### Where somebody gives sex as the reason

`argument` is a reading by somebody, ours included. Keep it apart from what a source says.

```sql
SELECT found_in,what,COALESCE(speaker,'not_recorded') AS speaker,stance,COUNT(*) AS n,COUNT(DISTINCT source_id) AS sources FROM v_sex_as_reason GROUP BY 1,2,3,4 ORDER BY n DESC,1,2,3,4
```

### A timeline beside the reading behind it

Cases by decade, with the documents read and how much was read of the series. **A rise here may be a rise in our reading**: where `issues_read` is `unknown`, no curve may be drawn as if it were history.

```sql
SELECT substr(e.date_from,1,3)||'0s' AS decade,COUNT(DISTINCT e.id) AS notices,COUNT(DISTINCT e.source_id) AS sources,COALESCE(f.id,'no search noted') AS search,COALESCE(CAST(f.units_read AS TEXT),'unknown') AS issues_read,COALESCE(CAST(f.units_total AS TEXT),'unknown') AS issues_that_exist FROM events e JOIN sources s ON s.id=e.source_id LEFT JOIN searches f ON f.id=s.found_by WHERE s.type='gazette' AND e.standing=1 AND e.date_from IS NOT NULL GROUP BY 1,4 ORDER BY 1,4
```

### Texts ready for a page, in Spanish and in English

A profile needs a summary and, if there is matter for it, a life story. What is missing in one language is missing: never fill it on the page.

```sql
SELECT level,COUNT(*) AS people,SUM(summary_es IS NOT NULL) AS summary_es,SUM(summary_en IS NOT NULL) AS summary_en,SUM(life_story_es IS NOT NULL) AS life_story_es,SUM(life_story_en IS NOT NULL) AS life_story_en,SUM(translation_status='reviewed') AS reviewed FROM persons GROUP BY 1 ORDER BY 2 DESC
```

### What has no English yet

The page must show the Spanish, marked as Spanish, where there is no English.

```sql
SELECT field,n,without_english FROM v_untranslated ORDER BY without_english DESC
```

### What was searched, and what was not found

Look here before you say that there are no documents. Empty units mean unknown.

```sql
SELECT question,where_searched,status,units_total,units_read,units_with_findings,limits FROM searches ORDER BY status,id
```

### What the claims rest on

Most have no transcription yet.

```sql
SELECT evidence,COUNT(*) AS claims,COUNT(DISTINCT source_id) AS sources FROM claims WHERE standing=1 GROUP BY 1 ORDER BY claims DESC
```

### Documents to read first

Those that hold up most claims without a copied word.

```sql
SELECT shelfmark,type,claims,without_words,image_claims_without_page FROM v_to_transcribe ORDER BY without_words DESC,source_id
```

## Not in the public copy

These need columns about how we work, which only matter to whoever works on the database:

- v_event_versions
- v_joins
- Events whose sources disagree
- Inside one community: who is charged, punished, harmed or paid
- People who may be one person
- A hypothesis, with what speaks for and against it
