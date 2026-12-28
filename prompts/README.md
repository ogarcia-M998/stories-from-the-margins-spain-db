# Prompts for adding to the database

Three rules stand above all of them, and are in [AGENTS.md](../AGENTS.md): **only ever for the better** (nothing here may be made worse, smaller, less readable or distorted), **go to the document** (reading primary sources comes before what others say about them), and **collect everything the first time** (the top priority: the primary information, broadly and in detail, so that nobody has to go back to the web record when the database changes or grows; and every table that the text can fill, [in one pass](../docs/READING_PASS.md)).

These are complete instructions for an AI model, or for a person, to find new material and enter it. They can be pasted into any assistant that can read files. An agent that opens this repository finds them through [AGENTS.md](../AGENTS.md).

| You want to… | Use |
|---|---|
| Do the whole job, from an idea to a checked file | [full-prompt.md](full-prompt.md) |
| Know what to look for, in which archives and with which words | [find-sources.md](find-sources.md) |
| Read and copy a document, and write the report on it | [read-a-document.md](read-a-document.md) |
| Enter an event, a person, a group, a place, a journey, a tie, a sum… | [recipes.md](recipes.md) |
| Record the reasons that a document gives for or against a group, and who answers them | [How arguments are recorded](../docs/ARGUMENTS.md) |
| Record a novel, a tale, a play or a song that speaks of a group, with its characters | [How literary works are recorded](../docs/WORKS.md) |
| Break a text down into who says what, and whether they affirm it, deny it or order it | [How to record who says what](../docs/SAYINGS.md) |
| Know everything that has to be considered in each text, and record that you did | [One pass over each text](../docs/READING_PASS.md) |
| Fill the gaps of a record that is already here | [complete-a-record.md](complete-a-record.md) |
| Check what somebody else entered | [check-the-work.md](check-the-work.md) |

The rules behind them:

- [Extraction guide](../docs/EXTRACTION_GUIDE.md): how each thing is written, with a complete example.
- [Decision rules](../docs/DECISION_RULES.md): what to do when two ways seem right.
- [Batch keys](../docs/batch-keys.md): every key that may be written, and which are required.
- [Data dictionary](../docs/data-dictionary.md#codes): every code and its meaning.
- [Schema](../docs/SCHEMA.md): how the database is built, and why.

## How to start

Give your assistant this repository and one of these requests. Change the part in brackets.

> Read AGENTS.md and prompts/full-prompt.md. Then find and enter new material about [the people called agotes in the valley of Baztán, 1550 to 1650]. Stop after [three] documents and show me the result of the check.

> Read AGENTS.md and prompts/full-prompt.md. Here is a transcription of [a document, with its shelfmark]. Enter everything it says.

> Read AGENTS.md and prompts/complete-a-record.md. Complete the record [P-17cbc5f29c03].

An assistant without internet can still do everything except look for sources. An assistant that cannot run programs can write the file; somebody else must then run the check.
