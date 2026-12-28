# Where the data comes from: release 6.0.76

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 118,190 statements entered from a reading, 59% were read on an image of the document. Of all 146,880 statements, 106,556 are linked to words copied from a source, and for 70,464 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 146,880 |
| entered from a reading | 118,190 |
| worked out by the program from other fields | 28,385 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 62,656 | 53% |
| `ocr` | Read in text made by a machine (OCR) from print | 24,581 | 21% |
| `study` | Only a modern study or edition | 19,257 | 16% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 6% |
| `catalogue` | Only the archive's own description | 3,647 | 3% |
| `index` | Only an index | 1,064 | under 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `transcribed` | The words that support it are here and support it | 70,464 | 60% |
| `no_transcription_yet` | No transcription yet: only the page or image | 18,174 | 15% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 16,285 | 14% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 6,876 | 6% |
| `inferred` | Our deduction, marked as such | 4,636 | 4% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 1,755 | 1% |

2,364 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `transcribed` | `no_transcription_yet` | `described` | `passage_not_judged` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 46,402 | 10,125 | 369 | 2,795 | 2,128 | 837 |
| `ocr` | 19,732 | 2,225 | 1,088 | 872 | 654 | 10 |
| `study` | 807 | 2,311 | 12,228 | 2,659 | 1,205 | 47 |
| `blind_rereading` | 3,442 | 2,069 | 39 | 409 | 233 | 743 |
| `catalogue` | 75 | 742 | 2,504 | 78 | 132 | 116 |
| `index` | 6 | 654 | 57 | 62 | 283 | 2 |
| `search` | 0 | 41 | 0 | 1 | 1 | 0 |
| `htr` | 0 | 7 | 0 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 75,872 |
| nobody wrote down who says it | 42,318 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,959 | 37,851 | 56% |
| Everything else: books, articles, press and other archives | 1,430 | 26,937 | 8% |
| Archivo General de Simancas | 415 | 5,774 | 92% |
| Archivo Histórico Nacional | 398 | 14,719 | 92% |
| Real Chancillería de Valladolid | 327 | 9,541 | 81% |
| Archivo de la Corona de Aragón | 260 | 14,730 | 99% |
| Archivo General de Navarra | 176 | 1,318 | 0% |
| Archivo General de Indias | 149 | 3,149 | 96% |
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
| `case_file` | 1,154 |
| `register` | 861 |
| `royal_order` | 319 |
| `parish_entry` | 246 |
| `article` | 201 |
| `press` | 190 |
| `book` | 148 |
| `letter` | 146 |
| `catalogue` | 78 |
| `other` | 62 |
| `early_print` | 49 |
| `not_stated` | 36 |
| `database` | 15 |
| `own_report` | 4 |

4,898 of 5,508 have a link. 610 have only their reference. 940 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 19,199 |
| `document` | `ocr` | 9,335 |
| `unclear` | `edition_or_study` | 4,571 |
| `archive_staff` | `catalogue` | 1,119 |
| `unclear` | `ocr` | 904 |
| `scholar` | `edition_or_study` | 251 |
| `document` | `edition_or_study` | 199 |
| `unclear` | `image` | 53 |
| `scholar` | `ocr` | 49 |
| `archive_staff` | `index` | 41 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 14,377 |
| `indirect` | 7,176 |
| `htr_ocr` | 4,407 |
| `reread` | 51 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 1,635 of 2,808 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

5,367 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 3,095 |
| `wrong_inference` | 1,559 |
| `misreading` | 462 |
| `entry` | 165 |
| `catalogue` | 42 |
| `already_published` | 27 |
| `identity` | 17 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 144,731 |
| `provisional` | 1,641 |
| `corrected` | 283 |
| `disputed` | 173 |
| `refuted` | 38 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
