# Extraction brief

1. Read [EXTRACTION_GUIDE.md](EXTRACTION_GUIDE.md) and [DECISION_RULES.md](DECISION_RULES.md) whole. Keep [batch-keys.md](batch-keys.md) and the codes at hand.
2. Read the files of your assignment whole. First those that correct (refutations, second readings), then the readings.
3. Extract everything: every person with a part, their kin, events, ties, money, places in their order, offences, endings, penalties and harms.
   Then go through the questions of [the one pass](../../docs/READING_PASS.md), one by one, with the text in front of you. Take the text apart (`sayings.json`) and write the answers (`pass.json`).
4. Before creating a person, look for them in `generated/marginalia.sqlite` (table `names`, field `search_key`). If the report says it is the same person, use the `P-` identifier.
5. One batch for each 60 persons at most, in `incoming/`. Check each one. Do not run `build.py` and do not touch `data/`.
6. Take 10 claims at random and compare them with the report. If a mistake repeats, go over the rest.
7. Say in 150 words what you entered, what you left out and why.
