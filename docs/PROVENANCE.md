# Where the data comes from: release 6.0.56

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 106,317 statements entered from a reading, 58% were read on an image of the document. Of all 132,924 statements, 62,742 are linked to words copied from a source, and for 29,076 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 132,924 |
| entered from a reading | 106,317 |
| worked out by the program from other fields | 26,302 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 54,500 | 51% |
| `ocr` | Read in text made by a machine (OCR) from print | 21,246 | 20% |
| `study` | Only a modern study or edition | 18,887 | 18% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 7% |
| `catalogue` | Only the archive's own description | 3,647 | 3% |
| `index` | Only an index | 1,052 | under 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `no_transcription_yet` | No transcription yet: only the page or image | 39,028 | 37% |
| `transcribed` | The words that support it are here and support it | 29,076 | 27% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 21,686 | 20% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 10,689 | 10% |
| `inferred` | Our deduction, marked as such | 3,675 | 3% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 2,163 | 2% |

2,765 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `no_transcription_yet` | `transcribed` | `passage_not_judged` | `described` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 18,729 | 20,107 | 13,121 | 52 | 1,431 | 1,060 |
| `ocr` | 10,457 | 6,986 | 2,980 | 259 | 549 | 15 |
| `study` | 2,607 | 421 | 4,795 | 9,882 | 1,135 | 47 |
| `blind_rereading` | 3,675 | 1,536 | 627 | 1 | 210 | 886 |
| `catalogue` | 2,806 | 20 | 100 | 439 | 129 | 153 |
| `index` | 706 | 6 | 62 | 56 | 220 | 2 |
| `search` | 41 | 0 | 1 | 0 | 1 | 0 |
| `htr` | 7 | 0 | 0 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 64,447 |
| nobody wrote down who says it | 41,870 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,901 | 31,362 | 47% |
| Everything else: books, articles, press and other archives | 1,287 | 22,984 | 8% |
| Archivo General de Simancas | 411 | 5,561 | 93% |
| Archivo Histórico Nacional | 393 | 14,187 | 91% |
| Real Chancillería de Valladolid | 315 | 8,966 | 80% |
| Archivo de la Corona de Aragón | 257 | 14,696 | 99% |
| Archivo General de Navarra | 173 | 1,289 | 0% |
| Archivo General de Indias | 149 | 3,149 | 96% |
| Provincial historical archives | 117 | 1,066 | 4% |
| Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi | 81 | 651 | 0% |
| Archives départementales, France | 54 | 587 | 84% |
| Diocesan archive of Palencia | 43 | 275 | 0% |
| Boletines Oficiales de provincia | 36 | 330 | 55% |
| Archivo Histórico de la Nobleza | 30 | 995 | 97% |
| Municipal archive of Errenteria | 23 | 219 | 97% |

## Kinds of source

| Kind | Sources |
|---|---|
| `gazette` | 1,932 |
| `case_file` | 1,122 |
| `register` | 850 |
| `royal_order` | 290 |
| `parish_entry` | 242 |
| `article` | 182 |
| `press` | 175 |
| `book` | 138 |
| `letter` | 126 |
| `catalogue` | 78 |
| `other` | 45 |
| `not_stated` | 36 |
| `early_print` | 35 |
| `database` | 15 |
| `own_report` | 4 |

4,660 of 5,270 have a link. 610 have only their reference. 898 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 11,513 |
| `unclear` | `edition_or_study` | 4,087 |
| `document` | `ocr` | 3,599 |
| `archive_staff` | `catalogue` | 323 |
| `unclear` | `ocr` | 230 |
| `document` | `edition_or_study` | 66 |
| `unclear` | `image` | 53 |
| `archive_staff` | `index` | 41 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 12,555 |
| `indirect` | 7,068 |
| `htr_ocr` | 3,858 |
| `reread` | 57 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 1,566 of 2,594 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

3,162 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 2,483 |
| `misreading` | 293 |
| `wrong_inference` | 160 |
| `entry` | 142 |
| `catalogue` | 40 |
| `already_published` | 27 |
| `identity` | 17 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 130,887 |
| `provisional` | 1,645 |
| `disputed` | 173 |
| `corrected` | 167 |
| `refuted` | 38 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
