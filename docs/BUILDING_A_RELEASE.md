# How a release is built, and how to repeat it

## What you can repeat today

| Step | Can anybody repeat it? | With what |
|---|---|---|
| Check that a copy is whole | Yes | `python3 tools/verify_release.py` |
| Make the SQLite file and the dictionary again from `data/tables/` | Yes, and it compares the result | `python3 tools/verify_release.py --full` |
| Make the provenance report again | Yes | `python3 tools/provenance.py` |
| Make the report on uncertainty again | Yes, and it compares the result | `python3 tools/uncertainty.py check` |
| Draw the diagram of every table and join again | Yes, and it compares the result | `python3 tools/diagram.py check` |
| Test the program that builds the database | Yes | `python3 pipeline/tests/run.py` |
| Go from a contribution to a public copy, twice, and compare the bytes | Yes, with a batch that stands alone | `python3 pipeline/tools/demo.py` |
| Check every contribution | Yes | `python3 tools/check_batch.py contributions/<folder>` |
| Build the **whole** database from its working files | **Not yet** | The program is in `pipeline/`. The working files are not public |

**The limit, plainly.** The database is built from one file for each piece of reading (`data/batches/`), the decisions that join or refute records, the ledger of identifiers and the copied passages. The contributions of this repository are the public part of those files, from release 6.0.5 on. The batches of the first releases, the decisions and the ledger are not published: they hold our working notes, and long passages of modern editions that belong to somebody else. Until a cleaned copy is published, an outsider can repeat every step after the build, and can test the build, but cannot run it on all the data.

Everything needs only Python 3.9 or later, with its standard library. Nothing uses the network.

## The parts

- `pipeline/tools/schema_def.py`: the tables, columns and views.
- `pipeline/tools/vocabulary.py`: the codes. `pipeline/schema/groups.json`: the groups.
- `pipeline/tools/validate.py`: what is refused and what is warned about.
- `pipeline/tools/build.py`: makes the whole database again, from nothing, each time. If anything is wrong it stops and changes nothing. The order of the files never changes the result.
- `pipeline/tools/export_public.py`: writes the public copy. The list `PUBLIC` at the top of the file says exactly which tables and columns leave.
- `pipeline/tools/release_files.py`: writes the manifest, the results of the checks and the provenance report.
- `pipeline/tests/`: what must stay true. It uses invented people.

The same folder is the program that makes the releases, copied without changes.

## The steps, in order

1. **Collect.** The pull requests with new contributions are merged. Each has passed `check_batch.py` with 0 errors.
2. **Look for what is already here.** Same shelfmark, same names, same events. A joined record keeps the identifier that was public first.
3. **Load.** The batches go to `incoming/`, their places to the list of places, their corrections to the records they correct, each with the value before and the reason.
4. **Build.** `python3 tools/build.py --incorporate`. Each new person, event, source and claim gets a permanent identifier.
5. **Build again** with `python3 tools/build.py`, from the files alone. The release is made from this build.
6. **Compare with the release before.** No identifier may vanish and no field may be emptied without a correction that says why.
7. **Test** the program.
8. **Export.** `python3 tools/export_public.py <new folder>`. The SQLite file is compressed with `python3 tools/packed.py pack <file>`, with fixed settings and without name or date, so that the same data gives the same bytes. Releases up to 6.0.89 used `gzip -9n`. Another version of the xz library may give other bytes; `sqlite_sha256` in the manifest is the checksum of what is inside.
9. **Build and export a second time**, and compare the checksum. The manifest says whether it was the same (`built_twice_with_the_same_bytes`).
10. **Fill the repository**, check every link between documents, look for private data, and run `no_worse.py` against `origin/main` (a value that became shorter or empty without a written reason stops the release) and `check_batch.py` on every contribution.
11. **Write** the manifest, the provenance report, the history of the schema, the diagram (`python3 tools/diagram.py`) and the results of the checks.
12. **Publish** by a pull request, and check a fresh copy of the repository.

Other versions of SQLite may write the same content with other bytes. The manifest says which version was used, and `verify_release.py --full` compares the content as well as the bytes.

## What a release says of itself

| File | What it holds |
|---|---|
| [data/manifest.json](../data/manifest.json) | Release, schema, date, checksum of every file of `data/`, rows of each table and how many are new, contributions added, changes of schema, versions of Python and SQLite, licence, warnings |
| `releases/<release>/manifest.json` | The same, kept for each release |
| `releases/<release>/tests.json` | The result of every check |
| `releases/<release>/provenance.json` | The figures of [PROVENANCE.md](PROVENANCE.md) |
| `releases/<release>/uncertainty.json` | The figures of [UNCERTAINTY.md](UNCERTAINTY.md), from release 6.0.49 on, and every contradiction found |
| [releases/releases.json](../releases/releases.json) | All releases since the first, with commit, checksum, rows and changes of schema |

A release cannot name its own commit, because the commit is made after it. The next release writes it in `releases.json`.

**Releases before 6.0.44** had no manifest, and the results of their checks were not kept. `releases.json` was filled in afterwards from the files in the history of this repository. Their tests were run again on 26 December 2026 on the saved copy of each one: this is what `rerun` means in their `tests.json`. All 43, from 6.0.1 to 6.0.43, passed the tests that each one had, between 43 and 56. Of 6.0.0 no working copy was kept, so it has none.

## Going back to an old release

`git checkout <commit>` with the commit in `releases/releases.json`, or `git show <commit>:data/marginalia-public.sqlite.xz > old.sqlite.xz` (`.gz` up to 6.0.89). Identifiers do not change between releases, and `redirects` leads from joined ones (people, events, collectives and places) to the one in use.
