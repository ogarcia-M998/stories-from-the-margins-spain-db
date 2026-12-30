# One pass over each text

*[En español](READING_PASS.es.md)*

Whoever reads a text fills everything that the text has something to say about, in the same pass: every table, and also the taking apart of the text into who says what. Then nobody has to go back to the archive to fill a table.

*Óscar, the owner of the project, set this rule on 28 December 2026. Until that day only 72 texts had been taken apart. The guides did not ask for it, and no check noticed.*

## How to do it

1. Read the text and write the report, as [read-a-document.md](../prompts/read-a-document.md) says.
2. Go through [the questions](#the-questions) with the text in front of you. Each one says which tables it fills. Enter what you find, in the same folder: the batch, `arguments.json`, `works.json`, `sayings.json`.
3. Take the text apart ([how](SAYINGS.md)). Every passage is taken apart, or left out with a reason.
4. Write the answers in `pass.json`. This prints one to finish, with "filled" where you have entered something and "?" where you still have to look:

       python3 tools/check_pass.py --start contributions/<area>-<topic>-NN > contributions/<area>-<topic>-NN/pass.json

5. Run `python3 tools/check_batch.py contributions/<area>-<topic>-NN`, which also checks the pass. For a folder that has only `works.json`, run `python3 tools/check_pass.py` on it. It also says when another folder has taken apart, or left out, the same passage.

**An answer is given after looking, and never to satisfy the program.** Do not turn every "?" into "nothing" at once. The check sees whether an answer is there. It cannot see whether it is true.

## The answers

| Answer | Meaning |
| --- | --- |
| `"filled"` | The text says something about this, and it was entered |
| `"nothing"` | You looked, and the text says nothing about this. It is an answer, and a useful one: an empty table can then be told from one that nobody looked at |
| `{"not_done":"why"}` | You read the text and did not look for this. For a new text only `judged` may have this answer, because it needs two readers who have not seen each other's answers. If something else cannot be done, read fewer texts and finish each one |

"Nothing" speaks of the part that was read. What was not read is said in the report and in `readings`.

## What may be left out of the taking apart

Every passage with words of the text is taken apart, or stands in `left_out` with one of these reasons. The words of an archivist or a scholar are not counted.

| `why` | When |
| --- | --- |
| `no_statement` | Nobody says anything there: a heading, a date, an address, a signature, a page number |
| `list` | One line of a roll, a census or an inventory. Every line says the same of somebody else, so the heading and one line are taken apart. `like` names that passage |
| `repeated` | The same words again: another copy, another reading, a formula that comes back. `like` names the passage that was taken apart |
| `illegible` | Too damaged or doubtful to know who says what |

"It is long", "it is not interesting" and "there was no time" are not reasons. A short formula in which somebody orders, swears or denies something is a statement, so it is taken apart.

## `pass.json`

It goes in the folder of the contribution. [The example](../contributions/example-area/pass.json) is complete, with its [report](../contributions/example-area/report.md) and its [text taken apart](../contributions/example-area/sayings.json).

```json
{"schema":1,"batch":"<area>-<topic>-NN","created_by":"…","created_on":"2026-12-29","reports":["<area>-<topic>-NN/report.md"],
 "texts":[{"sources":["F-…"],"read_on":"2026-12-29",
   "answers":{"words":"filled","rules":"nothing","judged":{"not_done":"It needs a second reader"}},
   "left_out":[{"passages":["T-…","T-…"],"why":"list","like":"T-…"}]}]}
```

| Field of a text | Meaning |
| --- | --- |
| `sources` or `works` | The documents, or the literary works. Several can share their answers only if the answers are true of each one: ten entries of one register, for example |
| `read_on`, `reader` | When, and who, if it is not `created_by` |
| `answers` | One for each question of the list, none missing |
| `left_out` | The passages that are not taken apart: `passages`, `why`, `like`, `note_en` |
| `note_en` | Anything a later reader should know |

Documents, passages, works and characters that are still waiting have no identifier in the database yet. The program knows the one each of them will be given, and prints it beside its key:

    python3 tools/check_pass.py --ids contributions/<area>-<topic>-NN

`sayings.json` and `pass.json` use those identifiers, so a new document or a new work can come with its text taken apart in the same folder. The identifier of a passage comes from its words: if you correct the passage, print the list again.

## The questions

This list is made from `pipeline/tools/reading_pass.py`, and is changed there.

<!-- questions -->

### For a document

| Section | Question | Tables |
|---|---|---|
| `words` | What does the text say, word for word? What was read, and what was not? | `sources`, `readings`, `passages`, `passage_locations`, `passage_links` |
| `paper` | Who wrote the document, asked for it, published it or keeps it? | `source_makers` |
| `about_paper` | Does anybody say that the document is a copy, forged or misdated? Which documents does it cite or rest on? | `source_remarks`, `primary_sources` |
| `people` | Who is named or described, also as witness, clerk, neighbour or child, and under which names? | `actors`, `names`, `records`, `entities` |
| `life` | Birth, baptism, age, marriage, death; where they come from and where they are vecinos? | `claims` |
| `journeys` | Where did they live, stay, go or pass, in which order, for how long and why? | `claims` |
| `kin` | Who is whose father, mother, spouse, child, godparent or guardian? Who lives with whom? | `claims` |
| `ties` | Who owns, employs, teaches, trades with, accuses or is tied to whom? | `claims` |
| `work` | What do they work at? Which other trades are named? | `claims`, `claim_trades` |
| `goods` | Which sums, prices, wages, debts, houses and goods, and who pays? | `claims`, `money` |
| `body` | Language, looks, dress, health, custom, housing, hunger, whether they sign or read? | `claims`, `claim_codes` |
| `group_names` | Which name of a group is given to whom, by whom, in which word? Does anybody refuse it? For what reason? | `claims`, `event_groups` |
| `group_basis` | What makes somebody one of them, for whoever speaks? Or does nobody say it? | `group_bases`, `basis_readings` |
| `group_traits` | What are those who bear the name said to be or to do? Does anybody deny it? | `group_attributes` |
| `group_follows` | What must follow, or is ordered, because of the name? | `group_consequences` |
| `gender` | What does the text tie to being a woman or a man? | `claims`, `event_impacts` |
| `events` | What happened, where and when, who took part and how? Are there two versions? Does anybody get out of slavery or captivity, and in what way? Does anybody die while held? | `events`, `versions`, `claims` |
| `effects` | What did each decision or event change for a group? Did it have its effect somewhere else? | `event_impacts`, `claims` |
| `case` | Who began it and what was at stake? Charge, law applied, proof, threat, decision, ending, punishment, harm? | `claims`, `offences`, `outcomes`, `penalties`, `harms` |
| `rules` | Which laws, privileges or customs does somebody lean on? | `rules_invoked` |
| `sizes` | How many people, houses, places or days? | `measures`, `claims` |
| `institutions` | Which court, council or parish did what, through which office? What could it do, and whom did it answer to? | `actors`, `names`, `institution_acts`, `institution_powers`, `institution_relations` |
| `places` | What other name does a place have here, how is it written, and what was it part of or subject to? | `place_names`, `place_relations`, `claims` |
| `time` | Does the document count days or years otherwise? Was it said long after the fact? | `claims` |
| `links` | Which event or statement follows, answers, revokes, repeats or contradicts another? | `claims`, `claim_links` |
| `testimony` | Who testifies, for whom, from whom did they hear it, in which act, and were they free to speak? | `claims` |
| `arguments` | Which reasons are given for or against, and who answers them? | `argument_texts`, `arguments`, `argument_links` |
| `sayings` | Taken apart: who says what to whom, inside whose words, and do they affirm it, deny it, ask it or order it? | `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words` |
| `questions` | Which questions are asked, and how is each one met? Is there a silence? | `question_replies` |
| `implied` | What do the words hint at without saying it? What do they leave open? | `interpretations`, `unknowns` |
| `voices` | Who is each voice, in both languages? If it speaks of several groups, on which side is it for each? Their sex, rank and living? | `voices`, `voice_sides`, `voice_people`, `profiles` |
| `judged` | Does the speaker have power over those spoken of? Do the words favour them? Under which group and idea does each phrase go? | `judgements`, `phrase_groups`, `trait_ideas` |
| `doubts` | Who may be the same person? Which place, tie or reading is doubtful, and what else could it be? | `claims`, `place_readings` |
| `no_field` | What does the text tell that has no field? | `claims` |

### For a literary work

| Section | Question | Tables |
|---|---|---|
| `words` | What does the text say, word for word? What was read, and what was not? | `work_editions` |
| `sayings` | Taken apart: who says what to whom, inside whose words, and do they affirm it, deny it, ask it or order it? | `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words` |
| `questions` | Which questions are asked, and how is each one met? Is there a silence? | `question_replies` |
| `implied` | What do the words hint at without saying it? What do they leave open? | `interpretations`, `unknowns` |
| `voices` | Who is each voice, in both languages? If it speaks of several groups, on which side is it for each? Their sex, rank and living? | `voices`, `voice_sides`, `voice_people`, `profiles` |
| `judged` | Does the speaker have power over those spoken of? Do the words favour them? Under which group and idea does each phrase go? | `judgements`, `phrase_groups`, `trait_ideas` |
| `the_work` | Which work is it, by whom, of which kind, and does it claim to be true? | `works` |
| `characters` | Who appears, and does the work show them as real? | `characters` |
| `episodes` | What happens, in which order and where? | `episodes` |
| `portrayals` | What is said of somebody because of the group, or of the group, and by whom? | `portrayals` |
| `portrayed_traits` | Which traits are given to the group, and which are denied? | `portrayals` |
| `portrayed_basis` | What makes a character one of the group, for whoever speaks? | `portrayals` |

<!-- end -->

## Texts that were read before

They are not wrong, and nothing in them has to be done again before new work goes on. Nobody asked them these questions, and the database says so instead of guessing:

- `v_reading_pass` has one row for each text and question. The answer is `filled`, `nothing`, `not_done`, or `not_asked` if nobody has answered. `not_asked` does not say that a table is empty for that text: something may have been entered before the question existed.
- `v_passages_apart` counts, for each text, the passages taken apart, those left out and those still to do.

Whoever goes back to an old text for any reason makes the whole pass over it and writes its `pass.json`. The check gives notes on old texts, and no errors, because they may be done little by little. **No figure may be read from an empty table without looking at these two views first.**

## When the model grows

A new table, a new block of a batch, a new predicate or a new field of a claim or an event goes in this list **in the same pull request** that makes it. The tests stop if it does not. There are two cases:

- **It fits a question that is already here.** Add it to that question. If the question now means more than it did, say so in the pull request: a "nothing" from before that day did not look for the new thing.
- **It needs a new question.** Add the question. For every text read before, `v_reading_pass` answers `not_asked` at once, and that is the exact list of what would have to be read again. The pull request says how many texts that is, and whether their reports are enough to answer it.

Tables that nobody fills from a text, because the program makes them or because they belong to a later check, are in the same file, each with its reason.
