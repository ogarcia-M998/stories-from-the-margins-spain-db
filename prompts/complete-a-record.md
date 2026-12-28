# Prompt: complete a record that is already here

*Addressed to the assistant.* A person, an event or a group is in the database, and something is missing or wrong.

**Only ever for the better.** Nothing you do may make what is here worse, smaller, less readable or distorted: add, correct with a reason, make clearer, and never delete, cut or blur. The whole rule is in [AGENTS.md](../AGENTS.md#the-first-rule-only-ever-for-the-better).

**Collect everything the first time.** The top priority is to gather the primary information broadly and in detail, in the report, so that nobody has to go back to the web page or the image when the database changes or grows. The whole rule is in [AGENTS.md](../AGENTS.md#the-third-rule-collect-everything-the-first-time).

**One pass over each text.** Whoever reads a text fills, in that same pass, every table and field that the text has something to say about, and takes it apart into who says what. For each question of [the list](../docs/READING_PASS.md#the-questions) the answer is written down in `pass.json`, also when it is "nothing here". Nobody should ever have to go back to the document to fill a table.

1. See everything we have: `python3 tools/find.py show P-…` (or `E-…`, `C-…`, `F-…`, `L-…`). Note which facts have a page and a quotation, which are marked `catalogue` or `deduced`, and what is absent.
   Which questions were ever asked of its documents: `v_reading_pass` in the database. `not_asked` means that nobody has said whether they looked. An empty table proves nothing there.
2. Go to its sources, with the shelfmark and the link that `show` prints. **Read the document again. Do not complete a record from its own summary**: if summary and document disagree, the document wins.
3. If the record rests on a study, a catalogue entry or a search summary (`method`), **look for the document first**. When you have read it, enter the claims again with the document as source: the old ones stay, and the nearer source is what the reader sees. If you cannot reach it, add which document it is in `primary_sources`.
4. Look for what is usually left out:
   - places: where they were born, lived, passed through, were held, died, and in which order. An event without a place, or whose place has no role. A decision (`place_role: decided`) that does not say where it had its effect: add `places_affected`. In the list that `show` prints, look for a place marked `unknown` or `no` where the life story says that something happened to them, and for a step of the life that has no row;
   - dates of facts, apart from the date of the paper;
   - work, wages, rents, debts, dowries, prices, houses;
   - parents, partners, children, godparents, masters, friends;
   - whether they sign, what they speak, how they dress, what they suffer;
   - who said each thing and in which act (`said_in`), who decided (`decided_by`), for whom a lawyer speaks (`on_behalf_of`), the questions put to witnesses (`modality: asked`), the evidence (`proof`), who set it going (`started_by`), what was at stake (`at_stake`);
   - punishments and endings told only in the description of the event;
   - the person's own words.

   When you have the document open again, do not fill only the hole you came for: make [the whole pass](../docs/READING_PASS.md) over it, take it apart, and write its `pass.json`. Then nobody has to open it a third time.
5. Look for the person in other sources: every spelling, the spouse, the town, the notary, the next generation.
6. Write a new folder in `contributions/` with its report. In the batch, name the existing record by its identifier wherever a key would go (this one is invented):

```json
{"subject":"P-0000000000a1","predicate":"was_in","value":"Zaragoza","presence":"arrived","date":"1625-01","source":"f1","page":"f. 14v","speaker":"self","modality":"alleged"}
```

   The new source goes in `sources`. A document that is already here goes there too, with its identifier and the shelfmark and title that `show` prints, and with the `method` by which **you** read it now: `"f1":{"id":"F-…","shelfmark":"…","type":"case_file","method":"image"}`. The checker says if they do not match.
7. If something in the record is **wrong**, do not enter the right thing beside it in silence. Add to `corrections`: `{"about":"H-…","what":"place","before":"…","after":"…","cause":"misreading","reason":"…"}`. `about` can also name an argument (`AG-…`) or a text that carries arguments (`AT-…`), with `what` as `gist_es`, `gist_en` and so on. Causes: `python3 tools/find.py codes correction_cause`. `before` is what the database says now, copied exactly. If you replace a summary or a life story, `after` is the whole new text, and every name, date, figure and doubt of the old one is still in it, or the reason says why it was false. If two sources disagree, nothing is wrong: enter the second claim, and both stay. When you have read the document behind an old claim, enter the new claim with a `key`, correct the `status` of the old one to `corrected`, and name that key in `reason`: the old claim stays, marked, and points to the one that takes its place. In a correction of `source`, `after` may be the local key of a source of your batch.
8. Two records that are one person: say it in `report.md`, under "Joining", with both identifiers, what agrees, what does not, and a probability. Below 95, enter `possibly_same`. From 80 to 94, if there is also something beyond the name and the title, propose a [joined life](recipes.md#one-life-from-several-records): the records stay apart, and a reader sees one route.
9. An empty field is a correct answer. Say what you looked for and could not find.

To choose what to complete: `python3 tools/find.py gaps`.
