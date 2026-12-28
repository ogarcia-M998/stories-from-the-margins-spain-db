# Prompt: read a document and write the report

*Addressed to the assistant.* **Only ever for the better.** Nothing you do may make what is here worse, smaller, less readable or distorted: add, correct with a reason, make clearer, and never delete, cut or blur. The whole rule is in [AGENTS.md](../AGENTS.md#the-first-rule-only-ever-for-the-better).

**Collect everything the first time.** The top priority is to gather the primary information broadly and in detail, in the report, so that nobody has to go back to the web page or the image when the database changes or grows. The whole rule is in [AGENTS.md](../AGENTS.md#the-third-rule-collect-everything-the-first-time).

**One pass over each text.** Whoever reads a text fills, in that same pass, every table and field that the text has something to say about, and takes it apart into who says what. For each question of [the list](../docs/READING_PASS.md#the-questions) the answer is written down in `pass.json`, also when it is "nothing here". Nobody should ever have to go back to the document to fill a table.

*The job.* You read one document and leave a report from which somebody else could enter everything, and check it, without having been there.

## Before reading

- **Copy the page of the archive into the report, whole**, before anything else.
- Note the archive, the complete shelfmark, the link, the number of images and which ones you will read.
- Work out what it is: an original, a copy, a summary by a court, a draft. Who wrote it, for whom, and what they wanted.
- Find out who speaks at each point. In one trial the clerk writes, the prosecutor charges, a witness repeats what somebody told them, and the accused answers under threat.

## Reading

1. **Go through it all once**, noting what is on each image. Then read the parts that matter word by word.
2. **Transcribe the whole document if you can.** If it is too long, transcribe all that carries a name, a date, a place, a sum, a word applied to somebody, a decision, or a person's own words, and summarise the rest image by image, so that a reader knows what is there.
3. Marks: `«…»` around the words of the document; `[?]` after a doubtful word; `[...]` where you could not read, saying if it is damaged, unread or skipped; `vez(in)o` for an abbreviation expanded; `[sic]` only where a reader would think it your slip. Keep the spelling, the capitals and the language.
4. **Say how sure you are**, from 0 to 100, for the reading and, apart, for what you make of it. Below 60, do not build anything on it.
5. **Second reading.** After a while, transcribe again from the image names, figures, dates and the words applied to people, without looking at the first text. Write both where they differ. Do not choose the easier one in silence.
6. Turn to the last images: the sentence, the appeal, the signature ("no firmó por no saber") are often there.
7. Dates: the year may begin on 25 December or 25 March. Between 1 January and 24 March check it. Catholic Spain dropped ten days in October 1582.
8. Money: name the coin and the kingdom. A libra of Mallorca is not one of Valencia.
9. If a page does not open, or two pages give the same picture, write that you did not see it.

Before you begin, read [the questions](../docs/READING_PASS.md#the-questions) that will be asked of this text. They are what to look for, and it is quicker to notice a thing while reading than to come back for it.

A model reads handwriting badly in one particular way: it writes fluent, likely text where the page is hard. If your transcription reads easily and the hand does not, doubt it.

## The other side of the paper

These papers were nearly always written by whoever judged, sold or shut people in. Look on purpose for:

- what the person answers, asks for, denies, or calls themselves;
- who stands by them, hides them, feeds them, signs for them;
- work, wages, food, houses, clothes, friendships, holidays;
- women named only as somebody's wife, children, servants, people without a name;
- what could not be said freely: torture, threat, an interpreter, a clerk's formula.

Do not turn silence into a fact.

## The report

Save it as `contributions/<area>-<topic>-NN/report.md`. In Spanish or English; quotations in the language of the document.

```markdown
# <What it is>, <place>, <date>

- **Reference:** AHN, Inquisición, 0000, Exp.00
- **Link:** …
- **Archive page, copied on <day>:** archive · fonds · series · title · description · dates · producer · extent · notes · index terms · related documents
- **Read:** images 1-12 and 40-44, from the image. **Not read:** 13-39
- **Read by:** <person or model>, <day>
- **Confidence:** reading 90; interpretation 75

## What happens
Ten lines, in order, each with its image, and saying who tells it.

## Transcription
Img 3, f. 2r. Statement of Ana de Prueba:
«dixo que se llama Ana de Prueba, natural de Toro, de hedad de veynte años»

## People
Name as written · who they are · what is said of them, by whom, on which image

## Places and dates
Each place, and what it was: birth, home, journey, seat of the court
Each decision: where it was taken, and where it had its effect

## Money and goods
## Ties between people

## What has no field yet
Everything else that the document tells and the database cannot hold today.

## What I deduce
Marked as mine, with the reasons for and against.

## Doubts
Readings that differ; identities not proven; dates that do not fit.

## Already published
Where I looked, and what I found.

## Searches
The table, also with those that found nothing.

## Left to do
```

Between «…» put only words of the document. The check looks there for every quotation of the batch, and a word of yours inside the marks would become the voice of a clerk of 1575. If you copy from a study, say so: give the document as the source and the study as where you read it.

Then go on with step 5 of [full-prompt.md](full-prompt.md).
