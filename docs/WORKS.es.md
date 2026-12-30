# Cómo se registran las obras literarias

*[In English](WORKS.md)*

Una novela, una comedia o una canción puede hablar de gitanos, judíos o chuetas, inventar a algunos y contar lo que se les hace. El libro es un documento de la base como cualquier otro. Sus personajes y sus escenas no son personas ni sucesos, y esta página explica cómo se guardan, en un nivel propio.

*Lo pidió Óscar, dueño del proyecto, el 26 de diciembre de 2026. El primer archivo es [literatura-gitanos-judios-chuetas-01](../contributions/literatura-gitanos-judios-chuetas-01/report.md).*

## Siete reglas

1. **Nadie inventado se cuenta nunca como real.** Un personaje no es una persona de la base y un episodio no es un hecho. Tienen tablas e identificadores propios (`CH-`, `EP-`). Ninguna cifra, mapa o red de personas o de hechos puede leerlos.
2. **Una obra prueba lo que se escribió, no lo que pasó.** Una novela de 1613 muestra lo que se podía imprimir sobre los gitanos en 1613. No muestra lo que hacían los gitanos.
3. **Primero, las palabras exactas.** Cada cita está letra por letra en un pasaje, y cada pasaje en el informe, con su página, su imagen y su edición.
4. **Hay que decir quién habla.** El autor, el narrador y un personaje son tres voces. Lo que dice un personaje no es lo que pensaba el autor.
5. **Una persona real dentro de una ficción va aparte.** Se escribe `real_person` con su identificador, `P-…` o, si el personaje es un grupo, el `C-…` de un colectivo concreto, solo si el texto lo hace seguro, y se dice quién la identifica y con qué seguridad. Lo que la obra cuenta de ella nunca pasa a su ficha, y señalar un colectivo no dice nada de quienes lo forman. Un pueblo entero no es un colectivo: va en `groups`.
6. **El número de citas no mide nada.** Estas obras se escogieron porque hablan de un grupo.
7. **Derechos.** Una obra de dominio público se puede citar por extenso. De una obra con derechos se toman la referencia, los datos y citas breves con su página. No se copian las notas de una edición moderna.

## El nivel del discurso

`discourse` dice en qué ámbito se usaron las palabras. Es la misma lista para todas las tablas que la necesiten.

| Código | Ámbito |
|---|---|
| `legal` | Los tribunales y la creación de normas generales: leyes, peticiones a las Cortes, ordenanzas |
| `administrative` | La corona y sus oficiales ante un caso concreto |
| `religious` | Sermones, catecismos, escritos de la Iglesia |
| `scholarly` | Estudios y tratados |
| `press` | Prensa y debate público, también folletos |
| `literary` | Novelas, cuentos, teatro, poemas, cuadros de costumbres |
| `oral` | Canciones, dichos y cuentos que pasan de boca en boca |
| `private` | Cartas y documentos que no eran para otros |

Es el ámbito de las palabras. No es el oficio de quien habla ni el tipo de libro donde las leemos. El aviso de un juez en un periódico es `legal`. Si un texto se usó de verdad en dos ámbitos, se registran dos textos.

## Las seis tablas

### `works`: las obras

`title`, `part_of`, `author`, `form` (`novel` `short_novel` `tale` `play` `poem` `song` `sketch` `essay` `other`), `language`, `written`, `first_printed`, `dates_note_es`, `groups`, un resumen en español y en inglés, y además:

| Campo | Qué guarda |
|---|---|
| `truth` | `fiction`, `presented_as_true` (la obra dice que ocurrió) o `mixed` |
| `read`, `read_note_es` | `whole`, `part` o `not_opened`, y qué se leyó exactamente |
| `refers_to` | Las fichas de la base de las que trata la obra, cada una con su razón |

### `editions` y `passages`: las ediciones y los pasajes

El ejemplar que se abrió: lugar, imprenta, año, enlace y cómo se encuentra una página entre las imágenes. `edition_kind` es `first`, `later`, `collected`, `facsimile`, `modern` o `unknown`. Un pasaje da la página (`page`), la imagen (`image`) y el texto (`text`). `read_from` es `image` u `ocr`, y `ocr` quiere decir que nadie ha mirado todavía la imagen. Si de una edición solo se usó el texto, `image` es 0.

El programa hace un documento de cada edición, por su enlace: una fila de `sources`, con el `type` que da `form` y con `role` = `literature`. Si `discourse` no es ni `literary` ni `oral`, ninguna regla sabe qué es: se escribe `role` en la edición (`of_the_time`, `study`…), como en los `sources` de un lote. Los pasajes van a `passages`, con todos los demás. Así un libro cuenta una vez, aunque se lean en él varias obras, y una obra leída en dos libros es una obra en dos documentos. No hay que hacer nada para esto: las obras se entregan como dice esta página. En las tablas públicas la edición es `work_editions`, con `source_id` para su libro, y `work_passages` es una vista.

**Un libro también puede ser fuente de hechos**, como las notas de quien recogió las canciones. Entonces se nombra en los `sources` de un lote, con el mismo enlace, y esas palabras se copian allí como `passages`. Si la obra se presenta como inventada, ninguna afirmación puede apoyarse en sus palabras, y la construcción se detiene. Si es `presented_as_true` o `mixed`, quien lee puede unir una afirmación a uno de sus pasajes (`WP-…`) con un `link` que dé la razón.

### `characters`: los personajes

| Campo | Qué guarda |
|---|---|
| `name`, `other_names`, `sex`, `age` | Como los da la obra. Quien no tiene nombre lleva una descripción |
| `kind` | `fictional`; `real_person_in_fiction`, alguien que existió, tal como lo imagina la obra; `presented_as_real`, si la obra habla de alguien que existe o existió, como quien cuenta su propia vida o la gente que encuentra en un viaje; o `unclear`, si la obra no permite saberlo. `presented_as_real` es lo que la obra afirma, y no prueba nada: la prueba va en `real_person` y su fundamento. Una obra que dice contar cosas verdaderas puede tener también un personaje que da por inventado |
| `groups` | Cada grupo con la palabra usada (`word`), quién la dice y el pasaje. Nadie recibe un grupo por un apellido, un oficio o una suposición |
| `turns_out_es`, `turns_out_en` | Lo que la obra revela al final |
| `real_person`, `real_person_basis_es` | Véase la regla 5 |

### `episodes`: los episodios

Lo que pasa en la obra, en un orden: `what_es`, quién lo hace (`by`), a quién (`to`) y `acts`, con los mismos códigos que los hechos de la base (`mechanism`). Así se puede comparar el trato inventado con el real sin mezclarlos.

`place` es el nombre que da la obra. `place_kind` es `real`, `invented` o `not_located`. Solo un lugar real lleva `place_id`. `place_role` es `set_there` (pasa allí) o `told_of` (se cuenta que pasó allí). `story_time` es el tiempo dentro de la historia, nunca la fecha de la obra.

### `portrayals`: lo que se dice

Una cosa que la obra dice de alguien por su grupo, o del grupo.

| Campo | Qué guarda |
|---|---|
| `words`, `passage` | Las palabras exactas y dónde están |
| `voice_in_work` | `author`, `narrator`, `character`, `stage_direction` (acotación), `lyric` (letra de una canción), `quoted_text` (texto citado dentro de la obra) |
| `speaker`, `about` | Qué personajes. `speaker_es` si quien habla no tiene ficha |
| `group_named`, `race_word` | El nombre usado y la palabra «raza» o sus formas, como están escritos. Vacíos si no están |
| `name_use` | Qué se hace con el nombre, y solo con el nombre: `applied` (se aplica a otros), `claimed` (se dice de uno mismo), `denied` (se niega), `given_up` (se abandona), `mocked` (se burla de él), `replaced` (se pone otra palabra en su lugar), `forbidden` (alguien prohíbe la palabra) o `untouched` (estas palabras no lo tocan) |
| `attributes` | Lo que va atado al nombre: véase más abajo |
| `bases` | Lo que hace a alguien del grupo, para quien habla: véase más abajo |
| `gist_es`, `gist_en` | Una frase sencilla |
| `sure`, `found_by` | De 1 a 3, y cuántos lectores independientes la encontraron |

#### El nombre y lo que va atado a él

Negar un nombre y negar lo que se dice de quien lo lleva son dos cosas distintas. Cuando Preciosa dice «no somos ladronas», se sigue llamando gitana. Lo que niega es el robo. Por eso `name_use` es `claimed`, y la negación va en `attributes`.

Cada entrada de `attributes` lleva:

- `what_es`, `what_en`: el atributo, en pocas palabras sencillas.
- `words`: las palabras exactas, dentro de `words` de la cita.
- `stance`: `affirmed` (lo afirma), `denied` (lo niega), `mocked` (se burla de ello) o `reported` (cuenta que otros lo dicen, sin hacerlo suyo). Es siempre lo que hace quien habla, no lo que pensamos nosotros.
- `of_whom`: de `all` (todo el grupo), `not_all` (no de todos) o solo de `these` (estas personas). Es obligatorio cuando se niega algo. «No todas somos malas» es `not_all`: concede que algunas lo son.
- `note_es`: una duda, o lo que solo se da a entender.

Una cita sin `attributes` no ata nada al nombre en las palabras copiadas.

#### Qué hace a alguien del grupo

`bases` dice por qué razón decide quien habla quién es del grupo: ascendencia, sangre, raza, religión, oficio, modo de vida y demás. Tiene los nombres y las reglas de `group_bases`, que hace lo mismo con los documentos reales ([cómo](EXTRACTION_GUIDE.md)). Así se pueden comparar los dos niveles sin mezclarlos.

Cada entrada lleva `basis` (un código de `grounds`), `words` (exactas, dentro de `words` de la cita), `told` (`stated`: dicho; `in_the_name`: en el nombre; `inferred`: deducido), `use` (`defines`: define; `sign`: señal; `proof`: prueba; `against`: en contra; `supposed`: solo supuesto; `rejected`: rechazado), `sure` (de 1 a 3) y `note_es`, que es obligatoria cuando algo se deduce.

`race` y `blood` se ponen solo cuando las palabras dicen *raza*, *casta*, *semita* o *sangre*, o las mismas palabras en la lengua de la obra, como *race* y *sang* en francés. La palabra se guarda como está escrita, y nunca con el sentido de hoy. Un atributo es cómo se dice que son. Una base es lo que los hace del grupo. Las mismas palabras pueden ser las dos cosas: «son en ellos como acidentes inseparables».

`leads` guarda lo que se vio y no se leyó. `corrections` guarda cada valor cambiado: `table`, `record`, `field`, `before` (antes), `after` (después), `reason_es` y `on` (el día).

## En la base de datos

Cada archivo llena `works`, `work_editions`, `characters`, `episodes` y `portrayals`, y pone sus libros en `sources` y sus palabras en `passages` y `passage_locations`. Los campos se llaman como en esta página, con estas diferencias: una clave pasa a ser un identificador (`work_id`, `edition_id`, `passage_id`, `speaker_id`, `real_actor_id`, y también `real_person_id` si es una persona), una lista de claves pasa a ser una lista de identificadores (`by_ids`, `to_ids`, `about_ids`, `passage_ids`), y `order` es `story_order`. `leads` se queda en el archivo. Si un personaje tiene `real_person_id`, en la ficha de esa persona no cambia nada.

## Cómo se añade un archivo

Se escriben `contributions/<area>-<tema>-NN/works.json` y un `report.md` con todos los pasajes. Después se ejecuta:

    python3 tools/check_works.py contributions/<area>-<tema>-NN

Tiene que dar 0 errores. Comprueba las citas, los códigos, los lugares y que nadie se mezcle con otra obra. No puede saber si quien habla o el resumen están bien. **Hay que comprobar a quién se le habla**: en el primer archivo dos citas se habían dado a otra persona, y solo se vio al volver a leer la página.

**La obra se lee en una sola pasada.** En la misma carpeta van `sayings.json`, con cada pasaje descompuesto en quién dice qué ([cómo](SAYINGS.es.md)), y `pass.json`, con una respuesta para cada pregunta que se hace a una obra literaria ([cómo](READING_PASS.es.md)). Nombran los pasajes, personajes y retratos con los identificadores que imprime `python3 tools/check_pass.py --ids contributions/<area>-<tema>-NN`. Después se ejecuta `python3 tools/check_pass.py contributions/<area>-<tema>-NN`.

Lo que este registro todavía no tiene está en el informe del primer archivo: quién escucha, cómo se describen los cuerpos y las lecturas de lo que hace una escena.
