# How to read a silence

*Español: [SILENCES.es.md](SILENCES.es.md)*

An empty field says one thing only: **nobody wrote the answer down here**. It does not say that the document is silent, and even less that the thing did not happen. This page tells the kinds of silence apart, and says where each one is kept. For whole areas and groups that are missing, see [BLANK_SPACES.md](BLANK_SPACES.md).

## Nine things that look alike

| What happened | An example | Where it is kept |
|---|---|---|
| **1. Somebody denies it** | Cayetano Días, in Castellón in 1739, says that he and his family are called gitanos "impropiamente" (wrongly) | A claim of its own, with `stance: denies` and its speaker. This is not a silence: it is a statement |
| **2. The document says that it does not know** | "Se ignora su vecindad" (it is not known where he is a vecino), in a wanted notice | A claim with the words of the document. **It is not a denial**: the judge does not say that the man had no home, only that the court did not know of one |
| **3. The document does not say** (*no consta*) | A sentence that gives no reason | `readings.not_found`, beginning with `no consta:`. For the reasons of a decision read whole, `reasons: none_given` |
| **4. The document names another text and does not copy it** | "Seen the report of the corregidor", and the report is not there | `readings.not_found`, beginning with `se menciona y no se copia:`. It is a trail to follow, so say where that text could be |
| **5. It was written and crossed out** | Words struck through in a register or a draft | A passage with `position: crossed_out`. Somebody wrote it and somebody took it back. Do not leave it out, and do not mix it with the text that stands |
| **6. The edition takes it out** | A collection of laws that prints what a law orders and leaves out its motives | `reasons: left_out_by_edition`, and the edition by its name. Never `none_given` |
| **7. We did not copy it** | `[...]` in a transcription | `transcription_rules`: `gap_skipped` if we chose to, `gap_unread` if we could not read it, `gap_damaged` if the paper is broken |
| **8. We did not read it** | Images 13 to 39 of a lawsuit | `readings.images_not_read` |
| **9. We did not look, or we looked and found nothing** | A search for a word in a catalogue | `searches`, with its limits, how what was looked at was chosen (`chosen_by`), and how many units were read out of how many. If there is no row, nobody noted a search |

Only 1 to 6 are about the document. 7 to 9 are about us.

## Before you write "the document does not say"

1. **Was it read whole?** Look in `readings` at `images_read` and `images_not_read`. If there is no row for the source, we do not know how much was read.
2. **Was it read in the document, or in an edition or a study?** See `method` on the claim and `read_from` on the passage. An editor may have cut.
3. **Is there a gap in the transcription?** Look for `[...]` and for `transcription_rules`.
4. **Did anybody ask?** A person answers what is asked. If the question is known, it is a claim with `modality: asked`, and `claim_links` joins each answer to it with `answers`. What somebody says without being asked can be seen only when the question is there.

```sql
-- What was asked, and what each person answered
SELECT q.value AS question, p.label AS who, a.predicate, a.value AS answer
FROM claim_links l
JOIN claims q ON q.id = l.other_id
JOIN claims a ON a.id = l.claim_id
LEFT JOIN persons p ON p.id = a.subject
WHERE l.relation = 'answers';

-- What was read of a document, and what was looked for in it
SELECT s.shelfmark, r.images_read, r.images_not_read, r.not_found
FROM readings r JOIN sources s ON s.id = r.source_id
WHERE r.not_found IS NOT NULL;
```

## What this does not cover yet

- `readings` and `source_remarks` are published from the first release after 6.0.52. Before, they were only in the working files.
- `not_found` is filled in about 1 of every 100 readings, and those written before 26 December 2026 do not use the two beginnings. An empty `not_found` means that nobody noted it.
- No passage is marked as crossed out yet. Another project of the same owner reports one case, in the Archive of the Crown of Aragon, Cancillería, register 3974, page 80. Our transcription does not note it, and we have not looked at the image again.
- How much of a document was copied goes in `readings.copied` (`whole`, `extract`, `summary`, `nothing`), and what is missing in `not_copied`. Both fields date from 26 December 2026. In earlier readings they are empty, which means that nobody noted it.
