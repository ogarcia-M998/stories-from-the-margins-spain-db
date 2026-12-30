# Cómo se registran los argumentos

*[In English](ARGUMENTS.md)*

Un documento puede llamar a alguien gitano, esclava o vaquero. También puede dar **razones**: esta gente no tiene oficio, aquella mujer nació libre, quien tiene un esclavo debe mostrar los papeles. Esta página explica cómo guarda la base esas razones, quién las dio y quién las contestó.

*El dueño del proyecto aprobó estas cuatro tablas el 25 de diciembre de 2026. El primer archivo es [argumentos-ocho-documentos-01](../contributions/argumentos-ocho-documentos-01/report.md).*

## Seis reglas

1. **Todo argumento es de alguien.** Nunca es un hecho sobre una persona o un grupo. ‹No tienen oficio› significa que lo dijo un fiscal.
2. **Un argumento no pone etiquetas.** Nadie pasa a ser de un grupo porque alguien usara a su favor o en su contra un argumento sobre ese grupo.
3. **Primero, las palabras exactas.** Cada argumento lleva palabras que están letra por letra en el documento. La paráfrasis solo ayuda a leerlas.
4. **Un hueco se queda como hueco.** Si el documento no dice quién habló, por quién o por qué, el campo queda vacío o dice `not_stated`.
5. **El número de argumentos no mide nada.** Un pleito largo tiene muchos y una carta breve tiene pocos. El recuento no dice si algo era fuerte, común o cierto.
6. **Una lectura es una propuesta.** Lo que un argumento *hace* se guarda aparte de lo que *dice*, con el nombre de quien lo propone. Solo una persona puede aceptarla.

## Las cuatro tablas

### `argument_texts`: una ocasión en que alguien habla

Un pleito suele tener varios textos: una demanda, una respuesta, una sentencia. Una petición que ocupa dos páginas, o que está copiada dos veces, es un solo texto.

| Campo | Qué guarda |
|---|---|
| `source`, `images` | El documento y las imágenes donde está |
| `speaker`, `speaker_persons` | Quién habla, con su nombre o una descripción, y sus fichas en la base |
| `composed_by` | Quién eligió las palabras: `party` (la persona interesada, también ante notario), `lawyer` (abogado o procurador), `authority` (autoridad), `not_stated` (no se dice) |
| `reaches_us` | `copied` (el texto mismo está ahí), `retold` (lo cuenta otro: ‹dixo que…›) o `not_stated` |
| `for_whom`, `to_whom` | En nombre de quién y a quién |
| `kind` | `petition` petición, `claim` demanda, `answer` respuesta, `reply` réplica, `appeal` apelación, `ruling` sentencia, `order` orden, `letter` carta, `report` informe, `statement` declaración, `deed` escritura, `testament` testamento, `power_of_attorney` poder |
| `date`, `place` | Cuándo y dónde |
| `answers` | Los textos a los que contesta o sobre los que decide |
| `reasons` | En las decisiones leídas enteras: `given` (da razones) o `none_given` (no las da). Si lo que leímos es una edición o un resumen que las quita, `left_out_by_edition`, y en la nota, qué edición. Una decisión sin razones se registra así, y nadie adivina la razón |
| `discourse` | En qué ámbito se usaron las palabras: `legal` `administrative` `religious` `scholarly` `press` `literary` `oral` `private`. [La misma lista](WORKS.es.md#el-nivel-del-discurso) que para las obras literarias. Nunca se deduce del tipo de fuente: queda vacío hasta que alguien lee el texto para eso |
| `discourse_sure`, `discourse_why_es`, `discourse_why_en` | Lo claro que está ese ámbito, de 1 a 3, y por qué. Van siempre con `discourse` |
| `asks_es`, `asks_en` | Qué pide |

### `arguments`: una razón, afirmación, negación, petición u orden

Se apoya en que alguien pertenece a un grupo, o en lo que se sigue de ello, y se podría contestar por separado. Dos razones que se pueden contestar por separado son dos argumentos.

| Campo | Qué guarda |
|---|---|
| `text`, `source`, `image`, `words` | Dónde está, y las palabras exactas |
| `gist_es`, `gist_en` | Una paráfrasis en una frase sencilla |
| `group_named` | El nombre que usa el texto, como lo escribe. Vacío si no nombra a ninguno |
| `kind` | En qué se apoya: `origin` (nacimiento, familia, patria), `character` (costumbres, lengua, modo de vida), `comparison` (comparación), `harm` (peligro o daño, que sufren o que hacen), `status` (libre, esclavo, vecino, cuerpo reconocido o no), `right` (costumbre, posesión, título, prueba, ley), `worth` (honra, religión como mérito), `measure` (qué hay que hacer), `motive` (por qué lo hace alguien) |
| `side` | `for` (a favor) o `against` (en contra) de aquellos a quienes se aplica el nombre, en ese conflicto. O `neither` (ninguno), o `unclear` (no está claro) |
| `act` | `states` (afirma, también si niega), `doubts` (duda), `asks` (pide), `orders` (manda) |
| `even_if` | `true` si se dice solo como suposición: ‹aunque fuera gitano›. Nunca es una confesión |
| `sure` | De 1 a 3: cuánto se ve que las palabras dicen eso |
| `found_by` | 1 o 2: cuántos lectores independientes lo encontraron |
| `differences` | Donde dos lectores no coincidieron, las dos respuestas |

### `argument_links`: quién contesta a quién

Va de un argumento (`from`) a otro (`to`): `answers` (contesta en el mismo punto), `decides_on` (una sentencia u orden lo resuelve), `takes_up` (da otra vez la misma razón, o se apoya en ella). `basis` es `stated` cuando el propio documento dice que uno contesta al otro, e `inferred` cuando lo vio un lector. Ningún enlace puede ir hacia algo que se dijo después.

### `argument_readings`: qué hace un argumento

| Campo | Qué guarda |
|---|---|
| `on` | Los argumentos en que se apoya la lectura |
| `level` | Los tres casos de [lo que dice una palabra y lo que hace](SAYING_AND_DOING.es.md): `document_tells` (lo cuenta el documento), `words_show` (lo muestran las palabras), `cannot_tell` (no se puede saber) |
| `does_es`, `does_en` | Qué hace |
| `against_es` | Qué habla en contra de la lectura |
| `would_disprove_es` | Qué mostraría que es falsa |
| `reader`, `date`, `state` | Quién la propone, cuándo, y si es una propuesta (`proposal`), está aceptada (`accepted`) o rechazada (`rejected`). Para aceptarla o rechazarla, `checked_by` y `checked_on` dicen quién y cuándo |

## Qué va en cada sitio

- **El nombre que se da a alguien** (‹morisca›, ‹vaquero›) sigue siendo una afirmación corriente, con quien lo dijo.
- **Lo que pasó** sigue siendo un acontecimiento.
- **Lo que una fuente argumenta sobre el sexo o el género** ya tiene sitio: la afirmación `gender_reading`. Se usa cuando la fuente habla de una mujer o de un hombre como tales. El argumento se usa cuando la razón se apoya en pertenecer a uno de los grupos. Si hace las dos cosas, se registran las dos.

## Cómo añadir un archivo

Se escriben `contributions/<area>-<tema>-NN/arguments.json` y un `report.md`. El documento y su transcripción tienen que estar ya en la base o en otra contribución. Después se ejecuta:

    python3 tools/check_arguments.py contributions/<area>-<tema>-NN

Un argumento puede responder a otro que está en un archivo distinto. Se nombra con la carpeta y la clave: `argumentos-ocho-documentos-01/1557-a049`.

Tiene que dar 0 errores. Comprueba cada cita letra por letra, cada código, cada enlace y su orden en el tiempo. No puede decir si una paráfrasis es buena. Para eso, un segundo lector trabaja sin ver al primero.

## Qué se probó y cómo funciona

Dos lectores codificaron las mismas páginas sin ver el trabajo del otro, dos veces. En la segunda prueba emparejaron 76 argumentos. Coincidieron en el lado en todos, en `even_if` en el 96 %, en la clase en el 95 % y en el acto en el 89,5 %, justo por debajo del 90 % que se había fijado antes. Por eso se unieron ‹afirma› y ‹niega›. Ese arreglo no se ha probado. Además, a cada lector se le escaparon argumentos que vio el otro: uno llegó al 83 % y el otro al 74 %, por debajo del 75 % fijado. Por eso **un archivo de un solo lector nunca está completo**, y `found_by` dice cuáles vio solo uno.
