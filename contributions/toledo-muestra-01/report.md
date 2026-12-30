# Drawing the sample of the Toledo trials: the rule

Written on 30 December 2026, before the lots were drawn.

1. **The list.** Every file that PARES lists under Archivo Histórico Nacional, Inquisición, Tribunal de Toledo, "Procesos de fe" (https://pares.cultura.gob.es/ParesBusquedas20/catalogo/contiene/3444122), taken down on 30 December 2026: 4,270 files, 1,798 with images. Copy: `pares-list-2026-12-30.tsv` (PARES number, title, dates, shelfmark, 1 if PARES shows images, level).
2. **What is taken out.** Three volumes that are not trials: 233, Exp. 12 (book of testimonies), Exp. 13 (index of persons) and Exp. 14 (letters about solicitants). The lots are drawn among 4,267.
3. **The unit is the file, not the person.** Some files try several people and some people have several files.
4. **The offence** is the section of the printed catalogue (Catálogo de las causas contra la fe seguidas ante el Tribunal del Santo Oficio de la Inquisición de Toledo, Madrid, 1903). The archive still keeps the bundles in that order, so the bundle number gives it. Four files lie outside those bundles (49, Exp. 13; 52, Exp. 16; 55, Exp. 25; 56, Exp. 20) and get their offence from the description in PARES (`strays.json`). It is the archivists' sorting and not a judgement of ours.
5. **The period** is the half century of the first year in PARES (1451-1500, 1501-1550 and so on). A file with no year has the period "no date".
6. **The size.** 353 files. With 4,267 files, a share measured on 353 is within 5 points of the true one 95 times in 100, at worst.
7. **The lots.** The order is that of the SHA-256 of the words `Toledo-2026-12-30|` followed by the PARES number of the file, from the smallest up. Anyone can repeat it with `draw.py`. The words were chosen before any order was seen, and there is one draw only.
8. **Files without images.** Each place in the order keeps its offence and period. If its file has images and has not been used, it is read. If not, the next file in the order with images, of the same offence and period and not yet used, stands in for it, and the data say so. If there is none of that period, the nearest period of the same offence is used, the earlier one first when both are as near. If there is none left of that offence, the place stays empty, is counted, and the file is asked for when that is possible.
9. **Reading** goes in the order of the draw. So any first part of it (50, 100, 200) is already a sample of the whole, only a coarser one.
10. **Trials read before** count only if the lot takes them. They are not read again.
11. **What stand-ins cannot repair.** They keep offence and period in proportion. If the archive chose what to photograph for another reason (length, fame, state of the paper), that stays in the sample. The results have to say so.

## Notes added after the draw

- A file with no year has no nearest period. The program then takes the earliest period of that offence. This happened to 2 places (no rule had been written for it).
- Result: of the 353 places, 109 are filled by the file drawn, 177 by a stand-in of the same offence and half century, 36 by a stand-in of the same offence and the nearest half century, and 31 stay empty, because no file of that offence with images is left.
- The first 100 places all have a file with images: 38 by the file drawn, 57 by a stand-in of the same period, 5 of the nearest.
- 14 of the files to be read had been read before the draw.
- Files: `draw.py` (the program), `strays.json`, `pares-list-2026-12-30.tsv` (the list), `sample.tsv` (the result, in reading order), `images-first-100.tsv` (images of the first 100, as PARES counts them).

The files named here are in this folder. `sample.json` is made from `sample.tsv`, and is what the database reads.
