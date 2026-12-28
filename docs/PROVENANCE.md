# Where the data comes from: release 6.0.79

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 118,319 statements entered from a reading, 59% were read on an image of the document. Of all 147,081 statements, 120,542 are linked to words copied from a source, and for 85,304 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 147,081 |
| entered from a reading | 118,319 |
| worked out by the program from other fields | 28,457 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 62,722 | 53% |
| `ocr` | Read in text made by a machine (OCR) from print | 24,582 | 21% |
| `study` | Only a modern study or edition | 19,312 | 16% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 6% |
| `catalogue` | Only the archive's own description | 3,654 | 3% |
| `index` | Only an index | 1,064 | under 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `transcribed` | The words that support it are here and support it | 85,304 | 72% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 20,204 | 17% |
| `no_transcription_yet` | No transcription yet: only the page or image | 5,920 | 5% |
| `inferred` | Our deduction, marked as such | 4,644 | 4% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 2,074 | 2% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 173 | under 1% |

1,953 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `transcribed` | `described` | `no_transcription_yet` | `inferred` | `passage_not_judged` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 57,221 | 457 | 1,897 | 2,134 | 949 | 64 |
| `ocr` | 20,643 | 1,243 | 1,694 | 654 | 341 | 7 |
| `study` | 1,086 | 15,201 | 1,099 | 1,207 | 689 | 30 |
| `blind_rereading` | 6,202 | 41 | 358 | 233 | 49 | 52 |
| `catalogue` | 141 | 2,895 | 441 | 132 | 25 | 20 |
| `index` | 6 | 367 | 388 | 283 | 20 | 0 |
| `search` | 0 | 0 | 41 | 1 | 1 | 0 |
| `htr` | 5 | 0 | 2 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 76,007 |
| nobody wrote down who says it | 42,312 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,959 | 37,851 | 56% |
| Everything else: books, articles, press and other archives | 1,433 | 26,999 | 8% |
| Archivo General de Simancas | 416 | 5,806 | 92% |
| Archivo Histórico Nacional | 398 | 14,736 | 92% |
| Real Chancillería de Valladolid | 335 | 9,555 | 81% |
| Archivo de la Corona de Aragón | 260 | 14,730 | 99% |
| Archivo General de Navarra | 176 | 1,321 | 0% |
| Archivo General de Indias | 149 | 3,150 | 96% |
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
| `case_file` | 1,160 |
| `register` | 861 |
| `royal_order` | 319 |
| `parish_entry` | 246 |
| `article` | 203 |
| `press` | 190 |
| `letter` | 149 |
| `book` | 149 |
| `catalogue` | 79 |
| `other` | 61 |
| `early_print` | 49 |
| `not_stated` | 36 |
| `database` | 15 |
| `own_report` | 4 |

5,030 of 5,520 have a link. 490 have only their reference. 944 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 24,033 |
| `document` | `ocr` | 9,423 |
| `unclear` | `edition_or_study` | 4,583 |
| `archive_staff` | `catalogue` | 1,274 |
| `scholar` | `edition_or_study` | 1,165 |
| `unclear` | `ocr` | 904 |
| `document` | `edition_or_study` | 341 |
| `archive_staff` | `index` | 197 |
| `scholar` | `ocr` | 107 |
| `unclear` | `image` | 53 |
| `archive_staff` | `image` | 2 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 14,386 |
| `indirect` | 7,187 |
| `htr_ocr` | 4,407 |
| `reread` | 51 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 1,635 of 2,814 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

6,637 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 3,460 |
| `wrong_inference` | 2,414 |
| `misreading` | 511 |
| `entry` | 165 |
| `catalogue` | 42 |
| `already_published` | 27 |
| `identity` | 18 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 144,898 |
| `provisional` | 1,641 |
| `corrected` | 283 |
| `disputed` | 179 |
| `refuted` | 66 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
