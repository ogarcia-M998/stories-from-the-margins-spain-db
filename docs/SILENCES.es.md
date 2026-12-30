# Cómo leer un silencio

*English: [SILENCES.md](SILENCES.md)*

Un campo vacío solo dice una cosa: **nadie apuntó aquí la respuesta**. No dice que el documento calle, y menos aún que aquello no pasara. Esta página separa las clases de silencio y dice dónde se guarda cada una. Para las zonas y los grupos enteros que faltan, ver [BLANK_SPACES.es.md](BLANK_SPACES.es.md).

## Nueve cosas que se parecen

| Qué pasó | Un ejemplo | Dónde se guarda |
|---|---|---|
| **1. Alguien lo niega** | Cayetano Días, en Castellón en 1739, dice que a él y a los suyos los llaman gitanos «impropiamente» | Una afirmación propia, con `stance: denies` y quién la dice. No es un silencio: es una declaración |
| **2. El documento dice que no lo sabe** | «Se ignora su vecindad», en una requisitoria | Una afirmación con las palabras del documento. **No es negarla**: el juez no dice que el hombre no tuviera casa, solo que el juzgado no sabía de ninguna |
| **3. El documento no lo dice** (*no consta*) | Una sentencia que no da razones | `readings.not_found`, empezando por `no consta:`. Para las razones de una decisión leída entera, `reasons: none_given` |
| **4. El documento menciona otro texto y no lo copia** | «Visto el informe del corregidor», y el informe no está | `readings.not_found`, empezando por `se menciona y no se copia:`. Es una pista que seguir, así que conviene decir dónde podría estar |
| **5. Se escribió y se tachó** | Palabras tachadas en un registro o en un borrador | Un pasaje con `position: crossed_out`. Alguien lo escribió y alguien lo retiró. No se omite ni se mezcla con el texto que vale |
| **6. La edición lo quita** | Una recopilación que imprime lo que la ley manda y deja fuera sus motivos | `reasons: left_out_by_edition`, y la edición con su nombre. Nunca `none_given` |
| **7. No lo copiamos** | `[...]` en una transcripción | `transcription_rules`: `gap_skipped` si lo saltamos, `gap_unread` si no supimos leerlo, `gap_damaged` si el papel está roto |
| **8. No lo leímos** | Las imágenes 13 a 39 de un pleito | `readings.images_not_read` |
| **9. No buscamos, o buscamos y no salió nada** | Buscar una palabra en un catálogo | `searches`, con sus límites, cómo se eligió lo que se miró (`chosen_by`) y cuántas unidades se leyeron de cuántas. Si no hay fila, nadie anotó una búsqueda |

Solo las seis primeras tratan del documento. De la 7 a la 9 tratan de nosotros.

## Antes de escribir «el documento no lo dice»

1. **¿Se leyó entero?** Mira `images_read` e `images_not_read` en `readings`. Si la fuente no tiene fila, no sabemos cuánto se leyó.
2. **¿Se leyó en el documento, o en una edición o un estudio?** Mira `method` en la afirmación y `read_from` en el pasaje. Quien editó pudo cortar.
3. **¿Hay un hueco en la transcripción?** Busca `[...]` y `transcription_rules`.
4. **¿Lo preguntó alguien?** Una persona contesta a lo que le preguntan. Si se conoce la pregunta, es una afirmación con `modality: asked`, y `claim_links` une a ella cada respuesta con `answers`. Lo que alguien dice sin que se lo pregunten solo se ve cuando la pregunta está.

```sql
-- Qué se preguntó y qué contestó cada persona
SELECT q.value AS pregunta, p.label AS quien, a.predicate, a.value AS respuesta
FROM claim_links l
JOIN claims q ON q.id = l.other_id
JOIN claims a ON a.id = l.claim_id
LEFT JOIN persons p ON p.id = a.subject
WHERE l.relation = 'answers';

-- Qué se leyó de un documento y qué se buscó en él
SELECT s.shelfmark, r.images_read, r.images_not_read, r.not_found
FROM readings r JOIN sources s ON s.id = r.source_id
WHERE r.not_found IS NOT NULL;
```

## Lo que esto no cubre todavía

- `readings` y `source_remarks` se publican desde la primera versión posterior a la 6.0.52. Antes solo estaban en los archivos de trabajo.
- `not_found` está escrito en una de cada cien lecturas, más o menos, y las anteriores al 26 de diciembre de 2026 no usan los dos comienzos. Un `not_found` vacío quiere decir que nadie lo anotó.
- Ningún pasaje lleva todavía la marca de tachado. Otro proyecto de la misma persona avisa de un caso, en el Archivo de la Corona de Aragón, Cancillería, registro 3974, página 80. Nuestra transcripción no lo recoge, y no hemos vuelto a mirar la imagen.
- Cuánto se copió de un documento se escribe en `readings.copied` (`whole`, `extract`, `summary`, `nothing`), y lo que falta, en `not_copied`. Los dos campos son del 26 de diciembre de 2026: en las lecturas anteriores están vacíos, y eso quiere decir que nadie lo anotó.
