# Una sola pasada por cada texto

*[In English](READING_PASS.md)*

Quien lee un texto rellena, en la misma pasada, todo aquello sobre lo que el texto dice algo: todas las tablas, y también la descomposición del texto en quién dice qué. Así nadie tiene que volver al archivo para rellenar una tabla.

*Óscar, dueño del proyecto, puso esta regla el 28 de diciembre de 2026. Hasta ese día solo se habían descompuesto 72 textos. Las guías no lo pedían y ninguna comprobación lo notó.*

## Cómo se hace

1. Lee el texto y escribe el informe, como dice [read-a-document.md](../prompts/read-a-document.md).
2. Recorre [las preguntas](#las-preguntas) con el texto delante. Cada una dice qué tablas rellena. Anota lo que encuentres en la misma carpeta: el lote, `arguments.json`, `works.json`, `sayings.json`.
3. Descompón el texto ([cómo](SAYINGS.es.md)). Cada pasaje se descompone o se deja fuera con un motivo.
4. Escribe las respuestas en `pass.json`. Esta orden imprime uno para terminar, con "filled" donde ya has anotado algo y "?" donde todavía tienes que mirar:

       python3 tools/check_pass.py --start contributions/<area>-<tema>-NN > contributions/<area>-<tema>-NN/pass.json

5. Ejecuta `python3 tools/check_batch.py contributions/<area>-<tema>-NN`, que comprueba también la pasada. Si la carpeta solo tiene `works.json`, ejecuta `python3 tools/check_pass.py` sobre ella. También avisa cuando otra carpeta ha descompuesto, o ha dejado fuera, el mismo pasaje.

**Se responde después de mirar, y nunca para contentar al programa.** No conviertas todos los "?" en "nothing" de una vez. La comprobación ve si hay respuesta. No puede ver si es verdad.

## Las respuestas

| Respuesta | Significado |
| --- | --- |
| `"filled"` | El texto dice algo sobre esto, y se ha anotado |
| `"nothing"` | Has mirado, y el texto no dice nada sobre esto. Es una respuesta, y es útil: así una tabla vacía se distingue de otra que nadie ha mirado |
| `{"not_done":"why"}` | Has leído el texto y no has buscado esto. En un texto nuevo solo puede responderse así en `judged`, porque necesita dos lectores que no hayan visto las respuestas del otro. Si otra cosa no puede hacerse, lee menos textos y termina cada uno |

"Nothing" habla de la parte leída. Lo que no se leyó se dice en el informe y en `readings`.

## Qué puede quedar fuera de la descomposición

Cada pasaje con palabras del texto se descompone, o está en `left_out` con uno de estos motivos. Las palabras de un archivero o de un estudioso no cuentan.

| `why` | Cuándo |
| --- | --- |
| `no_statement` | Ahí nadie dice nada: un encabezamiento, una fecha, una dirección, una firma, un número de página |
| `list` | Una línea de un padrón, un censo o un inventario. Todas dicen lo mismo de otra persona, así que se descomponen el encabezamiento y una línea. `like` nombra ese pasaje |
| `repeated` | Las mismas palabras otra vez: otra copia, otra lectura, una fórmula que vuelve. `like` nombra el pasaje que se descompuso |
| `illegible` | Demasiado dañado o dudoso para saber quién dice qué |

"Es largo", "no es interesante" y "no hubo tiempo" no son motivos. Una fórmula corta en la que alguien ordena, jura o niega algo es una declaración, así que se descompone.

## `pass.json`

Va en la carpeta de la contribución. [El ejemplo](../contributions/example-area/pass.json) está completo, con su [informe](../contributions/example-area/report.md) y su [texto descompuesto](../contributions/example-area/sayings.json).

```json
{"schema":1,"batch":"<area>-<tema>-NN","created_by":"…","created_on":"2026-12-29","reports":["<area>-<tema>-NN/report.md"],
 "texts":[{"sources":["F-…"],"read_on":"2026-12-29",
   "answers":{"words":"filled","rules":"nothing","judged":{"not_done":"It needs a second reader"}},
   "left_out":[{"passages":["T-…","T-…"],"why":"list","like":"T-…"}]}]}
```

| Campo de un texto | Significado |
| --- | --- |
| `sources` o `works` | Los documentos, o las obras literarias. Varios pueden compartir respuestas solo si son verdad de cada uno: por ejemplo, diez asientos de un mismo libro |
| `read_on`, `reader` | Cuándo, y quién, si no es `created_by` |
| `answers` | Una para cada pregunta de la lista, sin que falte ninguna |
| `left_out` | Los pasajes que no se descomponen: `passages`, `why`, `like`, `note_en` |
| `note_en` | Lo que deba saber quien lea después |

Los documentos, pasajes, obras y personajes que aún esperan no tienen todavía identificador en la base. El programa sabe cuál recibirá cada uno, y lo imprime junto a su clave:

    python3 tools/check_pass.py --ids contributions/<area>-<tema>-NN

`sayings.json` y `pass.json` usan esos identificadores, así que un documento o una obra nuevos pueden venir con su texto descompuesto en la misma carpeta. El identificador de un pasaje sale de sus palabras: si corriges el pasaje, vuelve a imprimir la lista.

## Las preguntas

Esta lista se hace a partir de `pipeline/tools/reading_pass.py`, y se cambia allí.

<!-- questions -->

### Para un documento

| Apartado | Pregunta | Tablas |
|---|---|---|
| `words` | ¿Qué dice el texto, palabra por palabra? ¿Qué se leyó y qué no? | `sources`, `readings`, `passages`, `passage_locations`, `passage_links` |
| `paper` | ¿Quién escribió el documento, lo pidió, lo publicó o lo guarda? | `source_makers` |
| `about_paper` | ¿Dice alguien que el documento es copia, falso o de otra fecha? ¿Qué documentos cita o en cuáles se apoya? | `source_remarks`, `primary_sources` |
| `people` | ¿Quién aparece, con nombre o descrito, también testigos, escribanos, vecinos o niños, y con qué nombres? | `actors`, `names`, `records`, `entities` |
| `life` | Nacimiento, bautismo, edad, matrimonio, muerte; ¿de dónde vienen y de dónde son vecinos? | `claims` |
| `journeys` | ¿Dónde vivieron, estuvieron, fueron o pasaron, en qué orden, cuánto tiempo y por qué? | `claims` |
| `kin` | ¿Quién es padre, madre, cónyuge, hijo, padrino o tutor de quién? ¿Quién vive con quién? | `claims` |
| `ties` | ¿Quién es amo, patrono, maestro o socio de quién, a quién acusa, con quién se le liga? | `claims` |
| `work` | ¿En qué trabajan? ¿Qué otros oficios se nombran? | `claims`, `claim_trades` |
| `goods` | ¿Qué sumas, precios, jornales, deudas, casas y bienes, y quién paga? | `claims`, `money` |
| `body` | ¿Lengua, aspecto, ropa, salud, costumbres, vivienda, hambre, si firman o leen? | `claims`, `claim_codes` |
| `group_names` | ¿Qué nombre de grupo se da a quién, quién lo da y con qué palabra? ¿Lo rechaza alguien? ¿Con qué motivo? | `claims`, `event_groups` |
| `group_basis` | ¿Qué hace que alguien sea uno de ellos, para quien habla? ¿O nadie lo dice? | `group_bases`, `basis_readings` |
| `group_traits` | ¿Qué se dice que son o hacen quienes llevan el nombre? ¿Lo niega alguien? | `group_attributes` |
| `group_follows` | ¿Qué debe seguirse, o se ordena, por llevar el nombre? | `group_consequences` |
| `gender` | ¿Qué liga el texto a ser mujer u hombre? | `claims`, `event_impacts` |
| `events` | ¿Qué pasó, dónde y cuándo, quién intervino y cómo? ¿Hay dos versiones? ¿Sale alguien de la esclavitud o del cautiverio, y de qué modo? ¿Muere alguien mientras lo tienen encerrado? | `events`, `versions`, `claims` |
| `effects` | ¿Qué cambió cada decisión o suceso para un grupo? ¿Tuvo efecto en otro lugar? | `event_impacts`, `claims` |
| `case` | ¿Quién lo empezó y qué se jugaba? ¿Cargo, ley aplicada, prueba, amenaza, decisión, final, pena, daño? | `claims`, `offences`, `outcomes`, `penalties`, `harms` |
| `rules` | ¿En qué leyes, privilegios o costumbres se apoya alguien? | `rules_invoked` |
| `sizes` | ¿Cuántas personas, casas, lugares o días? | `measures`, `claims` |
| `institutions` | ¿Qué juzgado, consejo o parroquia hizo qué, por medio de qué oficio? ¿Qué podía hacer y de quién dependía? | `actors`, `names`, `institution_acts`, `institution_powers`, `institution_relations` |
| `places` | ¿Qué otro nombre tiene aquí un lugar, cómo está escrito, y de qué era parte o de quién dependía? | `place_names`, `place_relations`, `claims` |
| `time` | ¿Cuenta el documento los días o los años de otra manera? ¿Se dijo mucho después del hecho? | `claims` |
| `links` | ¿Qué suceso o afirmación sigue, responde, revoca, repite o contradice a otro? | `claims`, `claim_links` |
| `testimony` | ¿Quién declara, por quién, a quién se lo oyó, en qué acto, y hablaba con libertad? | `claims` |
| `arguments` | ¿Qué razones se dan a favor o en contra, y quién las contesta? | `argument_texts`, `arguments`, `argument_links` |
| `sayings` | Descompuesto: ¿quién dice qué a quién, dentro de las palabras de quién, y lo afirma, lo niega, lo pregunta o lo ordena? | `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words` |
| `questions` | ¿Qué preguntas se hacen y cómo se responde a cada una? ¿Hay algún silencio? | `question_replies` |
| `implied` | ¿Qué dan a entender las palabras sin decirlo? ¿Qué dejan abierto? | `interpretations`, `unknowns` |
| `voices` | ¿Quién es cada voz, en las dos lenguas? Si habla de varios grupos, ¿de qué lado está en cada uno? ¿Su sexo, rango y medio de vida? | `voices`, `voice_sides`, `voice_people`, `profiles` |
| `judged` | ¿Tiene quien habla poder sobre aquellos de quienes habla? ¿Les favorecen las palabras? ¿Bajo qué grupo e idea va cada frase? | `judgements`, `phrase_groups`, `trait_ideas` |
| `doubts` | ¿Quién puede ser la misma persona? ¿Qué lugar, lazo o lectura es dudoso, y qué otra cosa podría ser? | `claims`, `place_readings` |
| `no_field` | ¿Qué cuenta el texto que no tiene campo? | `claims` |

### Para una obra literaria

| Apartado | Pregunta | Tablas |
|---|---|---|
| `words` | ¿Qué dice el texto, palabra por palabra? ¿Qué se leyó y qué no? | `work_editions` |
| `sayings` | Descompuesto: ¿quién dice qué a quién, dentro de las palabras de quién, y lo afirma, lo niega, lo pregunta o lo ordena? | `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words` |
| `questions` | ¿Qué preguntas se hacen y cómo se responde a cada una? ¿Hay algún silencio? | `question_replies` |
| `implied` | ¿Qué dan a entender las palabras sin decirlo? ¿Qué dejan abierto? | `interpretations`, `unknowns` |
| `voices` | ¿Quién es cada voz, en las dos lenguas? Si habla de varios grupos, ¿de qué lado está en cada uno? ¿Su sexo, rango y medio de vida? | `voices`, `voice_sides`, `voice_people`, `profiles` |
| `judged` | ¿Tiene quien habla poder sobre aquellos de quienes habla? ¿Les favorecen las palabras? ¿Bajo qué grupo e idea va cada frase? | `judgements`, `phrase_groups`, `trait_ideas` |
| `the_work` | ¿Qué obra es, de quién, de qué clase, y dice ser verdad? | `works` |
| `characters` | ¿Quién aparece, y lo presenta la obra como real? | `characters` |
| `episodes` | ¿Qué pasa, en qué orden y dónde? | `episodes` |
| `portrayals` | ¿Qué se dice de alguien por el grupo, o del grupo, y quién lo dice? | `portrayals` |
| `portrayed_traits` | ¿Qué rasgos se dan al grupo y cuáles se niegan? | `portrayals` |
| `portrayed_basis` | ¿Qué hace que un personaje sea del grupo, para quien habla? | `portrayals` |

<!-- end -->

## Los textos leídos antes

No están mal, y no hay que rehacer nada en ellos para seguir con lo nuevo. Nadie les hizo estas preguntas, y la base lo dice en vez de suponer:

- `v_reading_pass` tiene una fila por cada texto y pregunta. La respuesta es `filled`, `nothing`, `not_done`, o `not_asked` si nadie ha respondido. `not_asked` no dice que una tabla esté vacía para ese texto: puede haberse anotado algo antes de que existiera la pregunta.
- `v_passages_apart` cuenta, para cada texto, los pasajes descompuestos, los que se dejaron fuera y los que faltan.

Quien vuelva a un texto antiguo por cualquier motivo hace la pasada entera y escribe su `pass.json`. Sobre los textos antiguos la comprobación da avisos y no errores, porque pueden hacerse poco a poco. **De una tabla vacía no se saca ninguna cifra sin mirar antes estas dos vistas.**

## Cuando el modelo crece

Una tabla nueva, un bloque nuevo del lote, un predicado nuevo o un campo nuevo de una afirmación o de un suceso entra en esta lista **en la misma propuesta de cambio** que lo crea. Si no, las pruebas se detienen. Hay dos casos:

- **Cabe en una pregunta que ya está.** Se añade a esa pregunta. Si ahora la pregunta abarca más que antes, se dice en la propuesta: un "nothing" anterior a ese día no buscó lo nuevo.
- **Necesita una pregunta nueva.** Se añade. Para todos los textos leídos antes, `v_reading_pass` responde `not_asked` al momento, y esa es la lista exacta de lo que habría que volver a leer. La propuesta dice cuántos textos son y si sus informes bastan para responder.

Las tablas que nadie rellena a partir de un texto, porque las hace el programa o porque son de una comprobación posterior, están en el mismo archivo, cada una con su motivo.
