# Data, release 6.0.100

| File | What it is |
|---|---|
| `marginalia-public.sqlite.xz` | Everything in one SQLite file, compressed. It has 69 views and indexes |
| `SHA256SUMS` | Checksum of that file |
| `manifest.json` | What this release holds, for programs: rows, checksum of every file, contributions added, changes of schema |
| `tables/*.jsonl` | The same rows, one file for each table, one JSON object on each line |
| `graph/nodes.csv`, `graph/edges.csv` | People, events and collectives, and the ties between them, for network programs |
| `DICTIONARY.md` | Every table, field and view, with 46 example queries |

```sh
python3 -c "import lzma,shutil; shutil.copyfileobj(lzma.open('marginalia-public.sqlite.xz'),open('marginalia-public.sqlite','wb'))"
python3 -c "import sqlite3; print(sqlite3.connect('marginalia-public.sqlite').execute('SELECT label,summary_es FROM persons LIMIT 3').fetchall())"
```

The first line unpacks the database, on any system. Other ways: `xz -dk marginalia-public.sqlite.xz` on Linux and Mac, and 7-Zip on Windows. Releases up to 6.0.89 have the same file as `.gz`, which was getting near the 100 MB that GitHub takes.

Without writing a query: `python3 tools/find.py person "Juan de Egipto Menor"`, from the root of the repository.

Identifiers stay the same from one release to the next. When two records are found to be one person, `redirects` leads from the old identifier to the new one. The few places that were joined are in `JOINED_PLACES`, in `tools/lib.py`.

To check that your copy is whole: `python3 tools/verify_release.py`. How everything was read and who checked it: [docs/PROVENANCE.md](../docs/PROVENANCE.md).
