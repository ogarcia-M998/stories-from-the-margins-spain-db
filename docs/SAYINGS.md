# How to record who says what

*[En español](SAYINGS.es.md)*

A paper may say "he is no gitano". Somebody says it, to somebody, about somebody, and denies it. This page explains how a text is broken down so that those four things stay apart.

*Óscar, the owner of the project, asked for this and approved it on 27 December 2026, after three trials with 22 texts. The first file is [dichos-y-declaraciones-01](../contributions/dichos-y-declaraciones-01/report.md).*

## The parts

| Part | What it is | In "el dicho Francisco Hernandez no hera xitano" |
| --- | --- | --- |
| **Saying** | Somebody says something to somebody. It can stand inside another | The lawyer speaks to the judge, inside a royal letter |
| **Statement** | One thing that can be said, apart from who says it and from yes or no | Francisco Hernandez / is / xitano |
| **Stance** | What a saying does with a statement, with the exact words | The lawyer **denies** it: «no hera xitano» |
| **Marker** | A word that weakens or strengthens a stance | «en caso negado»: contrary to fact |
| **Interpretation** | What a reader infers and the words do not say. Signed | He leaves the law standing: he says that it does not reach him |
| **Unknown** | What the text leaves unanswered, and why | Whether it also says «español»: undecided |

## Eight rules

1. **None of this is a claim of the database.** These tables read again words that are already there. No figure adds them to `claims`. If a stance and a claim say the same from the same words, `claim` joins them, and they are one thing said once.
2. **A statement is not true for being here.** It is only something that somebody can affirm, deny or suppose.
3. **The main denial goes in the stance, and nowhere else.** "Nobody was there" is *some were there*, denied. "Not all" is *all*, denied. A ban that a text reports is *may*, denied. Denials inside a word or a phrase stay in the statement: "without a licence", "refuse", "ceased".
4. **An order is not affirmed.** What a speaker orders or asks for is `calls_for`. What a speaker orders not to be done is `forbids`.
5. **Nothing inferred is a stance.** Irony, a hint, a link that no word marks: `interpretations`.
6. **Every stance shows its words**, letter by letter, from a passage that is in the database.
7. **A gap is noted.** `not_stated`, `illegible`, `undecided` and `not_read` are four different things.
8. **How somebody answers a rule belongs to those words, and never to the person.**

## `sayings.json`

It goes in the folder of the contribution, with its report. If a passage is not in the database, it goes in a batch of the same folder.

| Field of a text | Meaning |
| --- | --- |
| `key` | Never used again for another text |
| `passages` or `work_passages` | The passages of one document, or of one edition of a work |
| `readers` | How many readers broke it down separately before it was agreed. 1 is an honest answer |
| `reader`, `read_on`, `note_en` | Who signs, when, and what was hard or left out |
| `sayings`, `statements`, `stances`, `markers`, `interpretations`, `unknowns` | The parts |

### Sayings

A new saying begins when the voice, the listener or the force changes. Exactly one stands inside no other: the voice of the paper or of the narrator, also when only the heading shows it (then it has no `words`). A saying needs content. "They threaten them", with no word of the threat, is a deed told.

- `force`: `tells`, `asks`, `orders`, `requests`, `promises`, `threatens`, `exclaims`. An accusation or an answer is `tells`.
- `roles`: `speaker`, `composer` (made the words), `writer` (wrote them down), `for_whom`, `addressee`. `id` leads to a person or a character. If nobody is named, write "not named".
- `obtained`: how the words were got: `inquiry`, `examination`, `confession`, `unasked`, `not_stated`. Once in each text, on the main saying.
- `voice`: `yo`, `we_group`, `we_office` (the we of a king or a court), `nobody`.

### Statements

`subject`, `relation` and `object`, in English. Names, and words that class people (gitano, agote, negre), stay as written. One statement for each verb or quality. Two words for one deed make one; two deeds make two.

| `kind` | Test, in this order | |
| --- | --- | --- |
| `called` | A name or membership of a kind of people is put on somebody | is |
| `becomes` | Turns into, starts or stops | does |
| `undergoes` | Something happens to the subject | does |
| `acts` | The subject does, says or behaves | does |
| `tied` | Placed with respect to somebody or something: son of, lives in, holds an office | is |
| `like` | How the subject is: a quality, a condition, a state of mind | is |
| `link` | Joins two statements | |
| `unclear` | None fits, or two fit equally | |

- `holds`: `once`, `often`, `for_now`, `lasting`, `by_nature`, `not_said`. Descent is `tied` and `lasting`. `by_nature` is only for a text that presents a trait or a deed as born, inseparable or destined: "nacieron en el mundo para ser ladrones".
- `norm`: `must`, `may` or `can`, only if the text *tells* of a rule or a capacity. An order that somebody gives needs none.
- `amount`: `all`, `some`, `one`, `several` or a number, when the words count the subject. "Many people" is `several`.
- `pieces`: when, where, how, with what, for what, except.
- `subject_ids`, `subject_group` (and the same for `object`): who they are in the database. The group is the one that **the words name**. It puts nobody in it.
- `subject_statement`, `object_statement`: another statement. "She never said that he is a baker."
- `ideas`: a short list of ideas (`thief`, `poor`, `outcast`…), each with the word as written. For finding how the same idea is said in many ways.

**Equal parts make one statement**, so whoever affirms it and whoever denies it meet there. A statement belongs to its document, unless it speaks of somebody identified and says something that can be compared. Statements that are nearly alike are not joined: a reader decides that.

### Links

A link is a statement with two ends, `from` and `to`, and needs a stance like any other. `from_denied` and `to_denied` say which end is taken as denied. An end that the text asks for is `?`. Relations: `reason_for`, `even_if`, `instead_of`, `follows`, `contradicts`, `explains`, `example_of`, `more_exact_than`, `compares`, `condition_for`, `purpose_of`, `contrasts`, `fulfils`.

- "Not A but B": B `instead_of` A, with A denied.
- "If A, then B": A and B are `supposes`, and the link is affirmed.

### Stances and markers

`affirms`, `denies`, `supposes`, `questions`, `leaves_open`, `calls_for`, `forbids`. The outer voice takes no stance on what another says unless its words do.

A marker has an `effect` (`weakens`, `strengthens`, `hearsay`, `contrary_to_fact`) and says which stances it reaches, `stated` or `open`.

**A name used in passing is a stance of its own.** In «lo dit negre es tant pobre» the king says that the man is poor, and only repeats that he is called negre: `hearsay`. **An explanation in brackets** belongs to whoever tells or writes it. **"Se dizen", "llamado"**: who gives the name is `undecided`.

### Interpretations

`says_en`, `why_en`, and `sure`: 1 a guess, 2 likely, 3 almost sure. They are proposals until a person accepts them.

If somebody answers a rule, add `rule_en` (which rule), `words` and `response`. The four answers come from Jesús Ibáñez, whose names are kept beside ours in `v_answers_to_rules`:

| `response` | What they do | Ibáñez |
| --- | --- | --- |
| `accepts` | Leave the rule standing: obey, say that it does not reach them, beg for mercy | conversa |
| `refuses` | Do not comply, or turn its values round | perversa |
| `questions_ground` | Attack its reason, or the right to make it | subversiva |
| `shows_impossible` | Show that nobody can obey it, or that obeying leaves one guilty anyway | reversiva |
| `cannot_tell` | They answer, and it is not clear how | |

Using a rule in one's own favour is not an answer to it: that goes in `rules_invoked`, in the batch.

## In the database

Nine tables: `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_markers`, `idea_words`, `interpretations` and `unknowns`. A key becomes an identifier. Four views:

- `v_stances`: the easiest way in. Who, inside whose saying, says yes or no to what, with the words.
- `v_statement_voices`: the statements on which there is more than one stance.
- `v_answers_to_rules`: how rules are answered.
- `v_idea_words`: the words used for each idea, and of whom.

A character of a novel has an identifier that begins with `CH-`, and is nobody real. Keep them apart in any figure: `edition_id` is filled for works and `source_id` for documents.

## How to add a file

    python3 tools/check_sayings.py --show contributions/<area>-<topic>-NN

It must report 0 errors. `--show` prints each text in plain lines: read them beside the words. The program cannot tell whether a voice is right, and that is where the trial readers failed most: in two texts both gave words to the wrong person.

## What is not here yet

- **Who asked.** In an interrogation the question shapes the answer. This has not been tried on one.
- **What moves between people** (goods, people, messages). Two readers agreed in 6 texts of 20, so the rule has to be written again.
- **Most of the database.** Only the trial texts are broken down. Counts from these tables say nothing about the rest.
