# De dónde vienen los datos: versión 6.0.74

*Lo hace `python3 tools/provenance.py --es`, que cuenta la base pública y nada más. No se edita a mano. [In English](PROVENANCE.md).*

**En breve.** Modelos de IA leyeron los documentos, los introdujeron y los resumieron, bajo dirección humana. **Ninguna persona ha comparado estos datos con los documentos en su conjunto.** De las 117.931 afirmaciones introducidas desde una lectura, el 59 % se leyó en una imagen del documento. De las 146.593 afirmaciones que hay en total, 105.339 están enlazadas con palabras copiadas de una fuente, y en 69.343 se ha juzgado que esas palabras las apoyan. De las demás tienes la signatura, la página o la imagen, y casi siempre un enlace.

Para seguir una afirmación: `python3 tools/find.py show H-…` da su fuente, su página, las palabras copiadas, quién habla y qué se corrigió.

## Quién hizo cada afirmación

| Afirmaciones | Cuántas |
|---|---|
| todas | 146.593 |
| introducidas desde una lectura | 117.931 |
| calculadas por el programa a partir de otros campos | 28.357 |
| de una decisión, con su razón | 305 |

## Cómo se leyó

Solo las afirmaciones introducidas desde una lectura. «Leído en una imagen» quiere decir que un modelo miró la imagen de la página. No quiere decir que lo haya comprobado una persona.

| Código en `method` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `image` | Leído en una imagen del documento | 62.393 | 53 % |
| `ocr` | Leído en texto que una máquina reconoció en un impreso (OCR) | 24.581 | 21 % |
| `study` | Solo un estudio o una edición modernos | 19.261 | 16 % |
| `blind_rereading` | Leído dos veces en la imagen, la segunda sin ver la primera, según dice el informe | 6.935 | 6 % |
| `catalogue` | Solo la descripción del propio archivo | 3.647 | 3 % |
| `index` | Solo un índice | 1.064 | menos del 1 % |
| `search` | Solo los resultados de una búsqueda | 43 | menos del 1 % |
| `htr` | Leído en texto que una máquina reconoció en un manuscrito | 7 | menos del 1 % |

## Qué la apoya

| Código en `evidence` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `transcribed` | Las palabras que la apoyan están aquí y la apoyan | 69.343 | 59 % |
| `no_transcription_yet` | Todavía sin transcripción: solo la página o la imagen | 18.805 | 16 % |
| `described` | Palabras de quien catalogó, de un índice o de un estudio, no del documento | 15.726 | 13 % |
| `passage_not_judged` | Hay palabras del documento enlazadas, pero nadie ha juzgado si la apoyan | 7.515 | 6 % |
| `inferred` | Deducción nuestra, marcada como tal | 4.624 | 4 % |
| `quote_unverified` | Se dio una cita, y ningún informe a mano la muestra palabra por palabra | 1.918 | 2 % |

2.463 citas están en la lista `unverified_quotes`, cada una con su razón.

### Las dos cosas juntas

| Lectura | `transcribed` | `no_transcription_yet` | `described` | `passage_not_judged` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 45.608 | 10.484 | 376 | 2.827 | 2.128 | 970 |
| `ocr` | 19.732 | 2.225 | 1.088 | 872 | 654 | 10 |
| `study` | 625 | 2.473 | 11.658 | 3.265 | 1.193 | 47 |
| `blind_rereading` | 3.297 | 2.179 | 43 | 410 | 233 | 773 |
| `catalogue` | 75 | 742 | 2.504 | 78 | 132 | 116 |
| `index` | 6 | 654 | 57 | 62 | 283 | 2 |
| `search` | 0 | 41 | 0 | 1 | 1 | 0 |
| `htr` | 0 | 7 | 0 | 0 | 0 | 0 |

## Quién lo dice

| Hablante | Afirmaciones |
|---|---|
| consta, por su nombre o por su clase | 75.736 |
| nadie anotó quién lo dice | 42.195 |

## De qué archivos

Este programa los agrupa por las primeras palabras de la signatura. La base no tiene todavía un campo para el archivo que guarda cada documento, así que los archivos pequeños están en la fila de «Todo lo demás». Que haya más papeles de un archivo quiere decir que leímos más allí, no que allí pasara más.

| Archivo o serie | Fuentes | Afirmaciones | De ellas, leídas en imagen |
|---|---|---|---|
| Gaceta de Madrid (BOE, colección histórica) | 1.959 | 37.851 | 56 % |
| Todo lo demás: libros, artículos, prensa y otros archivos | 1.430 | 26.937 | 8 % |
| Archivo General de Simancas | 415 | 5.774 | 92 % |
| Archivo Histórico Nacional | 398 | 14.460 | 92 % |
| Real Chancillería de Valladolid | 327 | 9.541 | 81 % |
| Archivo de la Corona de Aragón | 260 | 14.730 | 99 % |
| Archivo General de Navarra | 176 | 1.318 | 0 % |
| Archivo General de Indias | 149 | 3.149 | 96 % |
| Archivos históricos provinciales | 117 | 1.066 | 4 % |
| Archivo Histórico Diocesano de San Sebastián e índice sacramental de Euskadi | 81 | 651 | 0 % |
| Archivos departamentales de Francia | 54 | 587 | 84 % |
| Boletines Oficiales de provincia | 44 | 349 | 58 % |
| Archivo diocesano de Palencia | 43 | 275 | 0 % |
| Archivo Histórico de la Nobleza | 32 | 1.024 | 97 % |
| Archivo Municipal de Errenteria | 23 | 219 | 97 % |

## Clases de fuente

| Clase | Fuentes |
|---|---|
| `gazette` | 1.999 |
| `case_file` | 1.154 |
| `register` | 861 |
| `royal_order` | 319 |
| `parish_entry` | 246 |
| `article` | 201 |
| `press` | 190 |
| `book` | 148 |
| `letter` | 146 |
| `catalogue` | 78 |
| `other` | 62 |
| `early_print` | 49 |
| `not_stated` | 36 |
| `database` | 15 |
| `own_report` | 4 |

4.898 de 5.508 tienen enlace. 610 tienen solo su referencia. 940 documentos se conocen solo por alguien que los cita (`primary_sources`).

## Palabras copiadas de documentos

| De quién son | De dónde se tomaron | Pasajes |
|---|---|---|
| `document` | `image` | 18.818 |
| `document` | `ocr` | 9.335 |
| `unclear` | `edition_or_study` | 4.571 |
| `archive_staff` | `catalogue` | 1.119 |
| `unclear` | `ocr` | 904 |
| `document` | `edition_or_study` | 160 |
| `scholar` | `edition_or_study` | 105 |
| `unclear` | `image` | 53 |
| `scholar` | `ocr` | 49 |
| `archive_staff` | `index` | 41 |
| `archive_staff` | `search_result` | 2 |

Las palabras de una edición o un estudio modernos son de otra persona: aquí está solo la referencia (`text_state`).

## Personas, por su mejor fuente

| Código en `persons.verification` | Personas |
|---|---|
| `image` | 14.329 |
| `indirect` | 7.170 |
| `htr_ocr` | 4.407 |
| `reread` | 51 |

## Qué se ha comprobado, y quién

- **Una persona:** la persona dueña del proyecto aceptó 15 lecturas de argumentos (`argument_readings.checked_by`). Nada más registra una comprobación hecha por una persona.
- **Dos lecturas de un mismo pasaje, comparadas:** 23. Coinciden en 15 y difieren en 8. La diferencia está escrita en `passage_checks`. Son muy pocas para dar una tasa de error.
- **Afirmaciones contra nuestros propios informes de lectura, por un modelo de IA, el 23 de diciembre de 2026:** 257 tomadas al azar, con 6 errores (2 %) y 19 inexactitudes (7 %), todos corregidos. Compara con el informe, no con el manuscrito, y se hizo en la primera versión. Lo añadido después no ha tenido una comprobación así.
- **Dos codificadores de IA con los mismos documentos y la misma guía, el 24 de diciembre de 2026:** coincidieron en entre el 26 % y el 68 % de los códigos, según el campo. Después se arregló la guía. El acuerdo no se ha vuelto a medir.
- **Lugares:** 1.634 de 2.798 constan como comparados con un nomenclátor. Los demás tienen coordenadas de la memoria de un modelo de IA.

## Correcciones

La tabla `corrections` guarda 5.178 correcciones, con el valor de antes, el de después y la razón.

| Causa | Correcciones |
|---|---|
| `omitted_context` | 3.049 |
| `wrong_inference` | 1.427 |
| `misreading` | 451 |
| `entry` | 165 |
| `catalogue` | 42 |
| `already_published` | 27 |
| `identity` | 17 |

| Estado de las afirmaciones (`status`) | Afirmaciones |
|---|---|
| `current` | 144.444 |
| `provisional` | 1.641 |
| `corrected` | 283 |
| `disputed` | 173 |
| `refuted` | 38 |
| `overruled` | 12 |
| `superseded` | 2 |

## Lo que este informe no puede decir

- **Lo que no leímos.** `searches` tiene 22 búsquedas, y de ellas dicen cuántas unidades se leyeron: 1. Ninguna cuenta de aquí dice si algo era frecuente.
- **Cuántos errores hay.** Nadie lo ha medido frente a los documentos. [BLANK_SPACES.es.md](BLANK_SPACES.es.md) dice qué falta y por qué.
- **Qué modelo exacto leyó cada uno de los primeros lotes.** Ver [AI_METHOD.es.md](AI_METHOD.es.md).
