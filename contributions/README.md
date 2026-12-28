# Contributions

New material waits here, one folder for each piece of work, until it is checked and loaded.

```text
contributions/
  <area>-<topic>-NN/
    report.md      what was read, with the transcription between «…»
    <area>-<topic>-NN.json   the same, entered field by field
    places.json    only if there are places that the database does not know
    arguments.json only if the work records arguments: docs/ARGUMENTS.md, checked with tools/check_arguments.py
    works.json     only if the work records literary works: docs/WORKS.md, checked with tools/check_works.py
    sayings.json   every new text, taken apart into who says what: docs/SAYINGS.md, checked with tools/check_sayings.py
    pass.json      for each text, an answer to every question of the one pass: docs/READING_PASS.md, checked with tools/check_pass.py
    lives.json     only if several people of the database are probably one (see prompts/recipes.md)
```

1. Follow [prompts/full-prompt.md](../prompts/full-prompt.md).
2. Run `python3 tools/check_batch.py contributions/<area>-<topic>-NN`. It must show 0 errors, also about the one pass: for documents and works that are new, folders made from 29 December 2026 on have to answer every question and take apart every passage. Claims about groups, kinship, justice, property and places must show the words they rest on: see [Show the words](../prompts/full-prompt.md#6-enter).
3. If you changed anything that was already here, run `git fetch origin main` and `python3 tools/no_worse.py`. It must report 0 losses.
4. Open a pull request with the folder, or attach it to an issue.

In the batch, `reports` holds the path inside this folder: `["<area>-<topic>-NN/report.md"]`. The folder, the file and the key `batch` have the same name.

**What happens then.** Somebody compares the batch with the document. If it holds, it is loaded into the working files, which give a permanent identifier to each person, event and claim, and it appears in the next release. The folder stays here, and [LOADED.md](LOADED.md) says since which release it is in. Your name stays on it in `created_by`; use a pseudonym if you prefer. What you add is published under the [licence](../LICENSE) of the project. Do not include images of documents: link to them.

[example-area/](example-area/) is a small complete example. Its people and its document are invented, and it is never loaded.
