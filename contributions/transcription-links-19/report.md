# Claims without a page, joined to words that the database already held

27 December 2026. Made by Claude (claude-opus-5-6) under the direction of Óscar. **No document was opened and no image was read.** This batch adds no person, event, claim or passage, and changes none. It joins 869 claims that had no words beside them to 427 passages already in the database, taken from 319 sources.

## Why a separate batch

`transcription-links-17` compared each claim with the passages of its own page. Many claims do not say their page, so that search passed them by. Here each of them was compared with every passage of its document.

## What was joined

| What the claim says | Claims |
|---|---|
| Who took part in an event, and as what | 576 |
| Group or condition (captives, prisoners, vaqueros, itinerants…) | 97 |
| Where it was decided, happened or had its effect | 50 |
| Trade or office | 42 |
| The day | 28 |
| Husband and wife | 25 |
| Vecino of a place | 16 |
| Where somebody was born | 13 |
| Age | 8 |
| Owner, buyer or seller of an enslaved person | 6 |
| Where somebody lived | 5 |
| Mother and child | 2 |
| Father and child | 1 |
| Where somebody was | 1 |

All 870 links are `supports`. 136 of them lead to the description written by the archive, and not to the document itself: the archive wrote the entry from the document, so these claims still need the document. The others lead to a copy of the document.

## How it was done

A program looked for the words, with the spelling of the time levelled for the search only. The model then read the words around each place, day, trade, group, tie and part taken, cut to about 150 letters, and took out what did not hold.

- **Days.** Day, month and year stand together, nearly always in the closing line of the paper (“dada en Valladolid a…”).
- **Places.** Of 192 places found, 50 were joined. Most of the others were only the home of one of the parties (“vecino de…”), which does not say where the thing happened.
- **Parts taken.** The name in the heading of a lawsuit or a trial supports the part of accused, claimant or defendant in that lawsuit or trial. It does not support a part in other events of the same file, and those were left out.
- **People.** The trade, group, place, age or tie had to stand in the words, and with that person. Where only the name stood there, nothing was joined.

234 finds about people and parts were refused on reading, and about 60 more because the word itself (the trade, the group, the age) was not in the passage.

## Limits

- No link was compared with the image. A link is as good as the copy it leads to.
- The model read the words around each find, and not each document from beginning to end. A passage further on may say otherwise.
- “Accused”, “sought” and the names of groups are what the paper says of a person. The link does not show that it was so.
- The claims keep the doubts they had, and still do not say their page.

## What was seen and not changed

- Some ages do not agree with the words found: Vicente Visiedo (38 in the claim, 36 in the words), Luis Virosta Fernández (38 and 33 in one notice, 38 in another), Gregorio Moreno (55, and a 33 that may belong to another person). They may come from different papers. They were not joined and need the document.
- Juan de Horán: the words say that he used a false letter of manumission. They do not say in so many words that he was enslaved, so that claim was not joined.

## What is left

Most claims without a page still have no words. Their document has no copy, or the copy does not hold the words. They need the document.

## The sources with most links

| Source | Shelfmark or title | Links |
|---|---|---|
| `F-1ad3fc8f5e72` | ARCHV, Registro de Ejecutorias, caja 890,73 | 26 |
| `F-6eacb84a47c2` | BUS, ms. A 331/241 | 19 |
| `F-14a7c498630f` | AHN, Inquisición, 3735, Exp.374 | 15 |
| `F-0bdc915ff933` | ARCHV, Registro de Ejecutorias, caja 380,53 | 15 |
| `F-c0eb5256ac44` | AGS, RGS, 1508-10, 541 | 13 |
| `F-704bc25c60bb` | ARCHV, Registro de Ejecutorias, caja 1273,61 | 13 |
| `F-d31690f502ff` | ARCHV, Registro de Ejecutorias, caja 1069,34 | 13 |
| `F-1bc788f08b6e` | AHN, Inquisición, 3730, Exp.380 | 12 |
| `F-4adedb1c905a` | AHN, Inquisición, 3724, Exp.107 | 11 |
| `F-6da53b950ae1` | ARCHV, Registro de Ejecutorias, caja 1762,16 | 11 |
| `F-1ee02a452e57` | AHN, Inquisición, 3732, Exp.385 | 9 |
| `F-8c1054086c5b` | AHN, Inquisición, 3736, Exp.201 | 9 |
| `F-05d34e9bcfe5` | Gaceta de Madrid, 1908/287 | 9 |
| `F-c392aecb0183` | AHN, Inquisición, 3729, Exp.92 | 9 |
| `F-68c85f329b3e` | ARCHV, Registro de Ejecutorias, caja 2220,32 | 8 |
| `F-4990e4c1abf3` | AHN, Inquisición, 3732, Exp.55 | 8 |
| `F-bb1c973d78c9` | AGS, CRC, 94, 9 | 8 |
| `F-d7e32391b0d7` | ACA, Cancillería, reg. 3622 | 7 |
| `F-1d0c1b65f243` | AHN, Inquisición, 3732, Exp.365 | 7 |
| `F-a5fd560f8b0d` | Gaceta de Madrid, 1888/281 | 7 |
| `F-2b46aa7f8e63` | ACA, Cancillería, reg. 3648 | 7 |
| `F-5a7c542f6a12` | Gaceta de Madrid, 1852/6708 | 7 |
| `F-4815855958e6` | Gaceta de Madrid, 1907/130 | 6 |
| `F-f8eb1c799898` | AHNOB, OSUNA, C.268, D.27 | 6 |
| `F-48edf07d768c` | AGS, RGS, 1507-09, 117 | 6 |
| `F-49aa0f2e1293` | ARCHV, Registro de Ejecutorias, caja 653,29 | 6 |
| `F-39a875f35f66` | ARCHV, Registro de Ejecutorias, caja 401,64 | 5 |
| `F-7e4fa7e85a24` | ARCHV, Registro de Ejecutorias, caja 336,29 | 5 |
| `F-c7ae726c70a4` | ARCHV, Registro de Ejecutorias, caja 1123,69 | 5 |
| `F-6c490cb33d92` | ARCHV, Registro de Ejecutorias, caja 1116,35 | 5 |
| `F-b5d565c858bd` | AGS, RGS, 1506-08, 545 | 5 |
| `F-69c922060fd0` | ARCHV, Registro de Ejecutorias, caja 2255,3 | 5 |
| `F-86d1c5778d69` | AGN, F146/315954 | 5 |
| `F-8d7b9da16b12` | ARCHV, SALAS DE LO CRIMINAL,CAJA 3,8 | 5 |
| `F-0c5d9f4b10c3` | ARCHV, Registro de Ejecutorias, caja 2755,102 | 5 |
| `F-eac49e0c660c` | ARCHV, Pleitos Civiles, Taboada (OLV), caja 63,1 | 5 |
| `F-03c4a60fe5a4` | ARCHV, Registro de Ejecutorias, caja 1794,35 | 5 |
| `F-4ea0473e7c77` | AHN, Inquisición, 3735, Exp. 421 | 5 |
| `F-b39cdb1c03ca` | AGS, RGS, 1508-11, 394 | 5 |
| `F-b3630b783fc8` | AHN, Inquisición, 3729, Exp.50 | 5 |
