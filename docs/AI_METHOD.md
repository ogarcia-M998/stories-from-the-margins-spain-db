# How AI models read, enter and correct, and how to repeat it

This page is for whoever wants to repeat the work, measure it or doubt it. [En español](AI_METHOD.es.md).

**What can be repeated, and what cannot.** The same model with the same instructions and the same document will not give the same words twice. So this project does not ask you to trust the run. It keeps what the run left behind: the image that was read, the words copied, the statement made, who says it, and every later correction. Anybody can go back to the page and compare. The part done by programs (checks, identifiers, joining, counting, export) does give the same result each time: see [BUILDING_A_RELEASE.md](BUILDING_A_RELEASE.md).

## Who did what

| Part | Done by |
|---|---|
| What to study, the framework, the rules, the naming of people in full, what is published | The owner of the project |
| Finding, reading, copying, entering, summarising, translating titles, looking for duplicates | AI models: Claude, by Anthropic |
| Reviews of the design | AI models that had not made what they reviewed |
| Checking the form of each batch, giving identifiers, working out dates, stops and counts | Programs, in `pipeline/` and `tools/` |
| Comparing the data with the documents as a whole | **Nobody yet** |

**Which model.** At release 6.0.44, 142 of the 365 batches name `claude-opus-5-6`. 220 say only "Claude (Anthropic), as of December 2026", and 3 name none. For those the exact model is not on record, and we do not guess it. New batches are asked to say it in `model`. No batch records the temperature or a seed: the tools in use do not show them.

## The instructions that were used

- **Now:** [prompts/full-prompt.md](../prompts/full-prompt.md) from beginning to end, with [EXTRACTION_GUIDE.md](EXTRACTION_GUIDE.md), [DECISION_RULES.md](DECISION_RULES.md) and [recipes.md](../prompts/recipes.md). Every contribution since release 6.0.5 was made with the text of its day. `git log -p prompts docs/EXTRACTION_GUIDE.md` shows how it changed.
- **Before publication** (the first 220 batches): the short briefs in `pipeline/schema/EXTRACTION_BRIEF.md` and `ENRICHMENT_BRIEF.md`, with earlier versions of the same guide. The words of each single request of those days are not published, and part of the reading reports is not at hand.

## Reading a document

1. **Find it.** The model searches the catalogue and notes the words searched, the series and the dates. What only a search engine shows is a lead, not data.
2. **Open it.** The image of the page, at a size at which the writing can be read. If there is none, a full edition. If there is none either, the catalogue or a study, and the way of reading says so (`method`).
3. **Copy it**, image by image, before entering anything. A doubtful word is marked `[?]`. What was not read is said.
4. **Write the report**: the archive's page, the transcription, everybody and everything named, the places, and what has no field.
5. **Enter it** from the report. Every statement has its source, its page or image, and who says it. A charge is entered as a charge.
6. **Check it** with `tools/check_batch.py`, which refuses or warns of dozens of kinds of mistake: a quotation that the report does not show, a presence after a death, a name that rests only on a surname, a sentence entered as a name.
7. **Compare** a sample with the report again, and go over the whole batch if a fault repeats.

Automatic reading of handwriting (HTR) is used to find pages. Text recognised by a machine from print (OCR) is a source for the gazette, and says so.

## Correcting

Nothing is changed in silence.

| What is found | What is done | Where it stays |
|---|---|---|
| A wrong field | A correction with the value before, the value after, the cause and the reason | Table `corrections` |
| A nearer source | The new claim stands. The old one is marked `corrected` and points to it | `claims.status`, `claim_links` |
| Two records of one person | Joined only at 95 of 100 or more, with support beyond the name | `redirects` |
| Probably one person, from 80 to 94 | They stay apart, with a shared life | `lives`, `life_persons` |
| A statement proved false | Marked `refuted`, with the reason. It is not deleted | `claims.status` |
| Something entered by mistake | Withdrawn, with the reason, in the working files | It leaves the next release |
| Two readings of one passage | Both stay, with the words in which they differ | `passage_checks` |

`tools/no_worse.py` then compares the new state with the one before. A loss without a written reason stops the release. The reason is that of the correction of that same value, or one written by hand in `releases/reasons.json`. `releases/<release>/losses.json` lists every value that became shorter or empty, with its reason. In 6.0.77 and 6.0.78 the release was let through with its losses explained only in general in the pull request. They were gone over one by one afterwards: four facts had been lost by mistake, and they come back in 6.0.79.

`python3 tools/anomalies.py` then goes over the whole database and lists what cannot be true together, where the sources disagree, and where a claim says more than its evidence. When a case has been looked at, the result goes in `tools/anomalies_reviewed.json`, and the case stays in the list with it.

## To repeat one reading

1. Choose a source that has an image: `python3 tools/find.py source "…"`.
2. Open its link **without looking at what we have on it**. Give a model, or a person, [read-a-document.md](../prompts/read-a-document.md) and the image.
3. Enter the result in a new folder of `contributions/`, following [recipes.md](../prompts/recipes.md), and check it.
4. Compare it with ours: `python3 tools/find.py show F-…`. Count apart the words read otherwise, the people missed, the statements that say more than the document, and the codes chosen otherwise.
5. Send the differences as a pull request, with `corrections` or a second reading in `checks` (`"blind": true` if you did not see ours). A result in which we were wrong is as useful as one in which we were right.

Write down the model with its full name, the date, the instructions with their commit, the size of the images, and whether the reader had seen our text. With that, somebody else can judge your comparison too.

**To read many again at random:** `python3 tools/blind_sample.py draw` writes a list that does not show what we have, and `compare` compares when it is filled in. The result goes in `tools/comparisons.json`. Call it a comparison of two readings, and never a verification.

## How good it is

What has been measured, and what has not, is in [PROVENANCE.md](PROVENANCE.md#what-has-been-checked-and-by-whom). In short: a check on the first version, against our reports and not the manuscripts, found 2% of errors and 7% of inaccuracies. Two AI coders agreed on 26% to 68% of the codes before the guide was mended. **The rate of error against the documents has never been measured.** The best next step is a sample drawn at random and read by a person who knows the hands of the time.

## Known weaknesses of this way of working

- A model reads fluently what is not there. An old hand, a rare surname or a damaged edge are where it fails, and it does not always know it.
- Two models of the same family can make the same mistake, so their agreement proves less than that of two people.
- A model tends to complete a pattern: a relative, a place, a motive. That is why a deduction must say it is one (`inferred`, `deduced`, `assumed`).
- Our summaries are our words. For what the document says, read the passages.
- What is online and easy to find is read first. See [BLANK_SPACES.md](BLANK_SPACES.md).
