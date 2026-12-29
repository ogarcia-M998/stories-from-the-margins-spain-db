# Hasta dónde es seguro: versión 6.0.93

*Lo hace `python3 tools/uncertainty.py` a partir de la base pública. No se edita a mano. Las mismas cifras, y todos los casos encontrados, están en `releases/<versión>/uncertainty.json`. [In English](UNCERTAINTY.md).*

**Estas cifras describen el trabajo, no la verdad del pasado.** Un programa ve que una afirmación no tiene palabras detrás, o que dos fechas chocan. No ve que una página se leyó mal. Eso solo lo ve quien abre el documento.

## Cuatro cosas que se pueden asegurar, y cuáles lo están

| Qué | Cómo está |
|---|---|
| Los datos están bien formados y encajan | **Comprobado** por programas en cada versión (`releases/<versión>/tests.json`) |
| Una afirmación se puede seguir hasta su fuente y sus palabras | **En parte.** Todas tienen fuente o dicen que son nuestras. El 92 % tiene palabras que, según se ha juzgado, lo dicen |
| A pruebas iguales, trato igual | **En parte.** Hay reglas que rechazan o avisan. Dos codificadores de IA solo coincidieron en entre el 26 % y el 68 % de los códigos, antes de arreglar la guía |
| La ficha dice lo que dice el documento | **Sin verificar.** Ninguna persona lo ha comparado con los documentos. Más abajo está lo que encontraron modelos de IA al volver a leer |

## En qué se apoyan las afirmaciones

Las 139.215 afirmaciones en pie que se introdujeron desde una lectura. El 83 % se leyó en el propio documento, en su imagen o en texto de máquina. El 61 % se leyó en la imagen y tiene además palabras que, según se ha juzgado, lo dicen. Cada afirmación tiene una respuesta para cada una de seis preguntas. No hay una nota única, porque leer bien algo dudoso y leer con dudas algo claro son cosas distintas.

Para una afirmación, una persona o un suceso: `python3 tools/uncertainty.py show H-…`.

### Hasta dónde llegó quien leyó (`source_access`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Un modelo miró la imagen de la página | `image` | 90.836 | 65 % |
| Texto que reconoció una máquina, con sus errores | `machine_text` | 24.387 | 18 % |
| Un estudio o una edición modernos. La base no los distingue todavía | `study` | 19.284 | 14 % |
| La descripción del propio archivo | `catalogue` | 3.639 | 3 % |
| Un índice | `index` | 1.064 | menos del 1 % |
| Lo que mostró un buscador | `search` | 5 | menos del 1 % |
| No consta | `not_stated` | 0 | 0 % |

### Si las palabras están aquí (`transcription`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Copiadas y comparadas con otra lectura | `copied_and_compared` | 192 | menos del 1 % |
| Copiadas una vez | `copied` | 130.406 | 94 % |
| Leídas dos veces según el informe, pero no están aquí | `read_twice_not_copied` | 499 | menos del 1 % |
| Una cita que nuestro informe no muestra palabra por palabra | `quotation_not_confirmed` | 141 | menos del 1 % |
| Sin copiar: hay que ir a la página | `not_copied` | 7.977 | 6 % |

### Si esas palabras lo dicen (`relation`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Se ha juzgado que lo dicen: un modelo, o porque las palabras de la afirmación están en ellas | `supports` | 127.724 | 92 % |
| Dicen otra cosa | `contradicts` | 4 | menos del 1 % |
| Enlazadas, y nadie lo ha juzgado | `not_judged` | 2.870 | 2 % |
| No hay palabras que juzgar | `no_words` | 8.617 | 6 % |

### Qué clase de afirmación es (`statement`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Lo afirma, lo falla o lo manda la fuente o una autoridad en ella | `stated` | 34.297 | 25 % |
| Alguien lo alega, lo imputa o lo repite | `reported` | 35.342 | 25 % |
| Lo dice un autor moderno o quien catalogó | `modern_author` | 11.314 | 8 % |
| Lo deducimos nosotros | `our_inference` | 4.805 | 3 % |
| Se disputa, se duda o se niega | `contested` | 881 | menos del 1 % |
| Nadie anotó con qué fuerza se dijo: el programa lo dio por registrado | `force_not_noted` | 52.576 | 38 % |

### Si sabemos de qué persona se trata (`identity`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Una sola ficha, con el nombre que da la fuente | `one_record` | 99.881 | 72 % |
| Alguien cuyo nombre no da la fuente | `without_a_name` | 5.414 | 4 % |
| Unimos varias fichas en una persona | `joined_by_us` | 10.095 | 7 % |
| Otra ficha quizá sea la misma persona, y no está resuelto | `perhaps_also_another_record` | 13.043 | 9 % |
| Trata de un suceso o de un colectivo | `not_a_person` | 10.782 | 8 % |

### De dónde sale su lugar en el mapa (`coordinates`)

| Respuesta | Código | Afirmaciones | Parte |
|---|---|---|---|
| Comparado con un nomenclátor | `gazetteer` | 15.389 | 11 % |
| De la memoria de un modelo de IA | `estimated` | 5.805 | 4 % |
| No tiene lugar | `no_place` | 118.021 | 85 % |

## Personas, familias, lugares y fechas

- **Personas:** 28.410. De 6.586 nadie ha leído aquí el documento: solo un catálogo, un índice o un estudio. 775 no tienen ninguna afirmación con palabras que, según se ha juzgado, la apoyen. 1.060 son varias fichas que unimos, y 2.201 quizá sean la misma persona que otra ficha.
- **Nombres de grupo:** de 21.846 veces que alguien recibe uno, 1.676 son deducción nuestra, 2.791 vienen de un autor moderno o de quien catalogó y 499 se discuten.
- **Lazos de familia:** 10.641 constan como escritos en una fuente y 1.278 los proponemos nosotros. En 5.497 quien leyó no dijo cuál de las dos cosas, y el programa los dio por escritos. Los porcentajes de los lazos propuestos son estimaciones que nadie ha puesto a prueba. Sirven para ordenar y elegir, y no son probabilidades con las que calcular.
- **Lugares:** 1.657 de 2.849 se compararon con un nomenclátor. Los demás están donde los recuerda un modelo de IA.

Qué exactitud tienen las fechas de los sucesos:

| Fecha | Sucesos | Parte |
|---|---|---|
| Al día | 5.202 | 60 % |
| Dentro de un año | 1.715 | 20 % |
| Dentro de diez años | 871 | 10 % |
| Más de diez años | 131 | 2 % |
| Solo antes o después de una fecha | 707 | 8 % |
| Sin fecha | 0 | 0 % |

Por qué se une una parada de una vida con la siguiente. Ninguna línea es el camino que alguien siguió:

| Razón | Se dibuja en el mapa | No se dibuja |
|---|---|---|
| Una fuente cuenta el viaje | 190 | 102 |
| Quien habla da el orden de los lugares | 66 | 6 |
| Unimos el lugar de origen con la parada siguiente | 913 | 76 |
| Unimos dos paradas porque una fecha es anterior | 504 | 31 |
| Unida a un lugar que quizá no va antes | 0 | 144 |
| No se sabe el orden | 0 | 1.044 |

## Dos lecturas comparadas

Una segunda lectura por un modelo de IA encuentra errores. No prueba que lo demás esté bien, porque dos modelos pueden fallar igual. Cada fila vale solo para lo que dice, y no para toda la base.

| Qué se comparó | Fecha | Sin ver la primera | Con qué | Sorteadas | Leídas | Igual | Menos exacta | Distinta |
|---|---|---|---|---|---|---|---|---|
| [Edades leídas por una máquina en anuncios de la Gaceta, 1870-1889, vueltas a leer en la imagen](../contributions/lecturas-gaceta-edades-01/report.md) | 2026-12-26 | sí | la imagen | 72 | 62 | 49 | 8 | 5 |
| [Las demás edades leídas por una máquina en anuncios de la Gaceta, 1870-1889, vueltas a leer en la imagen](../contributions/lecturas-gaceta-edades-02/report.md) | 2026-12-26 | sí | la imagen | 445 | 435 | 382 | 25 | 28 |
| [Nombre, fecha, sexo y oficio de personas en anuncios de la Gaceta, 1873-1908, en dos ficheros que no están en la base](../contributions/lecturas-gaceta-comprobacion-01/report.md) | 2026-12-26 | no | la imagen | 62 | 62 | 62 | 0 | 0 |
| [Afirmaciones de la primera versión, comparadas con nuestros informes de lectura y no con los documentos](PROVENANCE.md) | 2026-12-23 | no | nuestro informe | 257 | 257 | 232 | 19 | 6 |

Además, se leyeron por segunda vez 23 pasajes copiados: 15 coinciden y 8 difieren. Para sortear otra muestra: `python3 tools/blind_sample.py`.

## Contradicciones, y afirmaciones que dicen más de lo que permiten sus pruebas

Un programa recorre toda la base buscándolas. **Un caso no es un error: es una razón para ir con cuidado.** Se han mirado uno a uno 50. Para ver los casos: `python3 tools/anomalies.py list <clase>`.

### Las dos cosas difícilmente son ciertas: 59

| Qué se buscó | Clase | Casos | Mirados |
|---|---|---|---|
| Alguien actúa, declara o es juzgado después de la muerte que consta | `act_after_death` | 27 | 16 |
| Alguien actúa antes de nacer | `act_before_birth` | 0 | 0 |
| Una persona aparece a lo largo de más de 95 años: quizá son dos personas unidas | `life_too_long` | 3 | 0 |
| Las edades que constan de una persona no pueden ser todas ciertas | `ages_disagree` | 17 | 8 |
| Una madre o un padre demasiado joven, demasiado mayor o ya muerto cuando nació el hijo | `parent_out_of_age` | 0 | 0 |
| Dos personas son progenitor e hijo y, además, hermanos, pareja o progenitor e hijo al revés | `two_ties_at_once` | 1 | 1 |
| Una respuesta, una causa o una continuación tienen las fechas al revés | `effect_before_cause` | 3 | 1 |
| Alguien está en dos lugares demasiado lejanos para los días que median (120 km al día, antes de 1850) | `far_apart_at_once` | 3 | 0 |
| Alguien es antepasado de sí mismo | `parentage_circle` | 0 | 0 |
| En una misma causa consta la absolución y la pena, o el indulto y la ejecución | `acquitted_and_punished` | 0 | 0 |
| Se propone que dos fichas quizá son una persona, y el sexo o los años no casan | `maybe_same_but_different` | 5 | 1 |

### Las fuentes no coinciden, y muchas veces eso es historia y no un fallo: 174

| Qué se buscó | Clase | Casos | Mirados |
|---|---|---|---|
| Dos padres o dos madres, y a los dos los nombra una fuente | `two_parents_written` | 7 | 0 |
| Alguien da a una persona o a un colectivo el nombre de un grupo, y otra voz lo niega | `name_given_and_denied` | 117 | 0 |
| Las fuentes dan más de una fecha, lugar o clase para un suceso | `event_versions_differ` | 50 | 0 |

### Algo se apoya en menos de lo que parece: 2.478

| Qué se buscó | Clase | Casos | Mirados |
|---|---|---|---|
| Proponemos un progenitor para alguien, y una fuente escribe otro con otro nombre: hay que volver a mirar la propuesta | `proposed_parent_beside_another` | 4 | 3 |
| Un progenitor que la fuente nombra solo por el nombre de pila y nuestra propuesta de quién era constan como dos personas: no hay que contarlas dos veces | `parent_entered_twice` | 21 | 20 |
| Una cifra de probabilidad sin ninguna razón escrita | `estimate_without_reasons` | 251 | 0 |
| Una persona tiene el nombre de un grupo solo porque lo deducimos nosotros | `group_only_from_us` | 969 | 0 |
| Un suceso consta como establecido, y aquí nadie ha leído su documento: solo un catálogo, un índice o un estudio | `established_second_hand` | 916 | 0 |
| Consta la muerte de una persona, y solo la apoya una acusación, una orden, una sentencia, un dicho o una deducción | `death_not_stated` | 275 | 0 |
| Una afirmación que solo descansa en lo que mostró un buscador | `only_a_search_result` | 5 | 0 |
| Una afirmación consta como apoyada por las palabras de su documento, y no consta que esas palabras sean del documento | `words_not_of_the_document` | 37 | 0 |
| Una cita que nuestro informe pone bajo la referencia de otro documento | `quotation_of_another_document` | 0 | 0 |

Qué resultó de los casos mirados:

| Resultado | Casos |
|---|---|
| probablemente explicado | 31 |
| sin resolver | 7 |
| explicado | 6 |
| las fuentes no coinciden | 6 |

Lo que no se busca, y por qué:

- **Dos oficios a la vez.** Mucha gente tenía dos oficios, y los papeles nombran uno u otro. La lista sería casi toda ruido.
- **Una orden dada por cumplida.** La base ya los distingue (`reality` en los sucesos, `state` en las penas). Si quien leyó los confundió, solo se ve en el documento.
- **Dos lecturas que coinciden y están mal.** Ningún programa puede verlo. Solo lo enseña el documento.

## Cómo usarla en una investigación

- Tome cada afirmación como una pista hacia su documento, con la signatura en la mano. Cite el documento, no la base.
- Junto a cualquier recuento, diga en qué se apoya. `python3 tools/uncertainty.py view` escribe una vista, `v_evidence_profile`, con la que se puede volver a contar solo con lo leído en la imagen, o solo con lo que afirma una fuente.
- Si una conclusión cambia al quitar nuestras deducciones, es una deducción nuestra y no un hallazgo.
- No es una muestra de ninguna población. Ver [de dónde vienen los datos](PROVENANCE.es.md) y [qué falta](BLANK_SPACES.es.md).
