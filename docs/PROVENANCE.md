# Where the data comes from: release 6.0.85

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 122,433 statements entered from a reading, 60% were read on an image of the document. Of all 152,098 statements, 125,195 are linked to words copied from a source, and for 89,464 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 152,098 |
| entered from a reading | 122,433 |
| worked out by the program from other fields | 29,360 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 66,825 | 55% |
| `ocr` | Read in text made by a machine (OCR) from print | 24,587 | 20% |
| `study` | Only a modern study or edition | 19,314 | 16% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,936 | 6% |
| `catalogue` | Only the archive's own description | 3,657 | 3% |
| `index` | Only an index | 1,064 | under 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `transcribed` | The words that support it are here and support it | 89,464 | 73% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 20,575 | 17% |
| `no_transcription_yet` | No transcription yet: only the page or image | 5,397 | 4% |
| `inferred` | Our deduction, marked as such | 4,685 | 4% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 2,168 | 2% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 144 | under 1% |

1,949 quotations are listed in `unverified_quotes`, each with the reason.

### Statements left without words, and why

The search for pages stopped on 28 December 2026. Of the statements entered from a reading, these were still without words that support them (`support_gaps`). Only `page_says_otherwise` was read line by line. A program sorted the rest from our reports, checked on samples. A statement that is not in this list is not thereby supported.

| Code in `support_gaps` | Meaning | Statements |
|---|---|---|
| `words_fall_short` | We hold words of the source, and they do not say it, or not all of it | 3,640 |
| `own_deduction` | No document says it. We deduce it | 3,611 |
| `not_checked` | Nobody has compared it with the words again. It is still to be checked | 1,460 |
| `no_copy` | We have no link to a copy, or the site does not let our programs open it | 1,092 |
| `page_says_otherwise` | The page says something else. The statement may be wrong | 40 |

### Both together

| Read | `transcribed` | `described` | `no_transcription_yet` | `inferred` | `passage_not_judged` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 60,673 | 459 | 1,870 | 2,174 | 1,597 | 52 |
| `ocr` | 21,054 | 1,275 | 1,436 | 655 | 164 | 3 |
| `study` | 1,323 | 15,350 | 1,051 | 1,207 | 353 | 30 |
| `blind_rereading` | 6,239 | 41 | 343 | 233 | 35 | 45 |
| `catalogue` | 164 | 2,959 | 381 | 132 | 7 | 14 |
| `index` | 6 | 491 | 273 | 283 | 11 | 0 |
| `search` | 0 | 0 | 41 | 1 | 1 | 0 |
| `htr` | 5 | 0 | 2 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 79,792 |
| nobody wrote down who says it | 42,641 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,959 | 37,855 | 56% |
| Everything else: books, articles, press and other archives | 1,434 | 27,046 | 8% |
| Archivo General de Simancas | 416 | 5,810 | 92% |
| Archivo Histórico Nacional | 406 | 18,785 | 94% |
| Real Chancillería de Valladolid | 335 | 9,559 | 81% |
| Archivo de la Corona de Aragón | 260 | 14,732 | 99% |
| Archivo General de Navarra | 176 | 1,321 | 0% |
| Archivo General de Indias | 149 | 3,154 | 96% |
| Provincial historical archives | 117 | 1,066 | 4% |
| Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi | 81 | 651 | 0% |
| Archives départementales, France | 54 | 587 | 84% |
| Boletines Oficiales de provincia | 44 | 349 | 58% |
| Diocesan archive of Palencia | 43 | 275 | 0% |
| Archivo Histórico de la Nobleza | 32 | 1,024 | 97% |
| Municipal archive of Errenteria | 23 | 219 | 97% |

## Kinds of source

| Kind | Sources |
|---|---|
| `gazette` | 1,999 |
| `case_file` | 1,168 |
| `register` | 865 |
| `royal_order` | 319 |
| `parish_entry` | 252 |
| `article` | 203 |
| `press` | 190 |
| `letter` | 149 |
| `book` | 149 |
| `catalogue` | 79 |
| `other` | 61 |
| `early_print` | 49 |
| `not_stated` | 27 |
| `database` | 15 |
| `own_report` | 4 |

5,077 of 5,529 have a link. 452 have only their reference. 963 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 25,125 |
| `document` | `ocr` | 9,558 |
| `unclear` | `edition_or_study` | 4,583 |
| `archive_staff` | `catalogue` | 1,300 |
| `scholar` | `edition_or_study` | 1,288 |
| `unclear` | `ocr` | 904 |
| `document` | `edition_or_study` | 483 |
| `archive_staff` | `index` | 231 |
| `scholar` | `ocr` | 119 |
| `unclear` | `image` | 53 |
| `archive_staff` | `image` | 2 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 14,855 |
| `indirect` | 7,184 |
| `htr_ocr` | 4,407 |
| `reread` | 51 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 1,635 of 2,814 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

7,034 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 3,654 |
| `wrong_inference` | 2,616 |
| `misreading` | 512 |
| `entry` | 165 |
| `catalogue` | 42 |
| `already_published` | 27 |
| `identity` | 18 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 149,905 |
| `provisional` | 1,646 |
| `corrected` | 283 |
| `disputed` | 179 |
| `refuted` | 71 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 35 searches, and only 12 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
