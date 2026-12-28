# Releases

What each release says of itself, for programs and for people. How they are made and checked: [docs/BUILDING_A_RELEASE.md](../docs/BUILDING_A_RELEASE.md).

- `releases.json`: every release since the first, with date, commit, checksum of the SQLite file, rows of each table and changes of schema.
- `<release>/manifest.json`: what the release holds, with the checksum of every file. From 6.0.44 on.
- `<release>/tests.json`: the result of every check. For releases before 6.0.44, `rerun` says that the tests were run again later, on the saved copy.
- `<release>/losses.json`: every value that became shorter or empty, with the reason. From 6.0.77 on. `tests.json` cannot say `all_pass` if one has no reason. In 6.0.77 and 6.0.78 it said so without looking at this: `losses.json` was added later there, and the reasons say what had been lost by mistake.
- `reasons.json`: the reasons written by hand, for what no correction explains by itself.
- `<release>/provenance.json`: how everything was read, and who checked it. From 6.0.44 on.
- `schema.json`: tables, columns, views and codes of the last release. `schema-before-publication.json`: how they changed before the first one.
