# De dónde vienen los datos: versión 6.0.93

*Lo hace `python3 tools/provenance.py --es`, que cuenta la base pública y nada más. No se edita a mano. [In English](PROVENANCE.md).*

**En breve.** Modelos de IA leyeron los documentos, los introdujeron y los resumieron, bajo dirección humana. **Ninguna persona ha comparado estos datos con los documentos en su conjunto.** De las 139.718 afirmaciones introducidas desde una lectura, el 65 % se leyó en una imagen del documento. De las 172.638 afirmaciones que hay en total, 142.117 están enlazadas con palabras copiadas de una fuente, y en 106.259 se ha juzgado que esas palabras las apoyan. De las demás tienes la signatura, la página o la imagen, y casi siempre un enlace.

Para seguir una afirmación: `python3 tools/find.py show H-…` da su fuente, su página, las palabras copiadas, quién habla y qué se corrigió.

## Quién hizo cada afirmación

| Afirmaciones | Cuántas |
|---|---|
| todas | 172.638 |
| introducidas desde una lectura | 139.718 |
| calculadas por el programa a partir de otros campos | 32.615 |
| de una decisión, con su razón | 305 |

## Cómo se leyó

Solo las afirmaciones introducidas desde una lectura. «Leído en una imagen» quiere decir que un modelo miró la imagen de la página. No quiere decir que lo haya comprobado una persona.

| Código en `method` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `image` | Leído en una imagen del documento | 84.104 | 60 % |
| `ocr` | Leído en texto que una máquina reconoció en un impreso (OCR) | 24.590 | 18 % |
| `study` | Solo un estudio o una edición modernos | 19.314 | 14 % |
| `blind_rereading` | Leído dos veces en la imagen, la segunda sin ver la primera, según dice el informe | 6.939 | 5 % |
| `catalogue` | Solo la descripción del propio archivo | 3.657 | 3 % |
| `index` | Solo un índice | 1.064 | menos del 1 % |
| `search` | Solo los resultados de una búsqueda | 43 | menos del 1 % |
| `htr` | Leído en texto que una máquina reconoció en un manuscrito | 7 | menos del 1 % |

## Qué la apoya

| Código en `evidence` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `transcribed` | Las palabras que la apoyan están aquí y la apoyan | 106.259 | 76 % |
| `described` | Palabras de quien catalogó, de un índice o de un estudio, no del documento | 20.575 | 15 % |
| `no_transcription_yet` | Todavía sin transcripción: solo la página o la imagen | 5.668 | 4 % |
| `inferred` | Deducción nuestra, marcada como tal | 4.922 | 4 % |
| `passage_not_judged` | Hay palabras del documento enlazadas, pero nadie ha juzgado si la apoyan | 2.150 | 2 % |
| `quote_unverified` | Se dio una cita, y ningún informe a mano la muestra palabra por palabra | 144 | menos del 1 % |

1.949 citas están en la lista `unverified_quotes`, cada una con su razón.

### Afirmaciones que quedan sin palabras, y por qué

La búsqueda de páginas terminó el 28 de diciembre de 2026. De las afirmaciones introducidas desde una lectura, estas seguían sin palabras que las apoyen (`support_gaps`). Solo `page_says_otherwise` se leyó línea a línea. Las demás las clasificó un programa a partir de nuestros informes, y se comprobaron muestras. Que una afirmación no esté en esta lista no quiere decir que tenga apoyo.

| Código en `support_gaps` | Significado | Afirmaciones |
|---|---|---|
| `own_deduction` | Ningún documento lo dice. Lo deducimos nosotros | 3.735 |
| `words_fall_short` | Tenemos palabras de la fuente, y no lo dicen, o no lo dicen todo | 3.640 |
| `not_checked` | Nadie la ha vuelto a comparar con las palabras. Está por comprobar | 1.335 |
| `no_copy` | No tenemos enlace a una copia, o el sitio no deja que nuestros programas la abran | 1.092 |
| `page_says_otherwise` | La página dice otra cosa. La afirmación puede estar equivocada | 40 |

### Las dos cosas juntas

| Lectura | `transcribed` | `described` | `no_transcription_yet` | `inferred` | `passage_not_judged` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 77.465 | 459 | 2.214 | 2.320 | 1.594 | 52 |
| `ocr` | 21.056 | 1.275 | 1.372 | 724 | 160 | 3 |
| `study` | 1.323 | 15.350 | 1.043 | 1.225 | 343 | 30 |
| `blind_rereading` | 6.240 | 41 | 342 | 237 | 34 | 45 |
| `catalogue` | 164 | 2.959 | 381 | 132 | 7 | 14 |
| `index` | 6 | 491 | 273 | 283 | 11 | 0 |
| `search` | 0 | 0 | 41 | 1 | 1 | 0 |
| `htr` | 5 | 0 | 2 | 0 | 0 | 0 |

## Quién lo dice

| Hablante | Afirmaciones |
|---|---|
| consta, por su nombre o por su clase | 96.761 |
| nadie anotó quién lo dice | 42.957 |

## De qué archivos

Este programa los agrupa por las primeras palabras de la signatura. La base no tiene todavía un campo para el archivo que guarda cada documento, así que los archivos pequeños están en la fila de «Todo lo demás». Que haya más papeles de un archivo quiere decir que leímos más allí, no que allí pasara más.

| Archivo o serie | Fuentes | Afirmaciones | De ellas, leídas en imagen |
|---|---|---|---|
| Gaceta de Madrid (BOE, colección histórica) | 1.959 | 37.858 | 56 % |
| Todo lo demás: libros, artículos, prensa y otros archivos | 1.547 | 27.011 | 8 % |
| Archivo Histórico Nacional | 416 | 36.064 | 97 % |
| Archivo General de Simancas | 416 | 5.810 | 92 % |
| Real Chancillería de Valladolid | 334 | 9.558 | 81 % |
| Archivo de la Corona de Aragón | 260 | 14.733 | 99 % |
| Archivo General de Navarra | 176 | 1.321 | 0 % |
| Archivo General de Indias | 149 | 3.154 | 96 % |
| Archivos históricos provinciales | 118 | 1.067 | 4 % |
| Archivo Histórico Diocesano de San Sebastián e índice sacramental de Euskadi | 81 | 651 | 0 % |
| Archivos departamentales de Francia | 54 | 587 | 84 % |
| Archivo diocesano de Palencia | 50 | 312 | 0 % |
| Boletines Oficiales de provincia | 44 | 349 | 58 % |
| Archivo Histórico de la Nobleza | 32 | 1.024 | 97 % |
| Archivo Municipal de Errenteria | 23 | 219 | 97 % |

## Clases de fuente

Una sola lista reúne documentos de todas clases, de los pleitos a las novelas. Qué es cada uno para nosotros (`role`):

| Papel que tiene | Documentos |
|---|---|
| `of_the_time` | 5.136 |
| `study` | 203 |
| `not_judged` | 180 |
| `literature` | 119 |
| `finding_aid` | 17 |
| `ours` | 4 |

Y qué clase de cosa es (`type`):

| Clase | Fuentes |
|---|---|
| `gazette` | 2.000 |
| `case_file` | 1.176 |
| `register` | 865 |
| `royal_order` | 319 |
| `parish_entry` | 277 |
| `article` | 203 |
| `press` | 191 |
| `book` | 156 |
| `letter` | 149 |
| `catalogue` | 79 |
| `other` | 61 |
| `play` | 56 |
| `early_print` | 49 |
| `novel` | 18 |
| `poem` | 17 |
| `database` | 15 |
| `essay` | 8 |
| `song` | 6 |
| `sketch` | 5 |
| `own_report` | 4 |
| `short_novel` | 3 |
| `tale` | 2 |

5.316 de 5.659 tienen enlace. 343 tienen solo su referencia. 994 documentos se conocen solo por alguien que los cita (`primary_sources`).

## Palabras copiadas de documentos

| De quién son | De dónde se tomaron | Pasajes |
|---|---|---|
| `document` | `image` | 39.014 |
| `document` | `ocr` | 9.584 |
| `unclear` | `edition_or_study` | 4.583 |
| `archive_staff` | `catalogue` | 1.300 |
| `scholar` | `edition_or_study` | 1.288 |
| `unclear` | `ocr` | 904 |
| `document` | `edition_or_study` | 483 |
| `archive_staff` | `index` | 231 |
| `scholar` | `ocr` | 119 |
| `unclear` | `image` | 53 |
| `archive_staff` | `image` | 2 |
| `archive_staff` | `search_result` | 2 |

De ellos, 4.569 son palabras de novelas, comedias, canciones y otras obras, y ninguna afirmación sobre gente real se apoya en las que una obra presenta como inventadas.

Las palabras de una edición o un estudio modernos son de otra persona: aquí está solo la referencia (`text_state`).

## Personas, por su mejor fuente

| Código en `persons.verification` | Personas |
|---|---|
| `image` | 16.781 |
| `indirect` | 7.173 |
| `htr_ocr` | 4.405 |
| `reread` | 51 |

## Qué se ha comprobado, y quién

- **Una persona:** la persona dueña del proyecto aceptó 15 lecturas de argumentos (`argument_readings.checked_by`). Nada más registra una comprobación hecha por una persona.
- **Dos lecturas de un mismo pasaje, comparadas:** 23. Coinciden en 15 y difieren en 8. La diferencia está escrita en `passage_checks`. Son muy pocas para dar una tasa de error.
- **Afirmaciones contra nuestros propios informes de lectura, por un modelo de IA, el 23 de diciembre de 2026:** 257 tomadas al azar, con 6 errores (2 %) y 19 inexactitudes (7 %), todos corregidos. Compara con el informe, no con el manuscrito, y se hizo en la primera versión. Lo añadido después no ha tenido una comprobación así.
- **Dos codificadores de IA con los mismos documentos y la misma guía, el 24 de diciembre de 2026:** coincidieron en entre el 26 % y el 68 % de los códigos, según el campo. Después se arregló la guía. El acuerdo no se ha vuelto a medir.
- **Lugares:** 1.657 de 2.849 constan como comparados con un nomenclátor. Los demás tienen coordenadas de la memoria de un modelo de IA.

## Correcciones

La tabla `corrections` guarda 8.466 correcciones, con el valor de antes, el de después y la razón.

| Causa | Correcciones |
|---|---|
| `omitted_context` | 4.297 |
| `wrong_inference` | 3.067 |
| `misreading` | 770 |
| `entry` | 230 |
| `catalogue` | 56 |
| `already_published` | 27 |
| `identity` | 19 |

| Estado de las afirmaciones (`status`) | Afirmaciones |
|---|---|
| `current` | 170.445 |
| `provisional` | 1.646 |
| `corrected` | 283 |
| `disputed` | 179 |
| `refuted` | 71 |
| `overruled` | 12 |
| `superseded` | 2 |

## Lo que este informe no puede decir

- **Lo que no leímos.** `searches` tiene 61 búsquedas, y de ellas dicen cuántas unidades se leyeron: 37. Ninguna cuenta de aquí dice si algo era frecuente.
- **Cuántos errores hay.** Nadie lo ha medido frente a los documentos. [BLANK_SPACES.es.md](BLANK_SPACES.es.md) dice qué falta y por qué.
- **Qué modelo exacto leyó cada uno de los primeros lotes.** Ver [AI_METHOD.es.md](AI_METHOD.es.md).
