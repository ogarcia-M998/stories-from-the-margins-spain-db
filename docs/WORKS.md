# How literary works are recorded

*[En español](WORKS.es.md)*

A novel, a play or a song can speak of gitanos, Jews or chuetas, invent some of them, and tell what is done to them. The book is a document of the database like any other. Its characters and scenes are not people or events, and this page explains how they are kept, on a level of their own.

*Óscar, the owner of the project, asked for this on 26 December 2026. The first file is [literatura-gitanos-judios-chuetas-01](../contributions/literatura-gitanos-judios-chuetas-01/report.md).*

## Seven rules

1. **Nobody invented is ever counted as real.** A character is not a person of the database, and an episode is not an event. They have tables and identifiers of their own (`CH-`, `EP-`). No figure, map or network of people or events may read them.
2. **A work is evidence of what was written, not of what happened.** A novel of 1613 shows what could be printed about gitanos in 1613. It does not show what gitanos did.
3. **Exact words come first.** Every quotation stands letter by letter in a passage, and every passage in the report, with its page, its image and its edition.
4. **Say who speaks.** The author, the narrator and a character are three voices. What a character says is not what the author thought.
5. **A real person in a fiction stays apart.** Write `real_person` with the identifier, `P-…` or, if the character is a group, `C-…` of one particular collective, only where the text makes it certain, and say who makes the identification and how sure it is. What the work tells about them never goes into their record, and a pointer to a collective says nothing about its members. A whole people is no collective: it goes in `groups`.
6. **The number of quotations measures nothing.** These works were chosen because they speak of a group.
7. **Rights.** A work in the public domain can be quoted at length. From a work still under copyright, take the reference, facts and short quotations with their page. Do not copy the notes of a modern edition.

## The level of the discourse

`discourse` says in what setting the words were used. It is the same list for every table that needs it.

| Code | Setting |
|---|---|
| `legal` | Courts, and the making of general rules: laws, petitions to the Cortes, ordinances |
| `administrative` | The crown and its officers dealing with one case |
| `religious` | Sermons, catechisms, church writing |
| `scholarly` | Studies and treatises |
| `press` | Press and public debate, pamphlets too |
| `literary` | Novels, tales, plays, poems, sketches |
| `oral` | Songs, sayings and tales passed on by word of mouth |
| `private` | Letters and documents not meant for others |

It is the setting of the words. It is not the trade of the speaker, nor the kind of book where we read them. A judge's notice in a newspaper is `legal`. If a text was really used in two settings, record two texts.

## The six tables

### `works`

`title`, `part_of`, `author`, `form` (`novel` `short_novel` `tale` `play` `poem` `song` `sketch` `essay` `other`), `language`, `written`, `first_printed`, `dates_note_es`, `groups`, a summary in Spanish and English, and:

| Field | What it holds |
|---|---|
| `truth` | `fiction`, `presented_as_true` (the work says that it happened) or `mixed` |
| `read`, `read_note_es` | `whole`, `part` or `not_opened`, and exactly what was read |
| `refers_to` | Records of the database that the work is about, each with its reason |

### `editions` and `passages`

The copy that was opened: place, printer, year, link, and how a page is found among the images. `edition_kind` is `first`, `later`, `collected`, `facsimile`, `modern` or `unknown`. A passage gives the `page`, the `image` and the `text`. `read_from` is `image` or `ocr`, and `ocr` means that nobody has yet looked at the image. For an edition known only by its text, `image` is 0.

The program makes a document from each edition, by its link: a row of `sources`, with `type` taken from `form` and `role` = `literature`. If `discourse` is neither `literary` nor `oral`, no rule knows the role: write `role` in the edition (`of_the_time`, `study`…), as in the `sources` of a batch. The passages go into `passages`, with all the others. So a book counts once, also when several works are read in it, and a work read in two books is one work in two documents. You do nothing for this: hand in the works as this page says. In the public tables the edition is `work_editions`, with `source_id` for its book, and `work_passages` is a view.

**A book can also be the source of facts**, such as the notes of whoever collected the songs. Then name it in the `sources` of a batch, with the same link, and copy those words there as `passages`. If the work presents itself as invented, no statement may rest on its words, and the build stops. If it is `presented_as_true` or `mixed`, a reader may join a statement to one of its passages (`WP-…`) with a `link` that gives the reason.

### `characters`

| Field | What it holds |
|---|---|
| `name`, `other_names`, `sex`, `age` | As the work gives them. Somebody without a name gets a description |
| `kind` | `fictional`; `real_person_in_fiction`, somebody who existed, as the work imagines them; `presented_as_real`, when the work tells of them as somebody who exists or existed, such as the author of a life or the people met on a journey; or `unclear` when the work does not let us know. `presented_as_real` is what the work claims, and proves nothing: the proof goes in `real_person` and its basis. A work that says it tells true things may still have a character that it gives as invented |
| `groups` | Each group with the `word` used, who says it and the passage. Nobody gets a group from a surname, a trade or a guess |
| `turns_out_es`, `turns_out_en` | What the work reveals at the end |
| `real_person`, `real_person_basis_es` | See rule 5 |

### `episodes`

What happens in the work, in one order: `what_es`, `by` and `to` whom, and `acts`, with the same codes as the events of the database (`mechanism`), so that invented and real treatment can be compared without being mixed.

`place` is the name as the work gives it. `place_kind` is `real`, `invented` or `not_located`. Only a real place has `place_id`. `place_role` is `set_there` or `told_of`. `story_time` is the time inside the story, never the date of the work.

### `portrayals`

One thing that the work says about somebody because of the group, or about the group.

| Field | What it holds |
|---|---|
| `words`, `passage` | The exact words and where they stand |
| `voice_in_work` | `author`, `narrator`, `character`, `stage_direction`, `lyric`, `quoted_text` |
| `speaker`, `about` | Which characters. `speaker_es` if the speaker has no record |
| `group_named`, `race_word` | The name used and the word "raza" or its forms, as written. Empty if they are not there |
| `name_use` | What is done with the name, and only with the name: `applied` to others, `claimed` for oneself, `denied`, `given_up`, `mocked`, `replaced` (another word is put in its place), `forbidden` (somebody bans the word) or `untouched` (these words do nothing with it) |
| `attributes` | What is tied to the name: see below |
| `bases` | What makes somebody one of the group, for this speaker: see below |
| `gist_es`, `gist_en` | One plain sentence |
| `sure`, `found_by` | 1 to 3, and how many independent readers found it |

#### The name and what is tied to it

Denying a name and denying what is said of those who bear it are two different things. When Preciosa says "no somos ladronas", she still calls herself a gitana. What she denies is theft. So `name_use` is `claimed`, and the denial goes in `attributes`.

Each entry of `attributes` has:

- `what_es`, `what_en`: the attribute, in a few plain words.
- `words`: the exact words, inside `words` of the portrayal.
- `stance`: `affirmed`, `denied`, `mocked`, or `reported` (the speaker tells that others say it, without taking it up). It is always what the speaker of these words does, not what we think.
- `of_whom`: `all` the group, `not_all`, or only `these`. It is required when something is denied. "No todas somos malas" is `not_all`: it grants that some are.
- `note_es`: a doubt, or what is only implied.

A portrayal without `attributes` ties nothing to the name in the words quoted.

#### What makes somebody one of the group

`bases` says on what ground the speaker decides who belongs: descent, blood, race, religion, trade, way of life and so on. It has the names and the rules of `group_bases`, which does the same for real documents ([how](EXTRACTION_GUIDE.md)), so the two levels can be compared without being mixed.

Each entry has `basis` (a code of `grounds`), `words` (exact, inside `words` of the portrayal), `told` (`stated`, `in_the_name` or `inferred`), `use` (`defines`, `sign`, `proof`, `against`, `supposed` or `rejected`), `sure` (1 to 3) and `note_es`, which is required when something is inferred.

`race` and `blood` are used only when the words say *raza*, *casta*, *semita* or *sangre*, or the same words in the language of the work, such as French *race* and *sang*. The word is recorded as written, and never with today's meaning. An attribute is what members are said to be like. A basis is what makes them members. The same words can be both: "son en ellos como acidentes inseparables".

`leads` holds what was seen and not read. `corrections` keeps every value that was changed: `table`, `record`, `field`, `before`, `after`, `reason_es` and `on` (the day).

## In the database

Each file fills `works`, `work_editions`, `characters`, `episodes` and `portrayals`, and puts its books in `sources` and its words in `passages` and `passage_locations`. The fields have the names of this page, with these differences: a key becomes an identifier (`work_id`, `edition_id`, `passage_id`, `speaker_id`, `real_actor_id`, and `real_person_id` too if it is a person), a list of keys becomes a list of identifiers (`by_ids`, `to_ids`, `about_ids`, `passage_ids`), and `order` is `story_order`. `leads` stays in the file. If a character has `real_person_id`, nothing changes in the record of that person.

## How to add a file

Write `contributions/<area>-<topic>-NN/works.json` and a `report.md` with every passage. Then run:

    python3 tools/check_works.py contributions/<area>-<topic>-NN

It must report 0 errors. It checks the quotations, the codes, the places and that nobody is mixed with another work. It cannot tell whether the speaker or the summary is right. **Check who is spoken to**: in the first file two quotations had been given to the wrong person, and only reading the page again showed it.

**The work is read in one pass.** In the same folder go `sayings.json`, with each passage taken apart into who says what ([how](SAYINGS.md)), and `pass.json`, with an answer to every question that is asked of a literary work ([how](READING_PASS.md)). They name the passages, characters and portrayals by the identifiers that `python3 tools/check_pass.py --ids contributions/<area>-<topic>-NN` prints. Then run `python3 tools/check_pass.py contributions/<area>-<topic>-NN`.

What this record does not have yet is in the report of the first file: who listens, how bodies are described, and readings of what a scene does.
