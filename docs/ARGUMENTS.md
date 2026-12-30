# How arguments are recorded

*[En español](ARGUMENTS.es.md)*

A document can call somebody a gitano, a slave or a vaquero. It can also give **reasons**: these people have no trade, that woman was born free, whoever holds a slave must show papers. This page explains how the database keeps those reasons, who gave them, and who answered them.

*The owner of the project approved these four tables on 25 December 2026. The first file is [argumentos-ocho-documentos-01](../contributions/argumentos-ocho-documentos-01/report.md).*

## Six rules

1. **Every argument is somebody's.** It is never a fact about a person or a group. "They have no trade" means that a prosecutor said so.
2. **An argument gives nobody a label.** Nobody becomes a member of a group because an argument about that group was used for or against them.
3. **Exact words come first.** Every argument carries words that stand letter by letter in the document. The short paraphrase only helps to read them.
4. **A gap stays a gap.** If the document does not say who spoke, for whom or why, the field stays empty or says `not_stated`.
5. **The number of arguments measures nothing.** A long lawsuit has many and a short letter has few. Never use the count to say how strong, common or true something was.
6. **A reading is a proposal.** What an argument *does* is kept apart from what it *says*, with the name of whoever proposed it. Only a person can accept it.

## The four tables

### `argument_texts`: one occasion on which somebody speaks

A lawsuit usually holds several texts: a claim, an answer, a ruling. A petition that runs over two pages, or that is copied twice, is one text.

| Field | What it holds |
|---|---|
| `source`, `images` | The document and the images where the text is |
| `speaker`, `speaker_persons` | Who speaks, as a name or a description, and their records in the database |
| `composed_by` | Who chose the words: `party` (the person concerned, also through a notary), `lawyer`, `authority`, `not_stated` |
| `reaches_us` | `copied` (the text itself is there) or `retold` (somebody else reports it: "dixo que…"), or `not_stated` |
| `for_whom`, `to_whom` | On whose behalf, and to whom |
| `kind` | `petition` `claim` `answer` `reply` `appeal` `ruling` `order` `letter` `report` `statement` `deed` `testament` `power_of_attorney` |
| `date`, `place` | When and where |
| `answers` | The texts that it replies to or decides on |
| `reasons` | For decisions read whole: `given` or `none_given`. If what we read is an edition or summary that leaves the reasons out: `left_out_by_edition`, and which edition in the note. A decision without reasons is recorded as that, and nobody guesses the reason |
| `discourse` | In what setting the words were used: `legal` `administrative` `religious` `scholarly` `press` `literary` `oral` `private`. [The same list](WORKS.md#the-level-of-the-discourse) as for literary works. It is never worked out from the kind of source: leave it empty until somebody has read the text for it |
| `discourse_sure`, `discourse_why_es`, `discourse_why_en` | How clear that setting is, 1 to 3, and why. Both go with `discourse` |
| `asks_es`, `asks_en` | What the speaker wants |

### `arguments`: one reason, claim, denial, request or order

It turns on somebody belonging to a group, or on what follows from it, and could be answered on its own. Two reasons that could be answered separately are two arguments.

| Field | What it holds |
|---|---|
| `text`, `source`, `image`, `words` | Where it is, and the exact words |
| `gist_es`, `gist_en` | A paraphrase in one plain sentence |
| `group_named` | The name that the text uses, as it writes it. Empty if it names none |
| `kind` | What the reason rests on: `origin` (birth, descent, homeland), `character` (habits, language, way of living), `offence` (an offence charged to the person, or a punishment already received: theft, flight, rebellion, galleys, broken banishment; also when it is denied), `comparison`, `harm` (danger or damage, to them or by them), `status` (free, slave, resident, a body or not), `right` (custom, possession, title, proof, law), `worth` (honour, religion as merit), `measure` (what should be done), `motive` (why somebody does it) |
| `side` | `for` or `against` those to whom the name is applied, in this dispute. Or `neither`, or `unclear` |
| `act` | `states` (also when it denies), `doubts`, `asks`, `orders` |
| `even_if` | `true` if it is said only for the sake of argument: "even if he were a gitano". It is never an admission |
| `sure` | 1 to 3: how clear it is that the words say this |
| `found_by` | 1 or 2: how many independent readers found it |
| `differences` | Where two readers did not agree, both answers |

### `argument_links`: who answers whom

`from` an argument `to` another: `answers` (replies on the same point), `decides_on` (a ruling or order settles it), `takes_up` (gives the same reason again, or relies on it). `basis` is `stated` when the document itself says that one replies to the other, and `inferred` when a reader saw it. No link can go to something that was said later.

### `argument_readings`: what an argument does

| Field | What it holds |
|---|---|
| `on` | The arguments that the reading rests on |
| `level` | The three cases of [what a word says and what it does](SAYING_AND_DOING.md): `document_tells`, `words_show`, `cannot_tell` |
| `does_es`, `does_en` | What it does |
| `against_es` | What speaks against the reading |
| `would_disprove_es` | What would show that it is wrong |
| `reader`, `date`, `state` | Who proposes it, when, and whether it is a `proposal`, `accepted` or `rejected`. To accept or reject it, `checked_by` and `checked_on` name the person |

## Which place for what

- **A name given to somebody** ("morisca", "vaquero") is still an ordinary claim, with who said it.
- **What happened** is still an event.
- **What a source argues about sex or gender** already has a place: the claim `gender_reading`. Use it when the source speaks of a woman or a man as such. Use an argument when the reason turns on belonging to one of the groups. If it does both, record both.

## How to add a file

Write `contributions/<area>-<topic>-NN/arguments.json` and a `report.md`. The document and its transcription must already be in the database or in another contribution. Then run:

    python3 tools/check_arguments.py contributions/<area>-<topic>-NN

An argument can answer one that is in another file. Name it with the folder and the key: `argumentos-ocho-documentos-01/1557-a049`.

It must report 0 errors. It checks every quotation letter by letter, every code, every link and its order in time. It cannot tell whether a paraphrase is good. For that, a second reader works without seeing the first.

## What was tested, and how well it works

Two readers coded the same pages without seeing each other's work, twice. In the second test they paired 76 arguments. They agreed on the side in all of them, on `even_if` in 96%, on the kind in 95% and on the act in 89.5%, just below the mark of 90% set beforehand. For that reason `states` and `denies` were joined. That repair has not been tested. Each reader also missed some arguments that the other found: one reached 83% and the other 74%, below the mark of 75%. So **a file by one reader is never complete**, and `found_by` says which arguments only one of them saw.
