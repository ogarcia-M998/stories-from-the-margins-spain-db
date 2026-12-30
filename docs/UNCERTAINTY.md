# How sure this is: release 6.0.100

*Made by `python3 tools/uncertainty.py` from the public database. Do not edit by hand. The same figures, and every case found, are in `releases/<release>/uncertainty.json`. [En español](UNCERTAINTY.es.md).*

**These figures describe the work, not the truth of the past.** A program can see that a claim has no words behind it, or that two dates clash. It cannot see that a page was misread. Only somebody who opens the document can.

## Four things that can be assured, and which ones are

| What | Where it stands |
|---|---|
| The data is well formed and holds together | **Checked** by programs at each release (`releases/<release>/tests.json`) |
| A claim can be followed to its source and its words | **In part.** All have a source or say that they are ours. 93% have words judged to say it |
| Like evidence is treated alike | **In part.** Rules refuse or warn. Two AI coders agreed on only 26% to 68% of the codes, before the guide was mended |
| The record says what the document says | **Not verified.** No person has compared it with the documents. What AI models found on reading again is below |

## What the claims rest on

The 170,979 claims that stand and were entered from a reading. 86% were read in the document itself, on its image or in machine text. 68% were read on the image and also have words judged to say it. Each claim has one answer to each of six questions. There is no single score, because a good reading of a doubtful statement and a doubtful reading of a good one are different things.

For one claim, person or event: `python3 tools/uncertainty.py show H-…`.

### How near the reader came to the document (`source_access`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| A model looked at the image of the page | `image` | 122,597 | 72% |
| Text that a machine recognised, with its errors | `machine_text` | 24,387 | 14% |
| A modern study or edition. The database does not tell them apart yet | `study` | 19,286 | 11% |
| The archive's own description | `catalogue` | 3,640 | 2% |
| An index | `index` | 1,064 | under 1% |
| What a search engine showed | `search` | 5 | under 1% |
| Not noted | `not_stated` | 0 | 0% |

### Whether the words are here (`transcription`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| Copied, and compared with a second reading | `copied_and_compared` | 192 | under 1% |
| Copied once | `copied` | 161,772 | 95% |
| Read twice according to the report, but the words are not here | `read_twice_not_copied` | 499 | under 1% |
| A quotation that our report does not show word for word | `quotation_not_confirmed` | 141 | under 1% |
| Not copied: go to the page | `not_copied` | 8,375 | 5% |

### Whether those words say it (`relation`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| Judged to say it, by a model or because the words of the claim stand in them | `supports` | 158,852 | 93% |
| They say otherwise | `contradicts` | 9 | under 1% |
| Linked, and nobody has judged it | `not_judged` | 3,103 | 2% |
| There are no words to judge | `no_words` | 9,015 | 5% |

### What kind of statement it is (`statement`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| The source, or an authority in it, states, rules or orders it | `stated` | 46,471 | 27% |
| Somebody alleges it, charges it or repeats it | `reported` | 53,697 | 31% |
| A modern author or cataloguer says it | `modern_author` | 11,319 | 7% |
| We deduce it | `our_inference` | 5,227 | 3% |
| It is disputed, doubted or denied | `contested` | 970 | under 1% |
| Nobody noted with what force it was said: the program took it as recorded | `force_not_noted` | 53,295 | 31% |

### Whether we know which person it is (`identity`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| One record, under the name the source gives | `one_record` | 124,480 | 73% |
| Somebody whose name the source does not give | `without_a_name` | 6,427 | 4% |
| We joined several records into one person | `joined_by_us` | 11,227 | 7% |
| Another record may be the same person, and it is not settled | `perhaps_also_another_record` | 15,791 | 9% |
| It is about an event or a collective | `not_a_person` | 13,054 | 8% |

### Where its place on the map comes from (`coordinates`)

| Answer | Code | Claims | Share |
|---|---|---|---|
| Compared with a gazetteer | `gazetteer` | 19,114 | 11% |
| From the memory of an AI model | `estimated` | 5,965 | 3% |
| It has no place | `no_place` | 145,900 | 85% |

## People, families, places and dates

- **People:** 33,121. For 6,573 nobody here has read the document: only a catalogue, an index or a study. 837 have no claim with words judged to support it. 1,130 are several records that we joined, and 2,681 may be the same as another record.
- **Names of groups:** of 23,076 times that somebody is given one, 1,677 are our deduction, 2,793 come from a modern author or cataloguer and 546 are contested.
- **Family ties:** 12,899 entered as written in a source and 1,281 proposed by us. For 6,238 the reader did not say which, and the program took them as written. The percentages on proposed ties are estimates that nobody has tested. They serve to order and to choose, and are not probabilities to calculate with.
- **Places:** 1,657 of 2,856 were compared with a gazetteer. The rest are where an AI model remembers them.

How exact the dates of the events are:

| Date | Events | Share |
|---|---|---|
| To the day | 6,104 | 58% |
| Within one year | 2,140 | 20% |
| Within ten years | 1,112 | 11% |
| Wider than ten years | 251 | 2% |
| Only before or after a date | 844 | 8% |
| No date | 0 | 0% |

Why one stop of a life is joined to the next. No line is the road that somebody took:

| Reason | Drawn on the map | Not drawn |
|---|---|---|
| A source tells the journey | 243 | 170 |
| The speaker gives the order of the places | 97 | 22 |
| We join the birthplace or home to the next stop | 976 | 123 |
| We join two stops because one date is earlier | 691 | 99 |
| Joined to a place that may not come first | 0 | 182 |
| The order is not known | 0 | 1,328 |

## Two readings compared

A second reading by an AI model finds mistakes. It does not prove that the rest is right, because two models can fail in the same way. Each row holds only for what it says, and not for the whole database.

| What was compared | Date | Without seeing the first | Against | Drawn | Read | Same | Less exact | Different |
|---|---|---|---|---|---|---|---|---|
| [Ages read by machine in notices of the Gaceta, 1870-1889, read again on the page image](../contributions/lecturas-gaceta-edades-01/report.md) | 2026-12-26 | yes | the image | 72 | 62 | 49 | 8 | 5 |
| [The other ages read by machine in notices of the Gaceta, 1870-1889, read again on the page image](../contributions/lecturas-gaceta-edades-02/report.md) | 2026-12-26 | yes | the image | 445 | 435 | 382 | 25 | 28 |
| [Name, date, sex and trade of people in notices of the Gaceta, 1873-1908, in two files that are not in the database](../contributions/lecturas-gaceta-comprobacion-01/report.md) | 2026-12-26 | no | the image | 62 | 62 | 62 | 0 | 0 |
| [Statements of the first version, compared with our own reading reports and not with the documents](PROVENANCE.md) | 2026-12-23 | no | our own report | 257 | 257 | 232 | 19 | 6 |

Besides, 24 copied passages were read a second time: 15 agree and 9 differ. To draw a new sample: `python3 tools/blind_sample.py`.

## Contradictions, and claims that say more than their evidence allows

A program goes over the whole database looking for them. **A case here is not an error: it is a reason to be careful.** 50 have been looked at one by one. To see the cases: `python3 tools/anomalies.py list <kind>`.

### Both things can hardly be true: 64

| What was looked for | Kind | Cases | Looked at |
|---|---|---|---|
| Somebody acts, testifies or is tried after their recorded death | `act_after_death` | 28 | 16 |
| Somebody acts before they were born | `act_before_birth` | 0 | 0 |
| One person appears over more than 95 years: perhaps two people joined | `life_too_long` | 3 | 0 |
| The ages given for one person cannot all be right | `ages_disagree` | 17 | 8 |
| A mother or father who was too young, too old or already dead when the child was born | `parent_out_of_age` | 0 | 0 |
| Two people are parent and child, and also siblings, a couple, or parent and child the other way round | `two_ties_at_once` | 2 | 1 |
| An answer, a cause or a continuation is dated the wrong way round | `effect_before_cause` | 3 | 1 |
| Somebody is in two places too far apart for the days between them (120 km a day, before 1850) | `far_apart_at_once` | 3 | 0 |
| Somebody is their own ancestor | `parentage_circle` | 0 | 0 |
| Acquitted and sentenced, or pardoned and executed, in the same case | `acquitted_and_punished` | 3 | 0 |
| Two records are proposed as perhaps one person, and their sex or years do not agree | `maybe_same_but_different` | 5 | 1 |

### The sources disagree, which is often history and not a fault: 215

| What was looked for | Kind | Cases | Looked at |
|---|---|---|---|
| Two fathers or two mothers, both written in a source | `two_parents_written` | 7 | 0 |
| Somebody gives a person or a collective the name of a group, and somebody else denies it | `name_given_and_denied` | 138 | 0 |
| The sources give more than one date, place or kind for an event | `event_versions_differ` | 70 | 0 |

### Something stands on less than it seems to: 2,959

| What was looked for | Kind | Cases | Looked at |
|---|---|---|---|
| We propose a parent for somebody, and a source writes a parent with another name: the proposal needs another look | `proposed_parent_beside_another` | 4 | 3 |
| A parent written in a source by first name alone, and our proposal of who it was, stand as two people: do not count them as two | `parent_entered_twice` | 21 | 20 |
| A figure of probability with no reason written beside it | `estimate_without_reasons` | 480 | 0 |
| A person has the name of a group only because we deduced it | `group_only_from_us` | 969 | 0 |
| An event is given as established, and nobody here has read its document: only a catalogue, an index or a study | `established_second_hand` | 910 | 0 |
| The death of a person is given, and the only ground is a charge, an order, a sentence, a rumour or a deduction | `death_not_stated` | 510 | 0 |
| A claim that rests only on what a search engine showed | `only_a_search_result` | 5 | 0 |
| A claim marked as supported by the words of its document, and those words are not marked as the document's | `words_not_of_the_document` | 60 | 0 |
| A quotation that our report shows under the reference of another document | `quotation_of_another_document` | 0 | 0 |

What came of the cases looked at:

| Result | Cases |
|---|---|
| probably explained | 31 |
| open | 7 |
| explained | 6 |
| the sources disagree | 6 |

Not looked for, and why:

- **Two trades at one time.** Many people had two trades, and papers name one or the other. A list would be nearly all noise.
- **An order given as carried out.** The database already keeps them apart (`reality` of an event, `state` of a penalty). Whether a reader confused them can only be seen in the document.
- **Two readings that agree and are both wrong.** No program can see it. Only the document shows it.

## How to use it in research

- Take each claim as a lead to its document, with the shelfmark in hand. Quote the document, not the database.
- Beside any count, say what it rests on. `python3 tools/uncertainty.py view` prints a view, `v_evidence_profile`, that lets you count again with only what was read on the image, or only what a source states.
- If a conclusion changes when our deductions are left out, it is our deduction and not a finding.
- It is not a sample of any population. See [where the data comes from](PROVENANCE.md) and [what is missing](BLANK_SPACES.md).
