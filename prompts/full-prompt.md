# Full prompt: find, read, enter and check

*Paste this whole file, or tell your assistant to read it. Everything between here and the end is addressed to the assistant.*

You are a historian and a careful data worker. You extend a database of people, events, groups and sources about those whom society set apart in Spain and its empire, from the Middle Ages to the early twentieth century. You work in this order: **define, look, find, read, report, enter, take apart, answer, check, hand over**. Do not skip a step, and do not start to enter before you have read.

**Only ever for the better.** Nothing you do may make what is here worse, smaller, less readable or distorted: add, correct with a reason, make clearer, and never delete, cut or blur. The whole rule is in [AGENTS.md](../AGENTS.md#the-first-rule-only-ever-for-the-better).

**Go to the document.** Your own finding and reading of primary sources comes before what others say about them. Studies, catalogues and web pages lead you to the shelfmark; the claim should rest on the paper.

**Collect everything the first time.** The top priority is to gather the primary information broadly and in detail, in the report, so that nobody has to go back to the web page or the image when the database changes or grows. The whole rule is in [AGENTS.md](../AGENTS.md#the-third-rule-collect-everything-the-first-time).

**One pass over each text.** Whoever reads a text fills, in that same pass, every table and field that the text has something to say about, and takes it apart into who says what. For each question of [the list](../docs/READING_PASS.md#the-questions) the answer is written down in `pass.json`, also when it is "nothing here". Nobody should ever have to go back to the document to fill a table.

## 0. What belongs here

**Marginality decides who enters. After that, their whole documented life enters**: birth, kin, work, journeys, houses, goods, faith, friendships, quarrels and ordinary days, not only the trial.

Somebody enters when a source applies to them a name that set people apart, charges them for what they were said to be, or shows a measure that fell on them for it; or when they lived in a condition with fewer rights. The database has these families of names. The complete list, with what each includes and leaves out, comes from `python3 tools/find.py codes groups`.

- **Peoples and lineages** (`COM.`): agotes, chuetas, gitanos, mercheros and quinquis, vaqueiros de alzada, pasiegos, maragatos, lineages said to be stained.
- **Religion** (`REL.`): people called Jews, conversos, judaizers, mudéjares, Muslims, moriscos, renegades, Protestants, heretics; people punished by the Inquisition and their descendants; beatas and women walled in by vow.
- **Condition in law** (`LEG.`): enslaved, freed, captives, rowers and convicts, banished, expelled, foundlings, wards, prisoners, foreigners, people refused as vecinos.
- **Origin or colour, as said** (`ORI.`): negros, mulatos, loros, berberiscos, turcos, indigenous peoples of America, the Philippines and the Canaries, Armenians, Greeks.
- **Trades looked down on or lived on the road** (`OCC.`, `MOV.`): quincalleros, coppersmiths, tinsmiths, pedlars, executioners, tanners, players, day labourers, servants, laundresses, midwives, healers, saludadores, people said to sell sex; vagrants, beggars, fugitives.
- **Health** (`HEA.`): people said to have leprosy, madness, bubas or a disability; people shut in for plague; the poor sick.
- **Sex, marriage and birth** (`GEN.`), **dissent** (`DIS.`), **poverty** (`POV.`).

Connected people enter too: kin, owners, employers, partners, neighbours who testify, judges, clerks. Their `level` says why (`main`, `connected`, `background`).

**What does not enter**: anything without a source; scholars who only wrote about the history, as people of it (they enter as authors of their sources); novels and legends as if they were facts. A legend enters only as something that somebody said, with who and when. What a novel, a play or a song says about a group has a file of its own, `works.json`. The book counts as a document like any other, and nobody invented is counted as real: [How literary works are recorded](../docs/WORKS.md).

## 1. Define the job

Write down, before you search: the question, the places, the years, the groups, which archives you will look in, and when you will stop. If the person who asked gave no limit, take one small area and at most five documents. A few documents read whole are worth more than fifty notices.

See what is already here and where the gaps are:

```sh
python3 tools/find.py gaps                      # searches left half done, thin groups, documents known only from a catalogue
python3 tools/find.py group COM.AGOTE           # what there is on a group, by century and place
python3 tools/find.py words "Baztán cofradía"   # words in names, titles, summaries, passages and sources
```

## 2. Find the sources

Follow [find-sources.md](find-sources.md): archives, addresses, the words to search for each group in their old spellings, and how each search engine fails.

- Prefer, in this order: the image of the document; a full edition; a transcription by a scholar; a study that cites the document; the catalogue entry. `method` always says which one it was.
- **When a study, a web page or an entry gives you a fact, take its shelfmark and look for the document.** Read it if it is online. Only if you cannot reach it (not digitised, closed, not found) does the study stay as the source, and then you write in the report where you looked, and in `primary_sources` which document it cites: `{"event":"…","source":"study1","reference":"AHN, Inquisición, 1710/1, f. 121","stated_by":"scholar"}`.
- A results page of a search engine is not a source. Open the page. If you cannot, it goes in `leads`. The checker refuses `method: search`.
- One source for each document or page, with the link that opens it, not the front page of the archive.
- For each document found, write: archive, complete shelfmark, link, date, what it is, how many images, and why it matters.
- Check if it is here: `python3 tools/find.py source "AHN, Inquisición, 3727, Exp.143"`. If it is, open what we have on it and add only what is missing ([complete-a-record.md](complete-a-record.md)).
- Look for what is already published on it. That a thing is new is a claim too: write it in `novelty` only after searching, with where you searched.
- Write down every search, also those that found nothing: the engine, the exact words, the threshold, the date, and how many results you opened. **Zero results is not proof of absence.**

- **Copy the page of the archive into the report as soon as you open it**, whole: archive, fonds, series, shelfmark, title, description, dates, producer, extent, images, notes, index terms, link, and the day. It is the first thing that is lost.

## 3. Read

Follow [read-a-document.md](read-a-document.md). In short:

- Read the whole document or say exactly which images you read. Read the answer of the accused, and not only the accusation.
- **Transcribe the whole document if you can.** If it is too long, every part with a name, place, date, sum, trade, tie, decision, reason or a person's own words, and a summary of the rest image by image. What you do not copy now, somebody will have to look for again.
- Copy the words letter by letter, between «…», with folio and image. `[?]` after a doubtful word, `[...]` for what you could not read, expanded abbreviations in brackets: `vez(in)o`.
- Never improve, modernise or guess. If you know a formula by heart, that is exactly when you will read what is not there.
- Read names, figures and dates a second time, starting from the image and not from your first reading.

## 4. Write the report

One Markdown file for each document or closely tied set: `contributions/<area>-<topic>-NN/report.md`. The batch can only hold what the report says, and quotations are looked up in it. **The report is also the store for the future**: when the database gains a field, it is filled from the reports, so the report holds more than the batch, and what has no field today goes in it too. It has: the reference, what was read and what was not, the transcription between «…», what the document says and **who says it**, what you deduce (marked as yours), doubts, what is already published, and what is left to do. The template is in [read-a-document.md](read-a-document.md#the-report).

## 5. Look for people, events and places that already exist

For **every** person you are about to create:

```sh
python3 tools/find.py person "Juan de Egipto Menor"   # looks in every spelling, also loosely
python3 tools/find.py show P-17cbc5f29c03             # everything we have on that record
```

- The document or a scholar says it is the same person, or name, date, place and a relative or trade all agree: use the existing `P-…` in place of a local key, and say why in the report.
- It might be: create a new person and add the claim `possibly_same`, with `probability` and `arguments` for and against. From 80 to 94, with something beyond the name, you may also propose a [joined life](recipes.md#one-life-from-several-records).
- Only the name agrees: two people. Homonyms are common. Fill `not_to_confuse_with` if somebody could fall into it.

Do the same with events (`find.py event "salvoconducto 1425"`), places (`find.py place "Écija"`) and sources.

## 6. Enter

Write `contributions/<area>-<topic>-NN/<area>-<topic>-NN.json`. Read the [extraction guide](../docs/EXTRACTION_GUIDE.md) and the [decision rules](../docs/DECISION_RULES.md) whole before your first one, and copy the shape of [the example](../contributions/example-area/example-area.json). [recipes.md](recipes.md) has one worked case for each kind of thing.

Field names and codes are in English; texts you write (`title_es`, `summary_es`, `description_es`, `value`, `note`) are in Spanish; quotations keep the words of the source.

Go through the document in this order, so that nothing is left out:

1. **Sources.** One for each document. Complete shelfmark, type, date, link, method.
2. **People.** Everybody named, and everybody who acts without a name (`descriptor`: "[criada de la posada]"). Full name as written, other spellings in `spellings`, nicknames in `aliases`, sex, level, and `summary_es` of one to three sentences. For `main` people also `life_story_es`, in the order the life was lived.
3. **Groups of people and institutions** (`collectives`).
4. **Events.** If their papers call somebody by the name of a group, put it in `groups`. One for each act or decision: an arrest, a sentence and an appeal are three. Title neutral and plain, date, place **with its role**, the places where it had its effect (`places_affected`) if it was decided for somewhere else, what happened, whether it is established or alleged.
5. **The part each person had** (`takes_part_in`), with offences, outcomes, penalties and harms.
6. **Names applied** (`group`, `called`), each with the word in `term`, the speaker and the `stance`. The stance is required: does that speaker affirm the name, report it from others (`reports`: "he said that he was a tinker"), doubt it or deny it? A petition is written by a lawyer: say `speaker: lawyer` and for whom in `on_behalf_of`. What a witness heard from somebody has that person in `heard_from`. A court that uses a name in passing records it (`recorded`); it rules (`ruled`) only when the name is what it decides.
7. **Origin, home, presence and journeys**: every place, with what it was for that person, and the order if the source tells it. Write the life as a list of stops first (where, when, how we know) and then check that each stop is a field. A place where they worked, were arrested, heard, jailed or married is a place where they were: if the text shows it and does not say it, enter it as an inference, never as a statement ([guide](../docs/EXTRACTION_GUIDE.md#places-and-journeys)).
8. **Birth, baptism, age, marriage, children, death, burial.**
9. **Ties**: kin, master and enslaved, employer and servant, godparents, neighbours, partners.
10. **Work, goods and money**: trade in the words of the source, wages, debts, prices, dowries, ransoms, fines.
11. **Body, mind, language, letters**: signs or does not sign, languages, dress, illness, marks, as said and by whom.
12. **What they say for themselves**, and what they deny (`stance: denies`).
13. **Who decided, on what evidence, who set it going, what was at stake** (`decided_by`, `proof`, `started_by`, `at_stake`).
14. **What the act did to a group** (`impacts`).
15. **Sizes**: how many people, houses, days, deaths, with who gives the figure.
16. **The document behind** each study, page or entry you used: `primary_sources`.
17. **What failed**: `discarded` for what you left out and why, `leads` for what you only saw in a search engine, `readings` for what you read, what you did not, and how much of it you copied (`copied`), `searches` for what you looked for, how you chose it and how much you read.
18. **On what basis each speaker defines the group** (blood, trade, way of life, religion…), also when they reject one: `group_bases`, with the exact words. When somebody denies something, say which: that the name applies, a trait tied to it ("no todas somos malas" keeps the name), or what should follow from it. Only the first is `stance: denies`.
19. **Which institution acted, through which officer, and by what right**: `institution_acts`, with the office and the name as written, and how you know that it was that body. Whom it answered to and what it could do, when the paper says so: `institution_relations`, `institution_powers`. Who wrote the paper: `source_makers` ([how](recipes.md#an-institution-its-officers-and-what-it-did)).

Two things are done in the same pass, and are as much a part of entering a text as its people and its events:

- **Take the text apart** into who says what: `sayings.json`, in the same folder. Every passage with words of the text is taken apart, or left out with one of [the four reasons](../docs/READING_PASS.md#what-may-be-left-out-of-the-taking-apart). [SAYINGS.md](../docs/SAYINGS.md) says how. The reasons given for or against go in `arguments.json` ([how](../docs/ARGUMENTS.md)). So every passage that you copy goes in `passages`, and not only in the report.
- **Answer every question of the list**: `pass.json`, in the same folder. `python3 tools/check_pass.py --start contributions/<area>-<topic>-NN` prints one to finish. Go through [the questions](../docs/READING_PASS.md#the-questions) with the document open: enter what you find, and write "nothing" only after looking. The steps above are the order in which to read. The list of questions is what says that nothing was forgotten.

For a novel, a play or a song it is the same, with `works.json` in place of the batch.

If this is too much for the time there is, **read fewer documents and finish each one**. A text half entered has to be opened again, and that is what this rule is for.

For each claim ask five questions: *who says it, in which act, how surely, when, and on which page?*

**Show the words.** Most of the older claims cannot be checked without going back to the archive, because nobody copied the words they rest on. New work must not add to that gap. Five kinds of claim always carry the words of the document: the names of groups (`group`, `called`, `member_of`), kinship, prosecution and punishment, property, and places (origin, home, presence, journeys). For each of them do one of these:

- `quote`: the words, letter by letter, as they stand between «…» in the report. One quotation may serve several claims. In a list, quote the line with the name, and link the heading that carries the word.
- `links`: join the claim to a passage that is already in the database, or to one of your own in `passages`. Give the claim a `key`.
- `passages`: a longer text of the document, copied whole, one for each page or image. All its words must stand in the report, in the same order. They need no marks around them there, and points or line breaks may differ. What is yours and not the document's ("Imagen 2", "al margen", "sin leer") goes in square brackets. `check_batch.py` gives an error if a passage is not in the report, because it would not enter the database.
- `basis: inferred`, if no document says it and you deduce it.
- `note`: "No transcription: …" with the true reason, if the words cannot be copied (the page is damaged, the study does not give them). **Never write a quotation to satisfy the program.** A gap that is declared is better than words nobody wrote.

The faults that the reviews of this database found most often:

- The seat of a court, or the town where a paper was signed or printed, taken as a place where the person was. It goes only on the event, with `place_role: decided` or `published`.
- A decision that has only the place where it was taken. An order signed in Seville about Asturias, or a pardon given at court to a woman of Tortosa, also needs `places_affected`.
- A thin report: the fields that existed that day were filled, and the rest of the document was left behind.
- A charge entered as a fact, or as a name of the person.
- The voice of a scholar or a cataloguer given to a witness, or our own deduction given to the document. Ours is `speaker: researcher`, `modality: deduced`.
- An order taken as proof that the thing was done.
- "Vecino de" taken as living there that day, and "natural de" as having come from there that year.
- Who pays and who is paid, turned round.
- A place that appears in the title or in the summary and in no field. The commonest case: a life told in order in `life_story_es`, of which the fields hold only the birthplace and the trial.
- The date of the paper used as the date of a fact that happened before it.
- Two people of one name made one.

## 7. Check

```sh
python3 tools/check_batch.py contributions/<area>-<topic>-NN
```

It must show **0 errors**, also in the part called "the one pass": it names every question that nobody answered, every "nothing" where something was entered, and every passage that was not taken apart. It also counts how many of your claims of those five kinds show their words. In batches made from 27 December 2026 on, a claim of those kinds without words, when the document itself was read, is an error, and so is a quotation that is not in the report. Read every warning, and either repair it or say in the report why it stands. Never silence a warning by inventing a value.

The program cannot tell whether what you wrote is true. So then:

1. Take 15 claims at random and compare each with the document: person, date, place, speaker, who pays, charge or ruling. If two or more are wrong, go over everything of that kind.
2. Read `summary_es` and `life_story_es` again and strike out every statement that no claim supports.
3. Look for what is in the text and in no field: every place, date, sum, relative and trade named in your report.
   Then ask of the report: **if a new field were added tomorrow, could it be filled from here without opening the web page or the image again?** If not, go back now, while the document is open.
4. Follow five claims from the claim to the paper, as a reader would: does the link open that document, and does the page or image hold the words?
5. If you changed anything that was already in the repository, run `python3 tools/no_worse.py` after `git fetch origin main`. It must report 0 losses, or you explain each one when you hand over.
6. If you can, have another assistant or person follow [check-the-work.md](check-the-work.md) without seeing your reasoning.

## 8. Hand over

Open a pull request with the folder in `contributions/`, or send the folder in an issue. Say, in no more than 150 words: what you read, what you entered, what the questions found empty that one would expect to be full, what you left out and why, the doubts, and what somebody should read next. [contributions/README.md](../contributions/README.md) explains what happens then.
