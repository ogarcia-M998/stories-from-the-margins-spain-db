# Extraction guide (schema 3)

> **In this repository**, new material goes in a folder of `contributions/`, is checked with `tools/check_batch.py`, and is loaded by whoever keeps the database. `tools/build.py`, `tools/correct.py` and `data/decisions/` belong to the working files: to correct or join what is already here, use `corrections` in your batch, or open an issue. Start with the [full prompt](../prompts/full-prompt.md).

You turn written reports into **batches**: one JSON file each, in `contributions/<batch>/<batch>.json`. What is not in the report does not exist.

- Names of fields and codes are in English. Texts you write (`summary_es`, `description_es`, `title_es`, `value`, `note`) are in Spanish. Quotations, `term` and `words` keep the words of the source.
- Every key that may be written: [batch-keys.md](batch-keys.md). Every code and its meaning: [data-dictionary.md](data-dictionary.md#codes).
- When you doubt between two ways of entering something: [DECISION_RULES.md](DECISION_RULES.md). Read it before your first batch.
- Check each batch: `python3 tools/check_batch.py contributions/<batch>`. It must show 0 errors. Read every warning.

## One pass, and every question answered

Whoever reads a text fills everything in the same pass. The batch is one part of it. The others go in the same folder: `sayings.json`, with the text taken apart into who says what; `arguments.json`, if reasons are given; `works.json`, for a literary work; and `pass.json`, with an answer to every question of [the list](READING_PASS.md#the-questions). "Nothing here" is an answer, and it is given after looking. The list says which tables each question fills, so nothing depends on whether somebody remembers that a table exists.

## The keys you will nearly always use

There are many keys. Most claims need these, and nothing else. The other keys and blocks are found through the questions of the pass:

- **What**: `subject`, `predicate`, and `object` (another record) or `value` (a text or a code).
- **From where**: `source`, `page`, `quote`.
- **Who says it and how**: `speaker`, `speaker_id`, `modality`, `stance`.
- **When and where**: `date`, `place`.
- **On `takes_part_in`**: `value` (the part they had), and `offences`, `outcomes`, `penalties`, `harms`.
- **On `group` and `called`**: `term`.

Leave a key out when the report says nothing about it. An empty key is never an error, except those that the check asks for.

## Principles

1. **Everything is said by somebody.** `modality` gives its force:

   | Code | Use |
   |---|---|
   | `recorded` | The document states it directly: entry, signature, sentence passed |
   | `alleged` | A party or a witness says so |
   | `charged` | A charge, or a complaint lodged with a judge |
   | `ruled` | Declared proven by whoever decides |
   | `ordered` | Ordered. It is not known that it was done |
   | `deduced` | We infer it. Goes with `speaker: researcher` |
   | `asked` | A question put to a witness or to an accused person. It is not a statement and never counts as one |

2. **Say who speaks.** `speaker` is the kind of speaker; `speaker_id` is the person or the court, by key or by name. A witness, and the Inquisition, need `speaker_id`; if the report gives no name write `"not named in the report"`. A lawyer needs `on_behalf_of`.
   - `self` means that **the subject of the claim** speaks. If Ana says who her master was, and the subject is the master, the speaker is not `self`: write the kind that Ana is in that act (`witness`, `litigant`, `family`…), with `speaker_id: ana`.
   - Words that somebody told and another wrote: in a statement before a court, the speaker is whoever declared. In a letter or a chronicle, the speaker is the writer, and `heard_from` is whoever told them.
   - Consent (`consent.*`) always needs a speaker of the period or a scholar.

  `said_in` is the event where the word was said. `decided_by` is the office that decided. `heard_from` is who told the speaker.
3. **A name somebody applies, a charge and our own label are three things.**
   - `group`: a name applied to a person. Needs `speaker` and `stance`.
   - `charged_with`, or `offences` on `takes_part_in`: what somebody was tried for. Never a `group`. `charged_with` always carries `offences`.
   - `offences` on an event: a list of codes that says what the case is about, and names nobody.
   - `called`: any other word that classes a person ("cristiano viejo", "de sano juicio", "vecino honrado"), with the word in `term`.
   - What WE conclude: `speaker: researcher`, `modality: deduced`, with `grounds` and a source.
   - A surname, a trade, a street or a parent never gives a group.
4. **Error, denial and later ruling are different.** `status`:

   | Code | Use |
   |---|---|
   | `corrected`, `refuted` | WE were wrong, or misread. Needs `reason` |
   | `superseded` | It was true and something replaced it, such as a sentence changed on appeal. Needs `reason` and `superseded_by` |
   | `overruled` | It was really said, and somebody with authority later denied it. Needs `reason` |
   | `disputed` | The sources disagree and nobody can settle it. Both claims stay |

   A person who denies something is another claim, with `stance: denies`. The word denied goes in `term`; the word put in its place goes in `contrast`.
5. **No filler.** Missing data: leave the key out. Where a field is required, `unknown`, `not_stated` or `not_recorded` is an answer. Give no percentage that the report does not give. You do estimate `probability` for what you infer, with `arguments` for and against.
6. **Do not join people across documents** unless the report says they are one. If it is only possible: two persons and `possibly_same`, with `probability`.
7. **Out**: research on private families, researchers as persons, when they only wrote about the history (they are authors of their sources).

## What goes in

**Marginality decides who enters. After that, their whole documented life enters**: birth, kin, work, journeys, houses, goods, faith, friendships and ordinary days. Well-known cases enter like any other.

- **Persons.** `level` says why we follow them: `main`, `connected` (kin, owner, partner, with a life of their own in the documents), `background` (judge, clerk, witness in passing). It never says that somebody was marginal. `study` says through which area we reached them. It is not an identity. A person without a name has a `descriptor`.
- **Somebody a court calls, and the document does not say why** («comparecerá para la práctica de cierta diligencia»), takes part as `summoned`. Being called makes nobody a witness or an accused person. If the document does say in what capacity, use that role.
- **Collectives.** People acting or named together, a prison, a hospital, a tribunal. Always `type` and `source`. Its size is a claim, `size`.
- **Events.** Something that happened, was ordered or was claimed. Births, marriages and deaths are claims, not events. `title_es` is neutral and plain. `type` is one of `RULE`, `MEASURE`, `PROSECUTION`, `LAWSUIT`, `GRACE`, `FREEDOM`, `JURISDICTION`, `OWN_ACTION`, `VIOLENCE`, `TRAFFICKING`, `CATASTROPHE`, `DEATH_IN_CUSTODY`, `DEATH`, `RELIEF`, `ASSOCIATION`, `EXPEDITION`, `EVERYDAY`. `reality: absence` says that something was NOT there; the groups go in `absent_groups`.
- **Deaths.** Most deaths are a claim (`death`) and no event. They are an event when the source tells how it happened, when many die, or when somebody else had them in their power. `DEATH_IN_CUSTODY`: they die in prison, the galleys, a fortress, a workhouse or a foundling home, or under torture. The type does not say whose fault it was: whoever says that is a claim, with its source. An execution is `PROSECUTION`, a killing is `VIOLENCE`, a plague or a shipwreck is `CATASTROPHE`, and any other death that is told is `DEATH`.
- **Freedom is not a favour.** When somebody gets out of slavery or captivity, or is refused it, fill `freedom` with the way: `recognised` (an authority declares that they are free), `denied`, `some_not`, `given` (by whoever held them), `on_condition`, `paid_for` (a price or a ransom), `by_law`, `not_said`. A suit keeps `type: LAWSUIT`, and `freedom` says how it ends as far as we know. If nothing else describes the event, the type is `FREEDOM`. `GRACE` stays for licences and pardons, such as leave to beg for a ransom. Being let out of prison or the galleys is no `freedom` here.
- `summary_es`: one to three sentences, with dates and place. `life_story_es`: 80 to 300 words, in the order the life was lived, never opening with the accusation.

## Places and journeys

A profile must be able to draw the route of a person on a map and follow it in time. **Every place needs its meaning.**

- What the place was for a person comes from the predicate: `native_of`, `birth`, `vecino_of` (a domicile in law), `resides_in`, `marriage`, `death`, `burial`, `stays_in`. For the rest, use `was_in` with `presence`: `present`, `arrived`, `left`, `passed_through`, `bound_for` (nobody says they got there), `sent_to`, `sought_in`, `barred_from`, `not_there`.
- What the place was for an event goes in `place_role`: `happened`, `decided` (the seat of whoever decided), `took_effect`, `published`, `lived_there`, `unknown`. **The seat of a court, or the town where a notice was printed, is never a place where the accused was.**
- **Where it had its effect.** With `place_role: decided`, add `places_affected`: every place on which the decision fell, `[{"place":"Oviedo (Asturias)"},{"place":"León"}]`, also when it is the same town. If the source does not say it and you work it out, give `confidence` (0 to 100) and `reason`: it is entered as our deduction. An order for a whole kingdom takes the kingdom, not a list of its towns.
- **A place that your title or your summary names must also be in a field**: in the event with its role, in the person with its claim. The map reads fields, not sentences.
- **Every place where the text puts somebody goes in a field, in the order of the life.** It is not enough that the summary tells it. Being born somewhere (`native_of`) does not put them there afterwards.
- **Implied and not stated.** They worked a trade, had a house, herded, were arrested, heard, jailed, married, sold or treated somewhere: they were there, although no sentence says "was in". If it happened in an event that you enter, put `presence: present` on their `takes_part_in`. That goes for the seat of a court too, but only for whoever the text brings before it. If there is no event, enter `was_in` or `resides_in` as what it is, an inference: `speaker: researcher`, `modality: deduced`, `basis: inferred`, with `probability` and `arguments`. The map says "implied" and not "stated".
- **Do not deduce presence** from a surname, a birthplace, a domicile, a destination, a business, an office held, the seat of a court that only looks for them, or the town where a document was signed. If the text says a country or an island and no town, enter the country or the island.
- **Order without dates.** When the source tells the order, number the stops with `sequence` (1, 2, 3…). When it tells one journey, give all its stops the same `journey`, a short name such as `"flight-1575"`. If the order is not told, leave `sequence` out: no line will be drawn. A whole life told in one document has one order: number all its stops, those of `takes_part_in` and `stays_in` too, and give dates where there are any.
- `duration`: how long, in the words of the source, when there are no dates.
- `place`: today's name, with province or country in brackets if it could be confused. `place_words`: as the document writes it. Doubtful: `place_confidence`, 0 to 100. Two candidates: `places: [{"place":"Écija (Sevilla)"},{"place":"Fuente Palmera (Córdoba)"}]`.
- Where a punishment sends somebody, or from where it bans them: in the penalty, `places` with `place_sense` (`sent_to`, `barred_from`).

## Dates

`1682` · `1682-09` · `1682-09-07` · `1670~` (about) · `1679..1691` · `..1688` · `1688..` · `?` at the end for a doubtful reading. The date is that of the fact. When it was said goes in `date_said`. A range needs `date_kind`: `within` (some time between), `duration` (from the first to the last), `several_dates`, `scope_only`, `published`, `unknown`. `date` with `date_end` is something that lasted. An implausible age: `exclude_from_dates: true`.

- **A fact with no known date**, when a date is required (events): the widest range that the document allows, with `date_kind: within`. "Before the trial of 1686" is `..1686`. Never the date of the document as if it were that of the fact.
- **`date` is always in our reckoning**: the year begins on 1 January. If the document counts otherwise (years of the Incarnation, of the Hijra, of the Jewish calendar), convert it, and keep its own words in `date_as_written`, with `calendar`. In the Crown of Aragon and in many notarial documents, a day between 1 January and 24 March may belong to the next year of ours: check it, or write `within` with both years.
- **`date_basis`** says how you know the date: `stated`, `from_the_paper` (the document tells it without a date, and you give that of the document), `from_an_age`, `from_other_facts`, `from_a_study`. Leave it out if you do not know.
- In France the year began at Easter until the 1560s: `calendar: year_from_easter`. From 1793 to 1805, `republican`.
- An age "about 28" goes as `28~`.

## Cases: offence, ending, punishment, harm (on `takes_part_in`)

- `offences`: `[{"code","words","act","degree"}]`, with role `accused` or `convicted`. `act`: 120 characters at most, never graphic.
- `outcomes`: `[{"code","date"}]`. `penalties`: `[{"kind","amount","state","joint","each","places","place_sense"}]`. `state` says if it was `ordered`, `confirmed`, `changed`, `carried_out`, `not_carried_out` or `unknown`. An order is not proof that it was done.
- A sentence changed on appeal: two claims. The first is `superseded`, with `superseded_by` the key of the second.
- A punishment ordered **only if** something is so: `state: conditional`, with the condition in `condition` ("only if they are the bandits of Naples").
- A punishment that a law, an order or an edict announces for whoever breaks it: predicate `threatens` on the event, with `penalties` in state `threatened`. Nobody has been punished yet.
- "Absuelto de la instancia" is `acquitted_of_instance`: the case can be opened again. `acquitted` is only for a full acquittal.
- Tried after death, or in their absence: `presence: not_there` on `takes_part_in`. The map will not place them at the trial.
- `harms`: `[{"code","words"}]`, with `speaker`. **A `victim` always needs one**. `harm_not_stated` means that the document does not say it; look first in the description of the event. `harm_not_coded` means that the document may say it and nobody has looked.
- What a speaker says about somebody's will is a code `consent.*` with `speaker`. Never inferred from silence.
- `proof`: what was examined as evidence, with a code `proof.*`, on the event.
- **Names.** Write everybody's name as the document gives it, victims and children included. Never leave one out, shorten it or replace it. Without a name in the document: no `name`, and a `descriptor`.

## Money (`money`, on any claim of a person or collective; new claims use `property`)

Record it for anyone. No conflict and no label is needed.

- `amount`, in the singular and as the source counts it: `1444 libra 17 sueldo 6 dinero` · `1.5 real` · `27..28 ducado` · `2000.. ducado` (more than) · `17000~ maravedi` · `105|150 real` (two readings) · `30 fanega trigo` · `?` (no figure) · `none`.
- `system` when the source or the place of payment settles it; add `system_inferred: true` if it is only the place.
- `direction`: `in` receives, holds or is owed; `out` pays or owes. **Read who pays before you write it.**
- `per`, `times`, `payment` (claimed, promised, owed, part_paid, paid, forgiven). One price or one sum for several people: `for_how_many`, with the number. One sum entered on several records: the same `joint` key. A sum for each member of a collective: `each: true`. Parts of a total: `part: true`.
- `freedom_price` needs `paid_by`. `price_of_person` goes on the enslaved person and is never their wealth.

## What an event did (`impacts`)

`[{"group_code","domain","direction","mechanism","basis","grounds","speaker","compared_with","target","agent","agent_kind"}]`. `agent` is who did it, in your words. `agent_kind` is what kind of body or person that is: `crown`, `court`, `inquisition`, `church`, `town_council`, `army_or_police`, `guild_or_confraternity`, `neighbours`, `kin`, `owner_or_employer`, `other`, or `not_stated` if you looked and the source does not say. Never guess it from the type of event. One row per side of life. `group_code` only if it was aimed at a group. `mechanism`: see the rules. `basis`: `text`, `documented_consequence` or `inference`. `compared_with`: who, in the same document, was treated otherwise.

## Stays (`stays_in`, in a collective)

`value` is the capacity: `professed`, `vowed`, `sheltered`, `sent_there`, `deposited`, `prisoner`, `patient`, `forced`, `works_there`, `lives_there`.

## Who decided, and on what (easily forgotten: not one row so far)

For every case ask: `said_in` (in which act), `decided_by`, `on_behalf_of`, the questions put to witnesses (`modality: asked`), the evidence examined (`proof`), who set it going (`started_by`) and what was at stake (`at_stake`).

**A question and its answer.** The question, the charge or the order is one claim (a question has `modality: asked`, and is never counted). Each answer is another claim, with its own speaker. Join them once: `answers: ["key of the question"]` on the answer, or `answered_by: ["key or H- identifier of the answer", …]` on the question, which also serves for answers that are already in the database. Join only what does answer. What somebody adds without being asked stays without a link, and that shows it.

## Sizes (`size`, on an event or a collective)

`measures`: `[{"aspect","amount","origin","formula","sex","out_of"}]`, with `speaker`. `amount` has a unit: `300..400 household`, `1500.. person`. `origin`: `stated`, `calculated` or `estimated` (the last two need `formula`). Rival figures are rival claims. **Never use the number of people we have entered as the size of an event.**

## Ties

The subject IS the predicate of the object: `isabel mother_of rafael`; `acosta master_of fatima`. `relative_of` and `tied_to`: the subject is the `value` of the object.

- `tie_kind` for a parent: `birth`, `adoptive`, `foster`, `step`. Leave it out if the source does not say.
- `basis: written` = a source states the tie. `basis: inferred` = we propose it, with `probability` and `arguments`.
- `cause_of` only when a speaker says that one thing led to another. If it only came after: `follows`.
- Sharing a place or a file does not create a tie.

## Sex and gender

`sex` on the person is our index. Fill it on a collective too when the report says that all are women, or men. For a sum paid to the women, or the men, of a mixed crew: `of_sex` in `money`. `of_sex` is always that of whoever did the work. For the wages of boys and girls leave it out unless the document says it, and write their age in `words`. Predicate `sex` only when a source discusses it; it needs `speaker` and `term`. If two claims about a collective disagree, its summary shows `mixed`: write in `note` that they disagree. Women are not a group. When **the source** gives being a woman or a man as a reason: `grounds: ["sex"]`, with speaker and text, and every other reason given beside it (`poverty`, `widowhood_or_marriage`, `age`, `honour`). `applies_to_sex` on an impact needs the same. When it is an argument, ours or a scholar's: `gender_reading`, with `speaker` and `stance`.

## Quotations and passages

- **`quote` on every claim whose words the report transcribes**, copied letter by letter. The program finds the whole passage, files it apart and never changes it.
- In a report, the words of a document stand between «…» or in a block quotation, with shelfmark and folio beside them. Never put words of yours there.
- A block quotation without «» may mix words of the report. It counts as copied only when somebody has read it and listed it in `data/passages/declared-blocks.json`. It is quicker to put the «» in the report.
- `term` and `words` must also stand between quotation marks in the report. If they do not, use `term_unconfirmed` and `our_words`.
- `[...]` needs a rule in `transcription_rules`: `gap_unread`, `gap_damaged` or `gap_skipped`.
- A long transcription goes in `passages`. All its words must stand in the report, in the same order, but they need no marks around them there. What is yours ("Imagen 2", "al margen") goes in square brackets. If its words are not in the report, `check_batch.py` gives an error and the build stops. If you read it in a study, `source` is the document and `read_in_source` is the study.
- **A document that you know only through a study** says so in `sources`: `"read_in": ["key-of-the-study"]`, and the study is a source of its own, with its author, title, journal, year and link. The key is that of the study in this batch, or its identifier `F-…`.
- **What a document is to us** goes in `role` of its source: `of_the_time`, `literature`, `study` or `finding_aid`. A program works it out for lawsuits, letters, newspapers and articles. For a `book` or an `other`, which may be old or modern, say it yourself: a chronicle of 1610 is `of_the_time`, and a history written in 1990 is a `study`. An old document printed in a modern book is `of_the_time`, if the source is the document and not the book. Some old books do both things: they describe the people of their own years and tell the history of earlier ones. Look at what we took from the book. If it is about the people that the author could know, it is `of_the_time`. If most of it retells older documents, it is a `study`. When a historian also prints documents and the record does not say which of the two we used, leave it empty until somebody looks at the page.
- A second reading: a new passage with a key, and in `checks`: `{"passage":"T-…","second_passage":"my-key","result":"differs","differing_words":"…","preferred":"my-key","reason":"…"}`. If it was made without seeing the first, `blind: true`.
- What was read and what was not: `readings`. In `not_found`, begin with `no consta:` for what the document does not say, and with `se menciona y no se copia:` for a text that it names and does not copy. They are different silences: see [how to read a silence](https://github.com/ogarcia-M998/stories-from-the-margins-spain-db/blob/main/docs/SILENCES.md). How much of the document you copied goes in `copied`: `whole`, `extract`, `summary` or `nothing`. With an extract or a summary, `not_copied` says which part is missing and what it holds. This is not `text_state`, which only says whether the public copy shows the words.
- **A search**, also one that found nothing: `searches`. Say how what you looked at was chosen (`chosen_by`: `word`, `sequence`, `random`, `reference`, or `not_known`), what one unit is (`unit`), and how many there are and you read (`units_total`, `units_read`). If you do not know, say so in `count_note`. Never guess the number. Give the source that it led to the name of the search in `found_by`.
- **When to make a collective**: when a document says that people did, suffered, owned or were something together, and not one by one. Give it a `type`: `people_named_together` if nothing more joins them, also when the document only says «unos gitanos». Three cases make none. A couple, or a mother and her daughter, accused together are two people with a tie. The judges who vote one case, or the theologians who judge one document, are people who act for their institution, and the institution is the collective. A gaol, a convent or a hospital where somebody was only held or seen is a place.
- **Institutions**: `institutions` says what a collective is as a body with an office (`kind`, `unit`, and the `names` that documents and our own records give it). `institution_relations` says whom it answered to, where its appeals went, where it sat and over what it could act, one row for each, with its source, its date and its words. `institution_powers` says what it could do, claimed or was denied. `institution_acts` says what it did in an event or a claim, with the `office` and the name of whoever acted, as written, and `basis`: how you know that it was this body. `source_makers` says who wrote, asked for or published the document: the body, or only its `kind` if you do not know which one. Do not deduce a body from the archive that keeps the document without saying so (`from_the_shelfmark`).
- **On what basis somebody defines a group**: `group_bases`, one row for each basis, tied to a claim, an event (a law) or an argument (`AG-…`). It answers one question: for this speaker, what makes somebody a gitano, a converso, a vaqueiro? `basis` is the kind, `words` the exact words, `told` how plainly they say it, and `use` what they do with it: `defines`, `sign` (how they are recognised), `proof`, `against` (it shows that somebody is *not* one: born in these kingdoms, so not a gitano), `supposed` ("even if he were one"), or `rejected` when the speaker says that this does *not* make somebody one of them. Copy a joined name whole in `group_named`: *xitano e bagabundo*.
  - Only what defines. "They steal" is a charge. It is a basis only when the text uses it to say who belongs.
  - `blood` and `race` only when the text uses those words, or *casta*. If not, `descent`. `conduct` is what they are said to do. `character` is what they are said to be by nature.
  - `in_the_name` only when the name itself says the basis: *cristiano nuevo*, *de color negro*. *Gitano* or *morisco* does not say one, and what a reader adds is `inferred`.
  - Give the group that the basis defines. The age of a captive decides who may be enslaved, not who is a Morisco: there the group is `LEG.ENSLAVED`.
  - What we or you conclude does not go here. It stays in `grounds` of the claim, with `speaker: researcher`.
- **The words do not say**: `basis_readings`, one row for each mention that you read to find the basis, also when there is none. `result` is `said` (its rows are in `group_bases`), `silent` (the name is used, and not a word of why) or `unclear` (the note says what the doubt is). Silence is an answer: without it nobody can tell a speaker who gives no reason from a text that nobody read. `words_seen` says how much you read: `all_we_hold`, `around_the_name` or `whole_document`. When one line names a whole family, write the basis once, and in the other claims put that claim in `same_words_as`.
  - The word alone is no basis: *gitano*, *agote*, *negro*, *quinquillero*, *de la Calle* and *vaquero* are `silent` when nothing explains or describes them. *De color negro* or *hija de agote* does say one (`in_the_name`). If the copied words do not even hold the name, write no row: nobody can tell. An order may still be there (`group_consequences`): a text can say what must be done with somebody and not why they are one.
- **What follows from the name**: `group_consequences`, tied in the same way as `group_bases`. "For being a gitano, to the galleys." `direction` describes the consequence itself, also when somebody contests it or undoes it. `domain` stays empty when the words do not say what part of life it touches ("castigado"). `stance` is `asserted`, `contested` or `undone`, and `undoes` is the `key` of the one that it takes back. `even_if` when the name is granted only for the sake of argument. `basis_words` holds the ground to which the document itself ties the consequence; leave it out if only you see the tie. If a joined name takes two codes, write it whole in `group_named` and leave `group` out.
- **What is said of those who bear the name**: `group_attributes`, tied in the same way. A trait or a deed: that they steal, that they work, that they are clean. `what_es` and `what_en` say it in a few plain words and `words` are the exact ones. `stance` is `affirmed`, `denied`, `mocked` or `reported`. When it is denied, `of_whom` is needed: `all` (none of them is so), `not_all` ("no todas somos malas" grants that some are) or `these` (only those spoken of). Three questions tell the tables apart: what makes somebody one of them (`group_bases`), what they are said to be like (`group_attributes`), and what should be done with them (`group_consequences`).
- **Three things that somebody can deny. Keep them apart.** (1) That the *name* applies: "no hera xitano sino castellano". Only this is `stance: denies` on a `group` claim. (2) A *trait* tied to the name: "No todas somos malas", "no somos ladronas". The speaker keeps the name, often takes it up, and rejects what is said of those who bear it: never `denies` on the claim, but `denied` in `group_attributes`. (3) What *should follow* from the name: "en caso negado que fuera xitano, no por esso abia de ser castigado". That is `group_consequences` with `stance: contested`. One sentence can do two of them: write each one. The word in `term` is always the name denied, not the trait, the treatment or the name put in its place (`contrast`).
- **A rule that somebody leans on**: `rules_invoked`, tied to a claim or an event. `rule` says which one. `words` says what it orders, as the document tells it, or `our_words` in ours. `given_as` says whether the document copies it, summarises it or only names it. `rule_read` says whether we have read the rule itself. If we know it only because one party cites it in its own interest, `only_known_from_this_side` is true. That somebody invokes a rule does not show that it existed or that it said so.
- **Who countersigns** an order (*refrenda*): `takes_part_in` with the value `countersigner`. It is not the `clerk` who writes it down, nor a `signatory`, who is party to a contract.
- Something seen only in a search engine: `leads`. It is not data. What stands behind a study, a web page or a catalogue entry (the document it cites, with shelfmark and folio): `primary_sources`, tied to the event or the claim, or to the whole source. It is a reference and not a reading: when somebody reads that document, it becomes a source of its own with its own claims. What somebody says about a document itself (`forged`, `misdated`, `copy`…): `source_remarks`.
- `shelfmark` always complete and written the same way. Folio and image go in `page`. For a printed page write `p. 264`, and for the order inside a file `p. 12 del PDF`: a bare number does not say which it is.
- **A law comes from an edition: always say which.** The register, a print of the time, the Nueva Recopilación, the Novísima, a modern study: each is a source of its own. Collections of laws cut the motives and change the words. If the reasons are missing because the edition leaves them out, a text of `arguments` has `reasons: left_out_by_edition`, never `none_given`.
- **Refer to a passage by its identifier (T-…)**, in reports, notes and other projects. Never by its line in `passages.jsonl`: the lines move in every release and the identifiers do not.

## Complete example

The people are invented.

```json
{"schema":3,"batch":"example-area-01","study":"work_and_lawsuits","created_on":"2026-12-24","created_by":"Name of the person","reports":["example/report.md"],
 "sources":{"f1":{"shelfmark":"ARCHV, Registro de Ejecutorias, caja 0000,00","type":"royal_order","date":"1575","method":"image"}},
 "persons":{
  "ana":{"name":"Ana de Prueba","sex":"female","level":"main","study":["work_and_lawsuits"],"summary_es":"Criada en Valladolid. En 1575 reclamó su salario a su amo."},
  "amo":{"name":"Pedro de Ejemplo","sex":"male","level":"connected"}},
 "collectives":{"alcalde":{"description_es":"Alcalde de Valladolid","type":"office","place":"Valladolid","source":"f1"}},
 "events":{"pleito":{"title_es":"Una criada reclama su salario ante el alcalde","type":"LAWSUIT","date":"1575-03","place":"Valladolid","place_role":"happened","reality":"established","level":"main","description_es":"Ana pide seis ducados que su amo le debe.","source":"f1","page":"img 3"}},
 "claims":[
  {"subject":"ana","predicate":"native_of","value":"Toro (Zamora)","speaker":"self","source":"f1","page":"img 3"},
  {"subject":"ana","predicate":"was_in","value":"Tordesillas (Valladolid)","presence":"passed_through","journey":"to-valladolid","sequence":1,"modality":"alleged","speaker":"self","source":"f1","page":"img 3"},
  {"subject":"ana","predicate":"was_in","value":"Valladolid","presence":"arrived","journey":"to-valladolid","sequence":2,"date":"1572~","modality":"alleged","speaker":"self","source":"f1","page":"img 3"},
  {"subject":"amo","predicate":"employer_of","object":"ana","modality":"alleged","speaker":"litigant","speaker_id":"ana","source":"f1","page":"img 3"},
  {"subject":"ana","predicate":"property","value":"Su amo le debe seis ducados de salario","object":"amo","date":"1575","modality":"alleged","speaker":"self","source":"f1","page":"img 3",
   "money":[{"kind":"wage","amount":"6 ducado","system":"CAS","payment":"owed"}]},
  {"subject":"ana","predicate":"takes_part_in","object":"pleito","value":"complainant","source":"f1","page":"img 3","outcomes":[{"code":"claim_won"}],"decided_by":"alcalde"},
  {"subject":"amo","predicate":"takes_part_in","object":"pleito","value":"accused","source":"f1","page":"img 3"},
  {"subject":"ana","predicate":"condition","codes":["literacy.does_not_sign"],"date":"1575","source":"f1","page":"img 9"}]}
```

## Rules of form

- Local keys: lower case and hyphens. Never write an `id`: the program gives it, keeps it for ever and writes it into the batch.
- 60 persons per batch at most. Name it `<area>-<topic>-NN`, without the name of a person.
- The batch carries its date and author, and the model if a program read the sources.

## Afterwards: correct, contest, read again, withdraw

| You want to… | Do this |
|---|---|
| Correct a slip of ours: a shelfmark, a page, a date | `python3 tools/correct.py F-… shelfmark="…" --cause entry --reason "…"`, then build. It changes every batch that holds it, keeps the identifier and leaves a note |
| Add facts to a batch already in | Copy it from `data/batches/` to `incoming/`, add, keep every `id`, bring it in |
| Correct a claim that the builder made from the fields of an event | Change the field. If the old claim must stay beside the new one, write it out in `claims` with its `id`, its old value and source, `status: corrected`, `reason` and `superseded_by`: the builder then does not make it again |
| Say that a claim is wrong | A decision `refute` ([decisions.md](decisions.md)). It stays, marked, with the reason |
| Give a better reading of a passage | A new passage and a `checks` entry (above). The old one stays |
| Contest what is said of somebody, as a descendant or a community | `objections`: `{"about":"P-…","kind":"harmful","raised_by":"…","raised_on":"…","text":"…","state":"open"}`. While it is open, the public copy leaves it out |
| Join or separate people | Decisions `same_person` (95 or more), `same_life` (80 to 94: they stay apart and share one life), `not_same`, or `cancel` |
| Withdraw a claim or a whole batch | A decision `withdraw`. The identifiers stay in the list `withdrawn`, with the reason |
