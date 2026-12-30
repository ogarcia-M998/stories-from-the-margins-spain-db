# Why the database is built this way

> Written for the working database. This repository holds the public copy of it: the same people, events, claims and identifiers, without the tables about how we work. `data/DICTIONARY.md` lists what is here.

Marginalia records lives, communities and events at the margins of society in Spain and its empire. This page explains the choices behind the design.

- Every table and field: [data dictionary](data-dictionary.md).
- How the tables connect: [diagram of every table, field and join](DIAGRAM.md), also [in Spanish](DIAGRAM.es.md).
- Working examples: [queries](../data/DICTIONARY.md).
- How to enter data: [extraction guide](EXTRACTION_GUIDE.md), [decision rules](DECISION_RULES.md) and [allowed keys](batch-keys.md).
- How to join, refute or withdraw: [decisions](decisions.md).

## A claim, not a fact

Two documents can disagree about the same person. A plain table of people would have to choose one and lose the other. So the centre of the database is `claims`. **One row says that one source says one thing** about a person, an event or a collective. It reads: *subject, predicate, object or value*. The claim keeps its source, its page and its date, and points to the words it rests on, where we have them.

The rows in `actors` (people and collectives) and `events` are summaries worked out from the claims. The date, place, reality and size of an event are claims too, each with its source, so two versions of an event stand side by side whichever was entered first. `date_disputed`, `place_disputed` and `type_disputed` warn that there is more than one.

Nothing is deleted when it turns out to be wrong, and three things are kept apart:

- **We were wrong**: `corrected` or `refuted`.
- **It was true and something replaced it**, such as a sentence changed on appeal: `superseded`, with a link to what came after.
- **It was really said and later denied by whoever decides**: `overruled`.

### Which columns of `claims` go with what

The table has many columns, and most of them have nothing to say about most claims. To begin, read the view `v_claims_short`: the same rows, with names in place of identifiers and the few columns that nearly every claim has. Its column `also_filled` names what else that claim holds. An empty column never means "no": it means that nobody said it, or that nobody noted it.

| To know | Columns | On which claims |
|---|---|---|
| What is said | `id`, `subject`, `predicate`, `object`, `value` | All. A tie, or a part in an event, has an `object`. An age or a trade has a `value` |
| In which word of the source | `term`, `term_unconfirmed`, `contrast` | Names, groups and trades. `contrast` only where somebody denies a name and puts another in its place |
| When it happened | `date_text`, `date_from`, `date_to`, `date_kind`, `date_end`, `date_end_to`, `date_basis`, `sort_date` | Any that has a date. The two ends serve what lasted: a stay, a trade, an event |
| When it was said | `date_said`, `said_from`, `said_to` | Where the document is later than the fact: above all `native_of`, and testimonies |
| How the document counts time | `date_as_written`, `calendar` | Only where the document does not count as we do |
| Where | `place_text`, `place_id`, `place_confidence`, `place_words` | Stays, origins, homes and the places of events |
| How somebody moved | `presence`, `sequence`, `journey`, `duration`, `why` | `was_in`, `resides_in`, `stays_in` and `takes_part_in`. `sequence` and `journey` only where the source tells the order |
| Which tie, and how it is known | `tie_kind`, `basis`, `probability`, `arguments` | `tied_to`, `father_of` and `mother_of` have a kind. `probability` and `arguments` go with what we infer, and with doubts about who is who |
| Who says it | `speaker`, `speaker_id`, `speaker_name`, `voice` | All where somebody noted it |
| How freely, and through whom | `coercion`, `on_behalf_of`, `heard_from`, `said_in` | Above all `testimony`, and what comes out of one: names, groups, ties |
| With what force | `modality`, `stance`, `grounds`, `decided_by` | `modality` on all. `stance` and `grounds` on names, groups and charges. `decided_by` on sentences and what they order |
| On which document | `source_id`, `page`, `method`, `evidence`, `made_by`, `assumed` | All, except ties that only we infer |
| How sure the reading is | `reading_confidence`, `interpretation_confidence`, `alternative_reading` | Only where the reader said so |
| Whether it still stands | `status`, `standing`, `reason`, `undermined` | `status` and `standing` on all. The others only where something changed |

`standing = 1` means that a claim still stands. When something is refuted, whatever rests on it is marked in `undermined`.

## The sources stand apart

The documents and their words are kept away from everything we say about them, so that anyone can check us or read the evidence differently. Every table belongs to one layer, and the [data dictionary](data-dictionary.md) says which:

1. **Sources.** `sources` lists the documents and on what terms their words may be published (`reuse`). `v_sources` shows how close we have come to each: its image, an automatic text, a study, or only a catalogue entry. `readings` lists what was read and what was not, and how much of it was copied.
2. **Passages.** `passages` holds words copied from a document and nothing else. No summary, no score, no modern spelling of ours. `words_by` says whose words they are, because the entry in an archive catalogue is not the document. `passage_locations` says on which folios and images they stand and who read them. `passage_checks` records each second reading, whether it was blind, what differed and which reading is preferred.
3. **Statements.** `claims` and the tables around it: what we say that the sources say.
4. **Analysis.** Joined persons, summaries, links, inferred ties and hypotheses.

A passage is never edited or deleted. Its identifier depends on its letters, and the build stops if one changes or disappears. A better reading is a new passage. A quotation is accepted only if the report where it was first written down shows it, letter by letter, as somebody else's words. The rest wait in `unverified_quotes`, which is not evidence. A passage that turned out to hold words of ours is withdrawn, and `withdrawn` keeps its text and the reason.

`claims.evidence` says what each claim rests on: words transcribed, words of a cataloguer or scholar, a quotation still to confirm, no transcription yet, or our inference. **Most claims have no transcription yet.** `v_to_transcribe` lists the documents to read again.

`support_gaps` says why a statement has no words that support it. The search for pages stopped on 28 December 2026, and 9,845 statements entered from a reading were still without them. Each was put under one code: `own_deduction` (we deduce it), `no_copy` (nobody could check it here), `words_fall_short` (the words we hold do not say it, or not all), `page_says_otherwise` (it may be wrong) and `not_checked` (still to be checked, which is not a failed search). Only `page_says_otherwise` was read line by line. A program sorted the rest from the reports, checked on samples, and some can be under the wrong code. **A statement without a row here is not thereby supported**: most of those that the program makes from an event have neither words nor a row.

`term` and every field called `words` pass a stricter test: the words must be quoted as the words of **that** document, not of another one in the same report. What does not pass it is in `term_unconfirmed` and `our_words`. About 2,000 names and most charges from the gazette are there today: the report gives the word, but does not show it between marks beside its document.

That a passage is linked to a claim does not mean that it proves it. `passage_links.relation` is `supports` only when a reader has judged so, or when the very words of the claim stand in the passage. The rest are `not_judged`.

`names_person` tells whether the quoted words name the person of the claim, only the rest of the passage does, or neither. A claim can be true with `not_named`: a list or a heading says elsewhere who it is. But the words alone do not show it, so say so when you quote them. A program works it out, and an odd spelling can escape it. When a reader finds that some words do not say what the claim says, that link becomes `not_judged` with the reason, and prevails over the rule.

Two limits. Nearly all readings from images were made by an AI model, not by a palaeographer, and `reader` says so. And the test proves that we copied our reports faithfully, not that the first reading was right: for that, go back to the image.

The folder `generated/evidence/` holds the first two layers alone.

## Lives, not only cases

Marginality decides who enters the database. After that, everything the documents say about the person is recorded: birth, kin, work, journeys, houses, goods, faith, friendships and ordinary days. `concerns` on an event is worked out by the program, the same way for everybody: `marginalisation` when a group name, a charge or a measure against a group stands behind it, `life` when nothing of the kind is recorded. Readers do not enter it, because two of them never agreed on it. An ordinary event needs no impact. Life stories follow the order of the life and do not open with the accusation.

Cases that are already well known enter like any other. `novelty` says how new a finding seems; it never decides whether it is kept.

## A route through a life

`v_stops` gives every place in the record of a person, a collective or an event, in order. Each stop says:

- **what the place was**: where they were born, lived, passed through, were held, were sent, were only sought;
- **who says otherwise** (`stance`): a place that a speaker denies stays in the list, with `was_there = no`;
- **whether that puts them there** (`was_there`): `stated` by a source, `implied` when nobody says it in so many words but they married or took part in something there, the text of the event shows them there, or we deduce it, `legal` for a domicile in law, `origin`, `after_death`, `unknown` or `no`;
- **where the order comes from** (`order_from`): a date, the order in which the source tells it, or unknown;
- its date and kind of date, the certainty of the place, the rival places, and the source.

`v_route_steps` joins one stop to the next and says how: the source tells the journey, the speaker gives the order, or only we join them because one date is earlier. `draw = 0` means that no line may be drawn. **A line is never the road they took.** Nor is a line drawn when only the dates join a place to the larger one that holds it (Menorca and Ciutadella, in Menorca): one document is more exact than the other, and nobody is said to have travelled. No line is drawn from or to a place whose meaning we only assumed, between two rival birthplaces, or to a trial held when the person was dead or absent.

Both are saved as tables too, `stops` and `route_steps`, for questions about everybody at once.

The same data answers who passed through a place, how the people of a group moved (`v_group_moves`, with the number of people behind each line) and who may have been in one place at one time (`v_same_place`, which never says that they met).

Two warnings. The meaning of most places of events was settled by reading our own descriptions, not the documents again: `meaning_assumed = 1` marks them, and `was_there` is then `unknown`. And most people have one or two located stops, not a route.

## Who speaks, and with what force

Most of these documents were written by courts, officials and priests. We cannot treat their words as neutral. Each claim can say:

- `speaker`: the person concerned, a neighbour, a judge, a physician, a modern scholar, ourselves.
- `speaker_id`: which witness, which court. When the report does not say, the field says so.
- `modality`: recorded, alleged, charged, ruled, ordered, deduced or asked. An order is not proof that it was carried out, and a question put to a witness is not a statement.
- `said_in`, `heard_from`, `on_behalf_of`, `decided_by`: in what act it was said, who told the speaker, for whom a lawyer speaks, which office decided.
- `stance`: whether the speaker affirms, denies, doubts or only reports.
- `coercion`: whether the speaker was in prison, threatened or tortured.
- `why`, on a place: why somebody moved, stayed or left, according to the speaker. It is new, and still empty.

There is no single score of confidence. Whether the text is read correctly, whether it means that, and whether this is the same person are separate questions, with separate fields. They are estimates. None of them measures whether the thing happened. Do not multiply them.

## People and collectives: one list of actors

**A person, the women of a street, a guild and a royal council are all somebody that a claim can speak of.** They act, suffer, own, are named and are judged. So they stand in one table, `actors`, with the same fields: names of groups, dates, sources, summary. `kind` says `person` or `collective`. The word comes from the study of networks and has nothing to do with the stage.

| `form` | What it is | Example |
|---|---|---|
| `person` | One human being | |
| `people_together` | People whom a document names, counts or only mentions together, with or without their names. They need not have known each other | "The poor who came to the door", "some gitanos" |
| `lasting_group` | It goes on in time with people who belong to it, and has no office | A family, a household with its servants and lodgers, a gang, a work crew |
| `site` | A place with whoever was kept, lived or worked there, without officers of its own | A galley, a brothel |
| `institution` | It has offices, rules or powers | A court, a convent, a gaol with its warden, a confraternity, an aljama |
| `not_sorted` | A collective whose type has not been said, or is "other" | |

The program works `form` out from `kind`, `type` and whether the collective is described as an institution. Nobody writes it, and it claims nothing about the past.

**A gaol, a convent or a hospital is a building and a body, and the documents use one word for both.** If it acts, owns, judges or is spoken to, it is the collective. If somebody is only held, buried or seen there, it is a place, and goes in `places` through the claim of that person.

- **An empty field that does not apply is not an unknown.** Birth, death and `life_id` are only for people, and `type`, `place` and the fields of institutions only for collectives. The description of each field says so, and the database refuses the wrong one.
- **Ties of kinship may start or end in a collective**: "the children of Pedro" is one. Those claims stay as they are. What a collective does not have is a birth, a death and a joined life.
- **Never add the two kinds.** Several hundred collectives are only people whom a document names together, and some of those people may be here by their name as well. Count people with `kind = 'person'`, and collectives apart. How many people a collective had is in `measures`, if a document says it.
- **The groups of a collective come only from claims about the collective itself.** A council that judged conversos does not take that name.
- **The old tables are still there as views**: `persons`, `collectives`, `institutions` and `institution_names`, with the same rows, columns and identifiers. Batches keep the sections `persons` and `collectives`.

## Who had the power: institutions

A court, a council or a parish is a collective like any other, so that it can be a party, speak, or have members. What makes it an institution stands in the same row of `actors`, in `institution_kind`, `institution_unit` and its note, and `institutions` is a view of those rows. There is no second list of bodies, and so nobody has to say that two entries are one. The names that documents and our records give it are in `names`, with those of people.

Five questions are kept apart, because a source may answer one and be silent about the rest:

| Question | Where | What it needs |
|---|---|---|
| What was it? | `actors`: `institution_kind`, and whether it is one body or a whole that we cannot tell apart (`system`) | |
| Whom did it answer to, where did it sit, over what could it act? | `institution_relations` | A source and a date for each step. A seat is a relation, because courts move |
| What could it do? | `institution_powers`: it has the power, claims it, or is told that it does not have it | The words of the source |
| What did it do, through which officer? | `institution_acts`, tied to an event or to a claim | `basis`: the words name it, or we know it from the case, from the town, or only from the shelfmark |
| Who wrote this document? | `source_makers` | The same `basis`. **It is not who speaks in it**: the writ of a court carries the words of both sides |

- **A guess from the shelfmark is marked as a guess.** `from_the_shelfmark` can never be sure 3.
- **A kind is enough when the body is not known.** A parish book whose parish nobody has entered gets `source_makers.kind = parish`, and no invented parish.
- **The words already entered count.** `institution_names` holds the names that our records use. The program compares them, letter by letter, with who speaks, who decided and who caused an effect, and writes `institution_mentions`. No old claim is changed.
- `v_institution_effects` goes from the body to whom it touched. `v_naming_and_power` puts beside each name given to somebody **what the voice that names could do** and what is recorded as happening to the one who is named. Neither says that the one caused the other.
- What it does not say: that an institution without rows did nothing. It means that nobody has read it for this.

## A group is a name that somebody applies

`groups` holds names such as agote, xueta, gitano or morisco, each with a definition and with what it does not include. A claim with predicate `group` means that a speaker applied that name to a person. Every view that counts groups says who named: the period, a scholar, a cataloguer or us. It does not mean that the person "was" that. If the person denied it, the denial is another claim. A surname, a trade or a parent never gives anyone a group.

If somebody denied the name, the word denied is in `term` and what they put in its place is in `contrast`. Any other word that classes a person, such as "cristiano viejo", is a claim `called`, so that the unmarked side is recorded too. `level` says why we follow a person, and `study` through which area we reached them. Neither is an identity.

The groups are not all alike. Some are names of communities. Others are a legal condition, a trade, a religion or an illness. The first part of the code shows which.

## A charge is not an identity

What somebody was tried for goes in `offences`. How the case ended goes in `outcomes`, and what was imposed goes in `penalties`, with its amount and whether it was ordered or carried out. What somebody is said to have suffered goes in `harms`. What a speaker says about a person's will is a code `consent.*`, and we never infer it from silence. What was examined as evidence is a claim `proof`.

So a person tried for sodomy is a person with a charge. The database does not turn that charge into a kind of person. Some names are also charges (judaizer, sorcerer, vagrant, bandit…): the program refuses them on an event or a collective, and takes them on a person only as somebody's word. A sentence is never a name either: the program refuses it, except for a condition that a ruling itself makes, such as freed. A charge that somebody denies is a claim with `stance: denies`. It shows as `denied_offence`, and no count takes it for a charge. What a case is about goes in `events.offences`, in our coding, and names nobody. For the same reason there is no group for delinquents, for queer people or for the mentally ill.

## Joining people can be undone

The same man may appear in three documents, or two men may share a name. Each appearance is a `record`. A `person` gathers the records that we judge to be the same human being. Each joining is a decision, with a probability and a reason. It can be cancelled, and nothing of it remains. `redirects` in the public copy, and `records` here, lead from every old identifier to the present one. Two events, two collectives or two places found to be one are joined in the same way: the old identifier stays in `redirects`, with the one in use in `entity_id` and what it is in `kind`.

Records are joined only at 95 out of 100 or more, and never on a name alone. Lower cases stay apart, linked by `possibly_same`.

Between the two there is the **joined life** (`lives`, with an identifier V-…). It groups persons of whom it is at least 80 sure that all are one human being, with some reason beyond the name and the title. Nothing of theirs is moved: each person keeps its identifier, sources and words. `life_persons` gives the probability and the arguments of each one, `life_stops` and `life_route_steps` give one route in order of time, with the person of each stop, and `rests_on_join` marks the stretches that no source tells. `life_clashes` keeps what does not fit. To count human beings and not records, count `COALESCE(life_id, id)` in `persons`. A person is in one life at most, and cancelling the decision undoes it.

Ties between people carry a `basis`. *Written* means that a source states the tie. *Inferred* means that we propose it, with a probability and arguments for and against. A written tie without an estimate shows "no estimate", not a number. A parent can be by birth, adoptive, foster or step. `tools/path_doubt.py` gives the doubt along a line of kinship, as a range.

## The reasons that documents give

**On what basis a speaker defines a group** goes in `group_bases`: blood, trade, way of life, religion and others, one row for each, with the exact words, and also when the speaker rejects it. The view `v_group_bases` puts beside it the older `grounds`, which have no words, and says in `said_by` whether the speaker of the document, a modern scholar or we say it. Never count the three together. Most names have no basis noted: that is our gap, and not a speaker who gives none.

**What a speaker says must follow from the name** goes in `group_consequences`. The view `v_basis_name_consequence` joins ground, name and consequence, and says in `tied_by` whether the document ties them or only we do.

**When the words do not say on what basis**, that is noted too. `basis_readings` has one row for each mention read for this, with `said`, `silent` or `unclear`. The view `v_basis_readings` is where to count: of so many mentions read, so many give a ground. A mention without a row has not been read, and is never counted as silent.

**What a speaker says of those who bear the name** goes in `group_attributes`: a trait or a deed, affirmed, denied, mocked or reported. The view `v_group_attributes` puts the documents and the literary works side by side, each with its level. The view `v_denials` keeps four denials apart: of the name, of the ground, of a trait and of the treatment.

**A rule that somebody invokes** goes in `rules_invoked`: which rule, what it orders as that speaker tells it, whether the document copies, summarises or only names it, and whether we have read the rule itself. It is not proof that the rule existed or said so.

A document may call somebody a slave or a vaquero, and it may also argue: this woman was born free, those men pay their taxes. Four tables keep those reasons apart from what happened and from what people were called. `argument_texts` holds each occasion on which somebody speaks. `arguments` holds each reason, with its exact words. `argument_links` says which one answers, settles or repeats which other. `argument_readings` holds what a reader thinks an argument does, with what speaks against it and whether a person has accepted it.

The view `v_name_beside_own_words` puts the name that somebody else gives a person beside what that person says of themselves in the same document. It does not say that one answers the other. If nothing they say is about the name, that is what we recorded, and not proof that they said nothing.

**Literary works.** The book is a document like any other: it is in `sources`, with its `type` (novel, play, song…) and the `role` of literature, and its words are in `passages`, with `edition_id` filled. What it tells is another matter. `works` holds the novel, the play or the song, above the books that carry it, and `work_editions` says which book carries which work. `characters`, `episodes` and `portrayals` keep what the work says about a group, who says it there, and what happens in the story. A character is not a person and a scene is not an event, so nothing invented enters a count, a map of events or a network. The build stops if a statement about somebody real rests on the words of a work that presents itself as invented. If a work says that it tells the truth, or mixes both, a reader may join a statement to one of its passages, with a reason, and no rule ever does. If a character is taken from a real person, `real_person_id` points to them, and their record does not change.

**Who says what, and whether they say yes or no to it**, has tables of its own. `sayings` holds each time that somebody speaks, one inside another. `statements` holds what can be said, apart from who says it. `stances` joins the two: this saying affirms or denies that statement, puts it in an "if", asks it, leaves it open, calls for it or forbids it, in these words. `stance_markers` holds words such as "it seems", `idea_words` the word used for an idea, `interpretations` what a signed reader infers, `question_replies` how each question was met, silences too, and `unknowns` what the text leaves open. `saying_texts` says which passages were read, and by how many readers. They read again passages that are already here, so they are never counted with `claims`; `stances.claim_id` joins the two where they say the same. [SAYINGS.md](SAYINGS.md) gives the rules.

**What was looked for in each text** is kept too, because an empty table does not say whether nobody looked. `reading_pass` has the answer that a reader gave to each question of the one pass: `filled`, `nothing`, or `not_done` with the reason. `passages_left_out` has the passages that were not taken apart into who says what, and why. The view `v_reading_pass` shows every text against every question, with `not_asked` where nobody has answered, and `v_passages_apart` counts what is taken apart, left out and still to do. Texts entered before 29 December 2026 are `not_asked`: for them an empty table proves nothing. The list of questions says which tables each one fills. Every new table or field is put in it when it is made. [READING_PASS.md](READING_PASS.md) explains it.

An argument is always somebody's. It is never a fact, it gives nobody a group, and no count of people or events looks at it. Their number measures nothing: a long lawsuit has many and a short letter has few. The build refuses an argument whose words are not, letter by letter, in a passage of its document. In the files that contributions bring, the fields are called `source`, `text`, `from`, `to`, `on` and `speaker`: here they are `source_id`, `text_id`, `from_id`, `to_id`, `argument_ids` and `speaker_label`. [ARGUMENTS.md](ARGUMENTS.md) gives the rules.

## The tables not told above

Every table and every join is drawn in the diagram. These have not been named yet on this page:

- `entities` lists actors and events together, so that a claim can point to any of them. `redirects` leads from every old identifier, of a person, an event, a collective or a place, to the one in use.
- `claim_links` says how one claim depends on another. `place_readings` holds the possible places of a claim that could be in more than one, and `place_wordings` every name that the claims give to a place, with how many times, where we put it and why we could not when we could not.
- `page_numbers` says what the number in `page` counts: the page printed on the paper, the order of the page inside the file, an image or a leaf. The *Gaceta de Madrid* is entered in both ways, and there "4" may be the fourth page of a file that holds the printed pages 532 to 537. The names of those files give the printed pages, so the program works out one number from the other, and `in_file` opens the page: the link of the document and `#page=4`. Where nothing says which it is, `counts` is `page`. It joins every other table by `source_id` and `page`.
- `sources` is one list for documents of every kind, and `passages` one list for the words copied from them. `type` says what sort of thing a document is. `role` says what it is to us: a document of the time, literature, a modern study, a finding aid or a report of ours. A program works the role out where the type leaves no doubt (`role_from` = `rule`). A book may be old or modern, so its role is empty until a reader judges it. Before you count documents, say which roles you count. A new kind of document, such as a map or a recording, is a new `type` and not a new table.
- `work_passages` is a view of the passages that belong to works, with the columns that it had when it was a table.
- `source_read_in` names the study in which we read of a document that we have not opened ourselves. The claims then rest on the document, with `method` = `study`.
- `primary_sources` names the document behind a study or a catalogue entry that we read instead of it. It is a reference, not a reading. `source_remarks` holds what somebody says about a document: that it is forged, misdated or a copy.
- `events.freedom` says in what way somebody gets out of slavery or captivity, or is refused it: declared free by an authority, freed by whoever held them, paid for, by law, with a condition. It stands beside the type, so that a lawsuit stays a lawsuit and one question finds every freedom. A freedom declared by a court or a government is a right and not a `GRACE`. `DEATH_IN_CUSTODY` is a type of its own, and does not say whose fault a death was.
- `corrections` keeps every error found in the data, with the value before, the value after and the reason.
- `saying_roles` says who takes part in a saying, and how. `stance_records` joins a stance to what another table already keeps of it: an argument, a passage of a work or an event.
- `trait_ideas` puts a trait kept in `group_attributes`, or in a portrayal, under one plain idea. The view `v_words_said` then sets those traits beside the words of the texts broken down: who says what of whom, in which words, and whether they affirm it. `against`, there and in `idea_words`, marks an idea that is the contrary of the words, so that whoever denies having had money counts as poor. The ideas are ours and the texts are chosen, so it counts nothing. `voices` gives each speaker of that view a name in both languages, and says whether it is one of those whom the document sets apart, somebody who speaks for them, or somebody else. That is one value for the whole document, and `voice_sides` gives the side for one group apart, where a reader has judged it. `voice_people` joins a speaker to the person or the character that it is. `profiles` gives sex, rank and living as the text shows them, one value each, and `judgements` what readers judge: the power of the speaker, whether the words favour those spoken of, and how a work treats a character. `phrase_groups` says under which group a phrase is shown when its words name none, and whether it speaks of the group or of one person. It puts nobody in a group.
- `cases` puts charges, endings, punishments and harms in one list, and `event_sizes` gives the lowest and the highest figure for each event. They are the views `v_cases` and `v_event_size_range`, saved.
- `vocabulary` holds every code with its labels, and `meta` the release, the licence and the warnings. Where a list is long, `vocabulary.family` gives the wider heading of each code, which is itself a code of the list `<vocabulary>_family`. Only `idea` has families today: they tell what an idea is about, and not whether it praises or blames.

`claims.voice` is worked out when the public copy is made: whether the word is of the period, of the period but told by a modern study, of a modern scholar, ours, or not recorded.

## Places through time

`places` holds each place once, with its name, province, region and country **of today**. The names are in Spanish. `name_en`, `province_en`, `region_en` and `country_en` give the usual English one, and only where it is another (Burdeos, Bordeaux): if they are empty, show the Spanish one. An AI model wrote them, and nobody has compared them with a gazetteer. The list is `pipeline/schema/place-names-en.json`. What it was called, what it was part of and who ruled it changed, so each of those is a row of its own, with its dates and its document:

- **`place_names`**: a name that the place had, in which language, and whether it is the one of a document, of the authority, of the people there or an old one.
- **`place_relations`**: what the place was `part_of`, by whom it was `ruled_by`, which court or bishopric it belonged to (`court_district_of`, `diocese_of`), which earlier place it `continues`, from which it `split_from`. The other end is a place, or a collective such as a court or a lord. If an event brought it about, a treaty or a sale, the row names it.

**A date says no more than the document.** `1512` means that it was so in 1512. `1659-11-07..` means from that day on. The years in between two documents stay empty, and nobody fills them.

The view `v_place_history` lists all that is recorded of a place. The view `v_place_at` takes each dated place in somebody's life, or in an event, and says who ruled it **at that date**. A town takes what is recorded of the county that it was part of, so a treaty about a county is entered once, on the county. `holds` says how far it can be trusted: `yes`, `since` (it began before, and nothing here says when it ended) or `perhaps`.

There are no old borders drawn on a map. We have no source for their lines that can be published, and a line drawn by guessing would look like a fact.

## One shape for every date

The database keeps three times that must not be mixed: when something happened (`historical`), when it was said or written down (`documentary`), and when we read or corrected it (`research`). Each stays in the table where it belongs. The view `v_times` puts them all in one shape, one row for each date: what it dates, its two limits, how exact it is (`precision`), how the range is to be read (`date_kind`), and the calendar and the words of the document.

`date_basis` says how the date of a claim is known: the document states it, we took the date of the document, we worked it out from an age, we placed it before or after something else, or a study gives it. It is empty where whoever entered it did not say.

`date_from` and `date_to` are always in our reckoning. `calendar` has codes for the ways of counting that the documents use, those of France included: the year from Easter, and the republican calendar.

## What is general and what belongs to Spain

The database is about Spain and its empire. Its structure is not tied to them: a case from France enters by the same tables and the same steps, and a test of the program (`a_case_from_france_enters_like_any_other`) enters one, invented, every time that something changes. There is no project or country above the rest, and none is needed: a case has places, and a place has a country.

| Part | Would it serve for another country? |
|---|---|
| Sources, passages, claims and their details, people and joined lives, events, places and routes, sayings, arguments, literary works | Yes, as it is |
| Names of groups, their grounds and consequences, and the impact of events | Yes. They describe how somebody is set apart, wherever it happens. The list in `groups` is the one of these documents |
| Codes of money | One for each kingdom. Those of France are there (`TOURNOIS`, `PARISIS`, `FRANC`). Another country adds its own beside them |
| Predicates such as `vecino_of` | It names an institution of these kingdoms. Elsewhere `resides_in` and `status` serve |
| Checks that know a date, such as the years of the Inquisition or the end of slavery | They look at the country of the place, and are silent about others |
| `claim_trades`, and the program that compares a claim with its words | They know words in Spanish, Catalan and Latin. In another language they judge nothing, so nothing false comes out, and a reader has to look |
| `sources.pares_id`, and the rules of `names.loose_key` for old spellings | No. They serve the Spanish archives and the languages of these documents |
| `places.province`, `region` and `country` | They are those of today, for any country. Who ruled there at the time is in `place_relations` |

## Identifiers

Persons, events, collectives, claims, sources and passages each have an identifier that is given once, written into the batch and never changed: not when a page is added, a shelfmark corrected or two people joined. A ledger keeps every identifier ever given. The build stops if one disappears without a decision that names it.

## Economic life for its own sake

Documents about trials show people in trouble. A database built only from them would find authority everywhere. So wages, rents, debts, dowries, taxes, prices and property are recorded **whenever a source gives them**. No conflict and no label is needed. `money` holds sums, and `claim_codes` holds household, housing, tax status, literacy and hunger. Each is a statement at a date, by a speaker.

### Money

The amount is kept as the source counts it. The builder also works out a figure in the smallest unit, when it can. **Never add sums across systems.** A libra of Mallorca is not a libra of Barcelona.

| System | Conversion in use | Checked? |
|---|---|---|
| Castile (`CAS`) | 1 real = 34 maravedís; 1 ducado = 375 maravedís | yes |
| Castile, silver and vellón (`CAS.PLATA`, `CAS.VELLON`) | 1 real = 34 maravedís; ducado not converted | the ratio of the real, yes |
| Mallorca, Barcelona, Valencia, Aragon, Sardinia (`MALL`, `BCN`, `VAL`, `JAQ`, `SAR`) | 1 libra = 20 sueldos = 240 dineros | **no** |
| Indies (`PESO`) | 1 peso = 8 tomines | **no** |
| France, of Tours and of Paris (`TOURNOIS`, `PARISIS`) | 1 livre = 20 sous = 240 deniers. The two are not added together | **no** |
| France since 1795 (`FRANC`) | 1 franc = 100 centimes | **no** |
| Naples (`NAP`) | 1 ducado = 5 tarines = 100 granos | yes: the accounts of the Marquis of Santa Cruz in Naples (AHNOB, Santa Cruz, C.84, D.1, img 14 and 36) write «3264 dus ½» as 3264.2.10 and «quatro ducados y medio» as 4.2.10, and no sum copied from them reaches five tarines |
| Sicily, Navarre, Portugal (`SIC`, `NAV`, `POR`) | none: the amount stays as written | not applicable |

Castilian sums in reales or ducados before 1497 are not converted. Sums in reales from 1620 on are marked uncertain.

## Gender

**Women are not a marginal group, and there is no group code for them.** They are in every group, as workers, owners, litigants, accusers and accused. The question is how being a woman or a man changed what happened to people, above all inside groups that were already pushed aside. The database keeps that question open.

- `sex` on a person is a working index. If a source discusses or disputes it, that is a claim.
- The view `v_by_sex_and_group` compares women and men **inside** each group: charges, outcomes, harms, money and situations.
- `grounds` includes `sex`. It is used only when a source, or a speaker in it, gives being a woman or a man as the reason. The view `v_sex_as_reason` gathers these cases and says who speaks.
- `applies_to_sex` marks a rule or harm that a speaker of the period says falls on women, or on men, as such. Our own inference is refused there: it is a `gender_reading`.
- A harm done to a woman is not marginalisation by itself. `concerns = marginalisation` needs a name, a charge or a measure against a group behind the event.
- `money.of_sex` tells what the women, or the men, of a mixed crew were paid.
- `gender_reading` holds an argument that gender shaped a charge or a diagnosis. It is an argument, not a finding.

Fewer women in the documents does **not** mean that fewer women were affected. Courts and clerks often wrote down the husband, the father or the owner. Read every count next to its number of sources.

Three questions stay open, and [the queries](../data/DICTIONARY.md) give each one its denominators and its speakers: whether some charges were gendered; whether women were more exposed inside a community already set apart; and how being a woman or a man changed who was given a name. None is answered by a field.

## What an event did to people

`events.concerns_because` says which reasons put an event under `marginalisation`: a charge, a measure, a name that a source gives, or a name that only we give. The last one is the weakest. `v_six_questions` asks six things of each event and keeps them apart: whether an institution set somebody apart, whether a community did, whether somebody owned the name or refused it, whether they took part or were let in, or none of these. `not_stated` is not a no. `event_impacts.agent_kind` says what kind of body acted. It is new, and empty until somebody reads the answer in the source. `v_group_reading` puts beside each group how many of its sources were opened, because many documents on one group may only mean that we read more of them.

`event_impacts` says on what side of life an event fell (`domain`), whether it made things worse or better, and by what means (`mechanism`). The means are kept apart because the framework asks for it: to **expel** somebody (`relocate`), to **fix** them in a place (`settle`), to **shut them in** (`confine`), to **count** them (`register`) and to **keep them apart** among the rest (`separate`) are different ways of governing people. A sentence (`punish`) is not the suspicion before it (`accuse`), nor violence without a sentence (`attack`). An insult is not a badge. Plague and drought are `disaster`: nobody decided them. All the effects loaded by December 2026, 1,747 in both builds, were reread one by one with these definitions, by an AI model, against our own descriptions and not against the documents. (An earlier version of this page said so when a third had not been read. That was wrong. They have been read since.)

`event_groups` is an index for finding events. `named_by` says whose word the name is: show it beside every count of events by group. `only_in_another_paper` means that the period does use the name of one of them, but not in the documents of this event. `basis` says how the name got there. With `named_in_its_papers` the program took it from a document of the event, which gives that name to somebody the event is about. Names that we deduced, that a scholar gives, that were denied or doubted, or that only another document gives do not enter that way. A state that begins and ends, such as being a prisoner or enslaved, enters only if its dates meet those of the event. An event with no group is one where no document of ours names one, and not one where nobody was set apart.

## The size of an event

`measures` holds figures, each with a unit, a range, who gives it and whether it was stated, calculated or estimated. Rival figures stand side by side, and `v_event_size_range` shows from the lowest to the highest. A participating group whose size is recorded shows it in `v_event_size_range` under its own label, and it is never added up as the size of the event. **The number of people named here beside an event is never its size.**

## Names and the public copy

Every person appears with the names that the documents give, in every table and in the public copy: accused, victims, witnesses and children alike. This is a rule of the project (Óscar, 24 December 2026). Nothing is covered, and no program looks for names to hide.

What is published is made by `tools/export_public.py`, from a list of tables and columns. It leaves out how we work (batches, reports, leads, discarded readings) and the text of modern editions and studies, which belongs to somebody else: there only the reference leaves. Every row and every identifier is the same as here.

## Languages

Tables, fields and codes are in English. Summaries, stories and event titles are written in Spanish, in fields ending in `_es`. Titles, summaries and life stories have a field ending in `_en`. Every other Spanish text (trades, dress, property, testimony, our words) finds its English in the table `translations`, by the Spanish text itself. They have been filled since release 6.0.88, by machine translation (`status`), and `v_untranslated` counts what is missing. Quotations stay in the language of the source. Their English, where there is any, is in the same table with `kind` = `quotation`, and is never a text of the document: show it beside the words, and say that it is ours. Labels for codes are in both languages. Their longer definitions are only in English, except those of the groups, which are in both.

## What the database does not hold

Some questions of the framework have no field. An empty answer to them means that nobody recorded it, and not that it did not happen.

| Question | What there is instead |
|---|---|
| Could the office find the person again? | Only `register` as a means, and what a document says in words |
| On whom did they depend? | Ties such as `master_of`, `employer_of`, `guardian_of`, `lives_with`. Not dependence as such |
| What were the rules for entering or leaving a group? | The rules are events of type `RULE`; what they demand is in the description |
| Was it known, or did somebody reveal it? | `accuses`, `heard_from` and the words of the speaker |
| Which of the reasons did the authority answer? | `response` and `responds_to`: the answer, not the reason it picked |
| What did the form ask of everybody? | Nothing. A formula and an answer look alike, unless the reader wrote it in `note` |
| Compared with whom? | `event_impacts.compared_with`, new and empty so far. A name used as a comparison is `stance: compares` on the claim `group` (one row today) |
| How did we find the document? | `sources.found_by`, filled only for the gazette notices |
| Under which crown was a place at that date? | Nothing. `places` gives today's province and country. Perpignan before and after 1659 is the same place |
| Which court or office stood above which, and over what territory? | `institution_relations`, since 27 December 2026, with a source for each step. It is short so far: the appeals to Valladolid, and a few tribunals under the Suprema. For the rest `cases.office` gives the court in words for two cases in five, most of them deduced from the judge of the case, or knowing only the town of the court |
| Why did they move, stay or leave? | `why` on a place, with its speaker. New and empty |
| Was the ordinary law applied or set aside? | The claim `law_applied`, with its speaker. New and empty |
| Who gained? | `agent` says who did it. `collected_by`, who took the money. Nothing else |

Some fields exist and are empty in this build, because the documents were read before they existed: `said_in`, `decided_by`, `on_behalf_of`, the modality `asked`, and the claims `proof`, `started_by` and `at_stake`. So **no name is yet tied to the act that produced it**, and who decided is known only through the list of judges.

## For whoever builds a website on this

- Use the public copy, not `generated/`. `marginalia-public.sqlite` has the views, the example queries that run on it and `DICTIONARY.md`. Its identifiers are the same as here.
- **The files of `data/tables/`** hold the same rows, one file for each table. A table of more than 50 MB is in several, `claims.1.jsonl`, `claims.2.jsonl` and so on, because GitHub refuses a file over 100 MB. One after another they are the whole table, and a row stays in the same part in every release. `tools/packed.py` reads them so.
- **A profile**: `actors`, `claims` and `stops`, all by the identifier of the person or the collective. **Its route on the map, followed through time**: `stops` in the order of `position`, with dates and coordinates, and `route_steps` for the lines, only where `draw = 1`.
- **An event**: `events`, `event_impacts` and `measures`. **The timeline**: `events.date_from` and `date_to`, never a single invented day. Beside it, `searches`: how much was read.
- **Spanish and English**: titles, summaries and life stories have `_es` and `_en`. For any other Spanish text of ours, look it up in `translations`, with `kind` = `ours`. Labels of all codes and definitions of the groups are in both. Quotations stay in their language. Where there is no English yet, show the Spanish, marked as Spanish.
- **Trades**: `claim_trades` sorts about 1,500 wordings into 38 kinds, by rules of ours. Show the wording of the source beside the kind.
- **Names**: `names` says of each spelling which document writes it, and `source_basis` how we know. Where it says `not_recorded`, say so.
- Show who speaks beside every name. A surname never shows that somebody belonged to a group.

## Known limits

- **It counts documents read, not people who lived.** Archives of repression keep conflicts, not ordinary days. Some groups look large because one long series was read.
- An empty field means "not recorded". It never means "no" or zero.
- Quotations and claims were checked against our reading reports. That does not check the reading against the manuscript.
- Many people are known only through a catalogue, a study or automatic reading. See `verification`.
- When a reader left out something the program could fill in, it did, and `assumed` lists the fields. Filter by it before you trust a default.
- Most offences entered so far were taken by a program from summaries of wanted notices. `derived = 1` marks them as unchecked.
- No coordinate has been checked against a gazetteer. Each place has a radius of uncertainty.
- `date` is in our reckoning: the year begins on 1 January. If the document counts otherwise, its own words are in `date_as_written`. Days before October 1582 are Julian, as written. **Nobody noted the style of the year in the data entered so far**: 1,247 exact days between 1 January and 24 March before 1700 may be a year out (STATUS says how to list them).
- `hypotheses` holds our own explanations, each with its rivals and, in `hypothesis_evidence`, what speaks for and against. A third of those pieces point to an event or a person; the rest are remarks about studies, or about our own search.
- Two in five of the people entered as convicted have no row in `penalties`: their sentence is told only in the description of the event. Counts of punishments are a floor.
- **`samples` and `sample_places` say which documents were drawn by lot from a whole list.** Only they let us say "so many in a hundred". The sample is loaded once and whole, with every place in the order of the draw: the file that the lot took, the one that stands in for it if it cannot be read, and the places that stay empty. The program ties each place to our document by the number of the archive (`pares_id`), so a batch says nothing about it. Count from the first place on and stop at the first gap: `v_samples` says where that is, and how many places are stand-ins or empty. The unit is the file and not the person. A stand-in keeps the classes in proportion and repairs nothing else: if an archive photographed the long trials first, the sample still has them. The file is `sample.json`, checked by `pipeline/tools/samples.py`.
- `searches` says what was looked through, and how many units were read where we know it. `chosen_by` says how what was looked at was chosen: only what was drawn at random, or read in order from end to end, can say how common something was. Where it is empty, a wave of cases may be only a wave of reading.
