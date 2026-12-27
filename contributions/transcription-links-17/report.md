# Claims joined to words that the database already held: days, places, parts taken, people

27 December 2026. Made by Claude (claude-opus-5-6) under the direction of Óscar. **No document was opened and no image was read.** This batch adds no person, event, claim or passage, and changes none. It joins 3,406 claims that had no words beside them to 1,275 passages already in the database (release 6.0.59), taken from 759 sources.

## Why these claims had no words

Later batches copied whole documents, or long pieces of them, for claims of their own. Older claims about the same page were left as they were. In release 6.0.59, 16,217 of the 57,697 claims without words had a passage of 150 characters or more on the same page of the same source. This batch goes through those.

## What was joined

| What the claim says | Claims |
|---|---|
| Who took part in an event, and as what | 1,379 |
| Where it was decided, happened or had its effect | 570 |
| The day | 421 |
| That it did take place | 364 |
| Trade or office | 258 |
| Group or condition (captives, prisoners, vaqueros, itinerants…) | 186 |
| Vecino of a place | 121 |
| Age | 27 |
| Owner, buyer or seller of an enslaved person | 26 |
| Where somebody lived | 15 |
| Husband and wife | 13 |
| Mother and child | 9 |
| Where somebody was | 6 |
| Father and child | 5 |
| Where somebody was born | 4 |
| Brothers and sisters | 3 |

All 3,407 links are `supports`.

## How it was done

A program looked for the words, and the model read what it found. The spelling of the time was levelled for the search only (b and v, ç, z and s, i, j and y, h). The passages stay as they are.

- **Days.** Day, month and year had to stand together in the passage, in figures or in words, in Spanish, Catalan or Latin. The model read the words around each one. A date with only a month, or a span of years, was left out.
- **That it took place.** Only for acts of a court, a council, the crown or an office, when the paper that did the act is itself copied and carries its date. What a paper only tells or alleges was left out.
- **Where it was decided.** The place stands beside the date of the paper (“dada en Andújar a 30 de Septiembre”), or beside the office of the judge. The model read a sample of the plain cases and all the others.
- **Where it happened or had its effect.** The model read each one. A place that is only the home of somebody, or only the place of the signature, was left out.
- **Parts taken.** The full name, in any spelling that the database records, had to stand in a passage of the same page. The model read the words around the name for about 850 of the 1,506 it found. The rest are parts for which the sample it read had next to no errors (defendants, claimants, accused, petitioners). About 130 were taken out: the name was there, but not the part.
- **People.** Trade, place, age or tie had to stand next to the name. The model read all the ties, ages and captives, and a sample of trades and vecinos.

## Limits

- No link was compared with the image. A link is as good as the copy it leads to, and most copies were made by one reader.
- In a passage with two or more names, the trade or the place next to a name could belong to another person. The samples did not show it, but not every link of that kind was read.
- The claims keep the doubts they had. When the copy marks a reading as doubtful, the link does not remove the doubt.
- “Accused” and “sought” are what the paper says of a person. The link shows who was named so. It does not show that they did it.
- `beneficiary` and `affected` are words of the database, not of the documents.

## What was left out on purpose

- **Attorneys entered as `enforcer`.** The lawsuits of Valladolid name attorneys (“e Gaspar de Balcáçar su procurador”). The database gives them the part `enforcer` because it has no better one. The words do not say that, so these claims were not joined. A part for attorneys would settle it.
- **The lists of “hidalgos” of Valdés and Navia.** The database calls the Gayos, Gancedos and others vaqueiros. The lines copied from the lists give them only as hidalgos, except a few who are called “baquero”. Only those few were joined.
- **Passages that hold a remark of ours in English among the words of the document** (“the clerk was not read”). They need cleaning first.

## What is left

About 54,291 claims still have no words. For about 13,000 of them there is a longer passage on the same page that does not say it, or says it in a way that only a reader can judge. The others need their report searched, or the document read again.

## The sources with most links

| Source | Shelfmark or title | Links |
|---|---|---|
| `F-d0a592f4f682` | ACA, Cancillería, reg. 3974 | 155 |
| `F-a6ecce7c74d5` | BNE, 2/31995 | 49 |
| `F-ebe5af1147fa` | AGI, PATRONATO, 20, N.4, R.4 | 48 |
| `F-21a1995655de` | ARCHV, Gobierno de la Sala del Crimen, caja 42,2 | 37 |
| `F-471fbb0907ba` | ACA, Cancillería, reg. 3887 | 33 |
| `F-62a9cb70090c` | ACA, Cancillería, reg. 3684 | 32 |
| `F-5b328ea5096b` | ACA, Cancillería, reg. 3999 | 29 |
| `F-c771794804f1` | ARCHV, Registro de Ejecutorias, caja 1078,10 | 28 |
| `F-0594a5c39441` | AGS, RGS, 1500-04, 63 | 27 |
| `F-a2132afd2365` | ARCHV, Registro de Ejecutorias, caja 841,40 | 25 |
| `F-c895f1f9512e` | ARCHV, Registro de Ejecutorias, caja 1536,40 | 24 |
| `F-6479c44c9900` | ARCHV, Registro de Ejecutorias, caja 1476,10 | 22 |
| `F-60daeee84db1` | ARCHV, Registro de Ejecutorias, caja 1468,30 | 22 |
| `F-2ac7bf12265e` | ARCHV, Registro de Ejecutorias, caja 1554,34 | 22 |
| `F-88546c5e8d14` | ARCHV, Registro de Ejecutorias, caja 1331,70 | 21 |
| `F-072f6ee08789` | ARCHV, Registro de Ejecutorias, caja 1505,43 | 20 |
| `F-03f8a26a5888` | ARCHV, Registro de Ejecutorias, caja 1565,11 | 20 |
| `F-85eb7f87ac64` | ARCHV, Registro de Ejecutorias, caja 1636,24 | 19 |
| `F-c7ae726c70a4` | ARCHV, Registro de Ejecutorias, caja 1123,69 | 19 |
| `F-9c845cd57c3c` | ACA, Cancillería, reg. 3888 | 19 |
| `F-199ad7e08a38` | ARCHV, Registro de Ejecutorias, caja 1286,29 | 18 |
| `F-8cc6a1eae456` | ARCHV, Registro de Ejecutorias, caja 1466,47 | 18 |
| `F-d31b319fc6af` | ARCHV, Registro de Ejecutorias, caja 1679,6 | 18 |
| `F-4ec8a9ccf785` | ARCHV, Registro de Ejecutorias, caja 1404,27 | 18 |
| `F-cfd8defea519` | ARCHV, Registro de Ejecutorias, caja 1599,12 | 18 |
| `F-8860fe2f9890` | ARCHV, Registro de Ejecutorias, caja 1454,27 | 17 |
| `F-ef4ee2082ba5` | ARCHV, Registro de Ejecutorias, caja 1406,7 | 17 |
| `F-a5e41b9b264e` | ARCHV, Registro de Ejecutorias, caja 1487,22 | 17 |
| `F-2b51e3e00e14` | ARCHV, Registro de Ejecutorias, caja 1278,26 | 17 |
| `F-66576fb4d56e` | ARCHV, Registro de Ejecutorias, caja 827,12 | 17 |
| `F-6a342f9a154a` | ARCHV, Registro de Ejecutorias, caja 1484,24 | 16 |
| `F-8c9dfac51a5a` | ARCHV, Registro de Ejecutorias, caja 75,21 | 16 |
| `F-d912bb59b93e` | ARCHV, Registro de Ejecutorias, caja 980,10 | 16 |
| `F-96542297295c` | ARCHV, Registro de Ejecutorias, caja 1404,23 | 15 |
| `F-2191a9da057d` | ARCHV, Registro de Ejecutorias, caja 1587,65 | 15 |
| `F-6c490cb33d92` | ARCHV, Registro de Ejecutorias, caja 1116,35 | 15 |
| `F-d745c97429a6` | ARCHV, Registro de Ejecutorias, caja 1290,16 | 15 |
| `F-ecfcf96eabc5` | ARCHV, Registro de Ejecutorias, caja 1571,40 | 14 |
| `F-36dddd08109c` | Archivo Municipal de Errenteria, A/1, Lib. 12, 0058V-0060R | 14 |
| `F-00d5142f41f6` | ARCHV, Registro de Ejecutorias, caja 1378,19 | 14 |
