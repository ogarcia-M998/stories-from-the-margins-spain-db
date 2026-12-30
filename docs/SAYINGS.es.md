# Cómo se anota quién dice qué

*[In English](SAYINGS.md)*

*Traducción del original inglés, `SAYINGS.md`, hecha por un sistema de IA y sin revisar por una persona. Si las dos versiones no coinciden, vale la inglesa.*

Un documento puede decir «no era gitano». Alguien lo dice, a alguien, sobre alguien, y lo niega. Esta página explica cómo se descompone un texto para que esas cuatro cosas queden separadas.

*Óscar, dueño del proyecto, lo pidió y lo aprobó el 27 de diciembre de 2026, después de tres pruebas con 22 textos. El primer archivo es [dichos-y-declaraciones-01](../contributions/dichos-y-declaraciones-01/report.md).*

**Es un paso de cada texto nuevo**, sea un documento o una obra literaria, y no un trabajo para después. Cada pasaje se descompone o se deja fuera con uno de cuatro motivos: [Una sola pasada por cada texto](READING_PASS.es.md#qué-puede-quedar-fuera-de-la-descomposición).

## Las partes

| Parte | Qué es | En «el dicho Francisco Hernandez no hera xitano» |
| --- | --- | --- |
| **Dicho** (`sayings`) | Alguien dice algo a alguien. Puede estar dentro de otro | El abogado habla al juez, dentro de una carta real |
| **Declaración** (`statements`) | Una cosa que se puede decir, aparte de quién la dice y de si dice sí o no | Francisco Hernandez / es / xitano |
| **Postura** (`stances`) | Qué hace un dicho con una declaración, con las palabras exactas | El abogado lo **niega**: «no hera xitano» |
| **Marca** (`stance_markers`) | Una palabra que debilita o refuerza una postura | «en caso negado»: contrario al hecho |
| **Interpretación** (`interpretations`) | Lo que un lector deduce y las palabras no dicen. Va firmada | Deja la ley en pie: dice que no le alcanza |
| **Lo que no se sabe** (`unknowns`) | Lo que el texto deja sin respuesta, y por qué | Si dice también «español»: sin decidir |

## Ocho reglas

1. **Nada de esto es una afirmación (`claims`) de la base.** Estas tablas vuelven a leer palabras que ya están en ella. Ninguna cifra las suma a `claims`. Si una postura y una afirmación dicen lo mismo con las mismas palabras, `claim` las une, y son una sola cosa dicha una vez.
2. **Una declaración no es verdad por estar aquí.** Solo es algo que alguien puede afirmar, negar, preguntar u ordenar.
3. **La negación principal va en la postura, y en ningún otro sitio.** «Nadie estaba» es *algunos estaban*, negado. «No todos» es *todos*, negado. Solo vale si la gente y el hecho son los mismos: «ninguno de los testigos» no niega «algunos de los acusados». Las negaciones que van dentro de una palabra o de una expresión se quedan en la declaración: «sin licencia», «se niega», «dejó de».
4. **Una orden no se afirma.** Lo que alguien ordena o pide es `calls_for`. Lo que ordena que no se haga es `forbids`. Las dos dirigen a alguien: no dicen si la cosa es así. «Soltadlo, aunque es culpable» pide la libertad y afirma la culpa.
5. **Nada deducido es una postura.** Ironías, insinuaciones, enlaces que ninguna palabra marca: `interpretations`.
6. **Cada postura enseña sus palabras**, letra por letra, de un pasaje que está en la base.
7. **Los huecos se anotan.** `not_stated` (no consta), `illegible` (ilegible), `undecided` (sin decidir) y `not_read` (no leído) son cuatro cosas distintas.
8. **Cómo responde alguien a una regla es de esas palabras, y nunca de la persona.**

## `sayings.json`

Va en la carpeta de la contribución, con su informe. Si un pasaje no está en la base, va en un lote de la misma carpeta, y una obra literaria va en `works.json` de la misma carpeta. `python3 tools/check_pass.py --ids contributions/<carpeta>` imprime el identificador que recibirá cada pasaje, personaje y retrato: se escriben esos.

| Campo de un texto | Qué significa |
| --- | --- |
| `key` | No se usa nunca más para otro texto |
| `passages` o `work_passages` | Los pasajes de un documento, o de una edición de una obra |
| `readers` | Cuántos lectores lo descompusieron por separado antes de acordarlo. 1 es una respuesta honrada |
| `reader`, `read_on`, `note_en` | Quién firma, cuándo, y qué fue difícil o se dejó fuera |
| `sayings`, `statements`, `stances`, `markers`, `interpretations`, `unknowns` | Las partes |

### Dichos

Empieza un dicho nuevo cuando cambia la voz, quien escucha o la fuerza. Exactamente uno no está dentro de ningún otro: la voz del documento o del narrador, también cuando solo la muestra el encabezamiento (entonces no lleva `words`). Un dicho necesita contenido. «Los amenazan», sin una palabra de la amenaza, es un hecho contado.

- `force`: `tells` (cuenta), `asks` (pregunta), `orders` (ordena), `requests` (pide), `promises` (promete), `threatens` (amenaza), `exclaims` (exclama). Una acusación o una respuesta es `tells`.
- `roles`: `speaker` (habla), `composer` (compuso las palabras), `writer` (las escribió), `for_whom` (en nombre de quién), `addressee` (a quién). `id` lleva a una persona o a un personaje. Si no se nombra a nadie, se escribe "not named".
- `obtained`: cómo se obtuvieron las palabras: `confession` (confesión: a un acusado le hacen hablar de sí mismo), `inquiry` (averiguación: un testigo), `examination` (examen: se pone a prueba lo que alguien sabe o hace), `unasked` (por iniciativa propia), `not_stated`. Una vez en cada texto, en el primer dicho de la persona de quien se obtuvieron. Una orden o un poema no llevan ninguno.
- `answers`: la clave del dicho al que este responde. Véase [Preguntas y respuestas](#preguntas-y-respuestas).
- `voice`: `yo`, `we_group` (nosotros, un grupo), `we_office` (el nos de un rey o de un tribunal), `nobody` (nadie).

### Declaraciones

`subject`, `relation` y `object`, en inglés. Los nombres, y las palabras que clasifican a la gente (gitano, agote, negre), se quedan como están escritos. Una declaración por cada verbo o cualidad. Dos palabras para un hecho hacen una; dos hechos hacen dos.

| `kind` | Prueba, en este orden | |
| --- | --- | --- |
| `called` | Las palabras dicen qué nombre tiene, usa o recibe alguien: «se dizen Egipçianas», «si te llamaras Camborio» | es |
| `classed` | Se pone a alguien en una clase de gente: un pueblo, una fe, un estamento, un color. «No hera xitano», «ni legítimo Camborio» | es |
| `becomes` | Pasa a ser, empieza o deja de | hace |
| `undergoes` | Le ocurre algo al sujeto | hace |
| `acts` | El sujeto hace, dice o se comporta | hace |
| `tied` | Se le sitúa respecto a alguien o algo: hijo de, vive en, tiene un cargo, es miembro de una cofradía | es |
| `like` | Cómo es: una cualidad, una condición, un estado de ánimo | es |
| `link` | Une dos declaraciones | |
| `unclear` | Ninguna encaja, o encajan dos por igual | |

- `holds`: una sola respuesta, la primera que muestren las palabras, en este orden. Si muestran otra más, va en `pieces`.
  1. `by_nature` (por naturaleza): un rasgo o un hecho presentado como nacido, inseparable o destinado: «nacieron en el mundo para ser ladrones».
  2. Cuántas veces: `once` (una vez), `often` (a menudo). «Roban de noche» es `often`, y no `by_nature`: una costumbre no es un rasgo de nacimiento.
  3. Cuánto dura: `for_now` (por ahora), `lasting` (duradero). Si el texto da un final («hasta oy que lo confiesa»), es `for_now`. La descendencia es `lasting`: de una persona o una familia es `tied`, y de un pueblo («de raza de agotes») es `classed`.
  4. `not_said` (no se dice): ninguna, o habría que argumentarla. «Nunca» es de la negación, y aquí no dice nada.
- `norm`: solo si el texto *cuenta* una regla. Una orden que alguien da no lleva ninguna.

| `norm` | El texto cuenta que… | Negado |
| --- | --- | --- |
| `must` | es un deber | no hace falta |
| `may` | está permitido: «permitido hera a qualquiera persona el andar por el rreyno» | no está permitido, y nadie dice si hay una prohibición |
| `banned` | hay una prohibición expresa: «prohibido», «vedado», «que ninguno sea osado» | no hay tal prohibición |
| `power` | vale en derecho si lo hace | no tiene efecto: «el clerigo no podia declinar» |
| `can` | es capaz | no es capaz |

«No permitido» y «prohibido» son dos cosas, porque los documentos las separan: los jueces buscaban oficios fuera de los que «les estaban permitidos» a los gitanos, y cosas que «les estaban vedadas». Lo prohibido no está permitido. Lo no permitido no siempre está prohibido.
- `amount`: `all`, `some`, `one`, `several` o un número, cuando las palabras cuentan el sujeto. «Muchas gentes» es `several`.
- `pieces`: cuándo, dónde, cómo, con qué, para qué, excepto.
- `subject_ids`, `subject_group` (y lo mismo para `object`): quiénes son en la base. El grupo es el que **nombran las palabras**. No mete a nadie en él.
- `subject_statement`, `object_statement`: otra declaración. «Ella nunca dijo que él fuera panadero.»
- `ideas`: una lista corta de ideas (`thief`, `poor`, `outcast`…), cada una con la palabra como está escrita. Sirve para ver de cuántas maneras se dice la misma idea. Las palabras son del documento, y la idea es nuestra: «gente tan perniciosa» es `harmful`. **Añade `"against": true` si quien niega la afirmación dice con ello la idea.** Casi siempre la afirmación es lo contrario de la idea: «no tuue dineros» niega «tuve dineros», así que su idea `poor` va `{"idea": "poor", "word": "no tuue dineros", "against": true}`. La vista lo muestra entonces como alguien que afirma que era pobre, y no como alguien que lo niega. También es así cuando la idea es la razón de la negación: «no podía mantenerse, por ser pobre». En una orden es `true` si prohibir la cosa es pedir la idea. Cuando alguien niega una afirmación, cada una de sus ideas dice `against`, verdadero o falso: la comprobación lo pide. Ejemplo: [diez leyes sobre los gitanos, 1499-1783](../contributions/dichos-leyes-gitanos-01/report.md).
- **Ser propiedad no es ser un animal.** `property` es para las personas a las que se vende, se da, se devuelve, se tasa o se cuenta entre bienes: «Deles quals dites dues sclaves ferem gracia e merce», un rey que regala a dos niñas. `beast_or_thing` es para aquellas a las que se llama animal o cosa, o se compara con uno. Las palabras que hacen las dos cosas llevan las dos ideas: «Ellos te vendieron como si fueses ovelha». Un texto que solo menciona que hay ventas no lleva ninguna. En las personas esclavizadas o cautivas la idea está casi en el nombre mismo, así que déjala fuera al comparar lo que se dice de ellas con lo que se dice de otros, y dilo.
- **Nacer bajo no es ser despreciado, ni es un grupo.** `low_born` es para las palabras que nombran el rango bajo en que alguien nació: «Yo soi humilde, es verdad», «gente baxa», «pechero», «villano». Da igual que la voz lo reproche o solo lo diga. «Villano», «ruin» o «baxeza» dichos de un acto o de un carácter llevan la idea de esa falta. Descender de judíos, musulmanes o personas negras es `tainted` o `clean_blood`, no tener medios es `poor`, y solo «no es hidalgo» es `noble`, negado. «Humilde» como virtud o cortesía no lleva ninguna. Las palabras que además desprecian llevan las dos ideas. Si una afirmación negada da por hecho el nacimiento bajo, pon `"against": true`: «Nunca en humildes sugetos … haze su assiento virtudes grandes» no niega que sean humildes.

**Partes iguales hacen una sola declaración**, así que quien la afirma y quien la niega se encuentran en ella. Una declaración es de su documento, salvo que hable de alguien identificado y diga algo que se pueda comparar. Las que se parecen mucho no se unen: eso lo decide un lector.

### Enlaces

Un enlace es una declaración con dos extremos, `from` y `to`, y necesita una postura como las demás. `from_denied` y `to_denied` dicen qué extremo se toma como negado. El extremo por el que pregunta el texto es `?`. Relaciones: `reason_for` (es razón de), `even_if` (aunque), `instead_of` (en lugar de), `follows` (viene después), `contradicts` (contradice), `explains` (explica), `example_of` (es ejemplo de), `more_exact_than` (es más exacto que), `compares` (compara), `condition_for` (es condición de), `purpose_of` (es el fin de), `contrasts` (contrasta), `fulfils` (cumple).

- «No A sino B»: B `instead_of` A, con A negado.
- «No hicieron nada malo, sino es que…»: lo primero se niega, la excepción se afirma, y las une `contrasts`.
- «Si A, entonces B»: son tres cosas. El enlace `condition_for` se afirma. A es `conditional`, y B también: quien habla no les dice ni que sí ni que no. La condición se escribe sin su negación: «de no comparecer» es *comparece*, `conditional`, y `from_denied` en el enlace.

### Posturas y marcas

`affirms` (afirma), `denies` (niega), `conditional` (en condicional), `questions` (pregunta), `leaves_open` (deja abierto), `calls_for` (pide que sea), `forbids` (prohíbe). La voz de fuera no toma postura sobre lo que dice otra, salvo que lo hagan sus palabras.

Una marca tiene un `effect` (`weakens`, `strengthens`, `hearsay`, `contrary_to_fact`) y dice a qué posturas llega, con seguridad (`stated`) o quizá (`open`).

**«Si» tiene varios usos**, y `conditional` nunca es una sospecha ni una confesión:

| Palabras | Cómo se anota |
| --- | --- |
| Abierto: «si sauen que lo a descubierto le an de matar» | Los dos extremos `conditional`, el enlace afirmado |
| Una orden que depende de un «si»: «hallandoles transgressores […] les impusiessen las penas» | La condición es `conditional`, la orden sigue siendo `calls_for`, y el enlace se afirma |
| Orden en la forma y «si» en el sentido: «haced á uno un beneficio, y teneis á su tribu» | Como el abierto |
| Contra el hecho: «si te llamaras Camborio, hubieras hecho una fuente» | Lo mismo, con la marca `contrary_to_fact` |
| Aunque: «en caso negado que fuera xitano no por esso abia de ser castigado» | Es xitano: `conditional`. El enlace es `even_if`. La segunda mitad no depende de la primera, así que lleva su propia postura: aquí, negada |
| Ya ocurre: «sy aquellos que gelo demandan no gelo dan amenazan e desafían» | La condición, `conditional`. Las amenazas se cuentan como un hecho: afirmadas |

**Una orden puede hacer tres cosas:**

| Qué hace | Cómo se anota |
| --- | --- |
| Crea una regla: los que vengan a Guipúzcoa, «que fueran hombres hixosdalgo» | `calls_for`, sobre lo que deben ser o hacer |
| Hace cumplir un deber ya contado: «s'en deu fer Justicia summaria», y después «façau prompte Justicia» | Dos declaraciones: el deber, `must` y afirmado; la orden, `calls_for` |
| Dirige un solo acto: «comparecerá ante el Juzgado» | `calls_for`, `once`, sin `norm` |

Si otro cuenta la orden y no la da, hay dos caminos. Con las palabras de quien ordenó, es un dicho dentro de otro. Sin ellas, es una regla contada: `must` o `banned`.

**Un nombre usado de paso es una postura propia.** En «lo dit negre es tant pobre» el rey dice que el hombre es pobre, y solo repite que lo llaman negre: `hearsay`. **Una explicación entre paréntesis** es de quien lo cuenta o lo escribe. **«Se dizen», «llamado»**: quién da el nombre queda `undecided`.

### Preguntas y respuestas

En un interrogatorio, quien pregunta decide de qué se habla. Por eso la pregunta va separada de la respuesta:

- **Cada pregunta es un dicho** (`asks`) y cada respuesta es otro (`tells`), los dos dentro de la voz del escribano. La respuesta dice en `answers` a qué pregunta responde. Varias preguntas seguidas, con una sola respuesta detrás, son un dicho. Apretar a alguien («fuele dicho que no es verisimil…») es `tells`, y lo que contesta también lleva `answers`.
- **Sí o no: una declaración, con dos posturas.** «Preguntado si es christiano. Dixo que es christiano»: *es christiano* es `questions` en boca del juez y `affirms` en la del preso. «Dixo que non»: `denies`, con esas palabras. Así se ve que la idea la trajo el juez, y no él.
- **Una pregunta abierta** («cuánto tiempo», «quién») lleva `?` en el hueco por el que pregunta. La respuesta es una declaración propia, con el hueco lleno.
- **Un sí corto con más detrás** («está bautizado, y fue hace doce años en Sevilla»): una declaración para el sí, que se encuentra con la pregunta, y otra para lo que añade.
- **Una orden de averiguar** («viessen si hablaban la lengua gerigonza») también pregunta: `calls_for` sobre la averiguación, y `questions` sobre cada cosa. Nadie ha dicho que fuera así.
- **«No es verisimil que…»** es `denies`, con una marca que `weakens`.
- **Lo que una pregunta da por hecho** no es postura de quien pregunta. «Que tanto tiempo a que tubo por buena la ley de los moros» da por hecho que la tuvo. Si importa, se escribe una interpretación sobre la pregunta.
- **Si la pregunta no está en el texto** («a la primera pregunta dixo…»), no se pone `answers`, y se anota como desconocido qué se preguntó, `not_read`.

#### Cómo se responde a una pregunta

Quien pregunta tiene poder sobre lo que se puede decir, y la gente le hace frente de varias maneras. Juan, un mendigo francés procesado en Toledo, deja tres veces al tribunal sin respuesta a lo que pregunta: una vez se toma por locura, otra por desobediencia y otra por malicia. Por eso cada pregunta que se mira lleva una fila en `replies`, un campo del texto:

`{"question": "y3", "answer": "y4", "met": "beside", "told_by": "text", "words": "no respondio cosa a proposito"}`

Una fila por cada pregunta y cada respuesta a ella. **Un silencio tiene pregunta y no tiene respuesta.** Se juzga lo principal que se preguntó. `met` es el primero de estos que encaje:

| `met` | El texto muestra que… |
| --- | --- |
| `not_told` | aquí no hay respuesta, y nada dice que callaran. No es un silencio suyo |
| `silent` | no dijeron nada, sin hablar de querer ni de poder |
| `wont_say` | no quieren responder |
| `cannot_say` | no lo saben, o no pueden |
| `beside` | dicen algo, y lo que se preguntó sigue sin darse |
| `answered` | se da lo que se preguntó, también si el juez no lo cree |

- **Si el documento nunca escribe la pregunta** («no quiso decir su nombre»), no se hace un dicho con ella, porque esas palabras son del escribano y hablan de la respuesta. Se deja fuera `question` y se escribe `asked_en`, qué se preguntó hasta donde lo muestran las palabras («her name»), y `asked`, a quién, con `asked_id` si está en la base. `asker` es para quien preguntó, si el texto lo dice.
- `told_by`: `text` si el escribano, un testigo, el juez o las propias palabras de la persona, contadas allí, dicen cómo se respondió («calló», «no quiso», «no sabe»). Entonces `words` lleva esas palabras. `reader` si solo lo ve quien lee, al poner la respuesta junto a la pregunta. Que el escribano diga que una respuesta no viene al caso, y que lo digamos nosotros, son dos cosas.
- **Lo que el juez pensó de ello** va en la postura del juez, o en `note_en`, y nunca en `met`.
- Una pregunta sin fila es una pregunta que nadie ha mirado. **Una respuesta que devuelve la pregunta** no tiene código propio. La primera se encontró el 29 de diciembre de 2026 en Cervantes, *El retablo de las maravillas*: «¿Véisle vos, Castrado?», «Pues ¿no le había de ver?». Sus palabras solo preguntan, así que su postura es `questions`. Lo que da a entender, aquí que sí lo ve, va en una interpretación con su seguridad. `met` se juzga por eso: aquí `answered`, o `beside` si lo deja abierto.

*Se probó el 27 de diciembre de 2026 con diez preguntas y dos lectores por separado: dieron el mismo `met` en las diez, y el mismo `told_by` en nueve. Los dos lectores eran la misma IA y los casos estaban elegidos, así que es una prueba débil. De `not_told` no hubo ningún caso.*

### Lo que ya está guardado en otra parte

Las mismas palabras pueden estar ya en otra tabla. Se unen, y nada se dice dos veces:

| Campo de una postura | Qué nombra | Cuándo |
| --- | --- | --- |
| `claim` | Una afirmación de la base, `H-…` | Se apoya en las mismas palabras y dice lo mismo |
| `same_as` | Argumentos (`AG-…`) y retratos de obras literarias (`PO-…`) | Se apoyan en las mismas palabras. A uno solo le tocan a menudo varias posturas, porque se guardó como una frase |
| `tells` | Hechos, `E-…` | Esta voz cuenta ese hecho, entero o en parte. No vale para una orden que es ella misma el hecho |

- **El programa busca lo que ya hay.** Por cada argumento o retrato con palabras en los pasajes, avisa hasta que una postura quede unida a él, o hasta que `left_apart` lo nombre con el motivo (`{"id": "AG-…", "why_en": "…"}`). También avisa si un rasgo del retrato no está en ninguna de las posturas, o si un rasgo guardado como negado no lo niega ninguna.
- **Dos relatos de un hecho siguen siendo dos.** Cada uno tiene su declaración, con sus palabras, y los dos cuentan el mismo hecho. Ejemplo: un cura enterró a un vaquero en La Espina en 1774. En el pleito de 1776 lo hace «contraviniendo á esa costumbre». En un artículo de 1925 «señaló […] sepultura de hidalgo». El hecho es uno, y una voz cuenta una falta y la otra un honor ([dichos-relatos-01](../contributions/dichos-relatos-01/report.md)).
- **Si no es seguro que dos textos cuenten el mismo hecho**, se unen solo si el hecho, tal como está descrito, abarca los dos, y la duda se anota como desconocido.

### Ideas para rasgos que están en otra tabla

La base ya guarda rasgos que se dicen de un grupo: `group_attributes`, y los `attributes` de `portrayals`. Un archivo puede poner cada uno bajo una idea, en `trait_ideas`, junto a `texts` o sin él: `{"record": "AG-…", "words": "…", "idea": "honest", "against": true}`. `words` son las del rasgo, tal como están guardadas. `against` es para el rasgo que dice lo contrario de la idea: «non biven linpiamente», bajo `honest`. El rasgo se queda donde está, y el que no va con ninguna idea se queda sin ella.

La vista `v_words_said` los pone al lado de las palabras de los textos descompuestos: quién dice qué de quién, bajo qué idea, y si lo afirma o lo niega. Es la red de palabras de cada grupo.

### El nombre de cada voz

Quien lee nombra a quien habla como el documento le deja («whoever petitions for the man who bought Catalina»), y otras tablas lo nombran en español. Para que una lista o una página lo pueda enseñar, un archivo puede llevar `voices`, junto a `texts` o sin él:

`{"source": "F-…", "speaker": "Catalina", "name_es": "Catalina González", "name_en": "Catalina González", "stands": "own", "year": 1632, "through_es": "en el escrito de quien la compró", "through_en": "in the petition of the man who bought her"}`

- `speaker` es el nombre tal como está en `v_words_said`, letra por letra, en un documento (`source`) o en una obra literaria (`work`). Se queda donde está. **Nunca se enseña un nombre más vago que el que da el documento.**
- `stands`: `own` si habla una de las personas a las que el documento o la obra aparta, o su marido, su mujer o su hijo; `for_them` si alguien habla por ellas porque es su tarea, como un procurador; `other`; `unclear`. Dice quién habla, y no pone a nadie en un grupo: quien responde que no es gitano es también una voz propia.
- **Una voz puede hablar de varios grupos y estar de un lado distinto en cada uno.** Los cautivos cristianos de un documento de 1530 hablan de los musulmanes: `own` para los cautivos, `other` para los musulmanes. `stands` es un solo valor para todo el documento, así que lo demás se dice en `sides`, una fila por grupo: `{"source": "F-…", "speaker": "…", "group": "REL.MUSLIM", "stands": "other", "why_en": "They are Christian captives, and speak of those who hold them"}`. La comprobación nombra cada voz de tus textos que habla de más de un grupo y no tiene sus lados. En la vista, `stands_here` es el lado para el grupo de esa frase, y `side_judged` dice si lo ha juzgado un lector o solo repite `stands`.
- `through`: de quién es el texto que nos trae las palabras, si no es suyo. En una obra literaria no se pone: la vista da el autor, porque toda voz de una novela es obra de quien la escribió.
- `year` es el de las palabras. No se pone si el pasaje no lo da.

Una voz sin fila sale sin nombre en la vista: nadie la ha mirado todavía. Primer archivo: [voces-de-la-red-01](../contributions/voces-de-la-red-01/report.md).

### Quién es la voz

Un archivo puede llevar `voice_people`, que une una voz con la persona, el cuerpo o el personaje que ya tiene ficha:

`{"source": "F-…", "speaker": "Catalina", "id": "P-…", "how": "is"}`

- `how`: `is`, la voz es esa persona; `one_of`, si hablan varias a la vez y es una de ellas; `through`, quien lleva las palabras porque es su tarea, como un procurador; `for`, la persona en cuyo nombre habla la voz.
- «Daniel» y «Daniel Morton» son dos voces y un solo personaje. Lo que se sabe del personaje se guarda una vez, y las dos lo comparten.
- Se deja fuera la voz que no es nadie en particular, como un narrador, y la que es dudosa. El informe dice por qué. No basta con el mismo nombre: tiene que ser la misma persona en el mismo documento o la misma obra, o la ley o el libro tiene que nombrar a su autor. Primer archivo: [gente-de-las-voces-01](../contributions/gente-de-las-voces-01/report.md).

### Sexo, condición y de qué vive

Un archivo puede llevar `profiles`: uno por cada personaje, o por cada voz que no es un personaje.

`{"source": "F-…", "speaker": "Catalina", "sex": "female", "rank": "enslaved", "living": "slave_work", "end": {"rank": "freed", "living": "not_stated"}, "words": {"rank": "…"}}`

- Para un personaje se pone `"character": "CH-…"` en lugar de quien habla, y no se pone `sex`, que está en su ficha.
- **Un código, y solo uno, de cada lista.** Las listas dicen qué significa cada uno: `profile_sex`, `profile_rank`, `profile_living`. Si caben dos condiciones, se toma la primera en el orden de la lista. Si alguien vive de varias cosas, se toma aquella de la que el texto más lo muestra vivir, y se enseña en `words`. `mixed` es solo para un grupo.
- Se juzga solo por lo que el texto muestra. **Un apellido, una manera de hablar o el nombre de un grupo nunca dan una condición ni un modo de vida.** Tampoco un insulto: que a alguien lo llamen puta, ladrón o bruja no es vivir de ello. `not_stated` es una buena respuesta. `no_rank` y `no_living` son para quien no es una persona: una ciudad, un narrador, Dios.
- `end` es solo para quien cambia en la historia o resulta ser otra persona. Los primeros códigos dicen entonces cómo aparece.
- `words`: las palabras exactas que lo muestran. Sin ellas, el valor se apoya en nuestro resumen.
- En un documento, esto es de la voz en ese documento y no de la persona: la misma persona puede estar en esclavitud en un documento y ser libre en otro.

### Lo que juzga quien lee

Un archivo puede llevar `judgements`. Son juicios nuestros, y no hechos del texto:

`{"record": "SC-…", "matter": "favour", "reading_1": "good", "reading_2": "neither", "settled": "good", "why_en": "She is defended from a charge"}`

- `power`, de una frase: qué es quien habla para aquellos de quienes habla, al decir esas palabras. Se toma el primer código de `judgement_power` que valga.
- `favour`, de una frase: si esas palabras, en ese lugar, hablan a favor de ellos. **No se juzga solo por la palabra, ni como lo veríamos hoy.** Negar una acusación es hablar a favor. La burla cuenta por lo que quiere decir.
- `treated`, de un personaje: cómo lo trata la obra en su conjunto, por lo que pasa y por lo que confirma quien narra. No basta con lo que dicen otros personajes: eso se queda en las frases. Necesita `covers`: `whole`, o `part` si la obra no se leyó entera.
- `favour` y `treated` necesitan dos lecturas, la segunda hecha sin ver la primera. Si no coinciden, se guardan las dos, con `settled` y la razón.
- `words` va solo con una afirmación, un hecho o un argumento, que pueden guardar varias frases.

### Bajo qué grupo se enseña una frase

Muchas frases hablan de alguien y no nombran ningún grupo: «declaramos al dicho diego moreno por onbre libre». `subject_group` se queda vacío, porque es para lo que nombran las palabras. Para que la frase se pueda encontrar, un archivo puede llevar `placed`:

`{"record": "SC-…", "words": "…", "group": "ORI.NEGRO", "about": "person"}`

- `record` y `words` son los de una fila de `v_words_said`, letra por letra. La vista da el grupo en `shown_under`.
- `about`: `group`, también para lo que está atado a él, como sus bienes o lo que se le hace; `these`, varias personas; `person`, una sola. **Lo que se dice de una persona no se dice del grupo.**
- **Una frase cuyas palabras nombran al grupo también necesita su fila**, con `about`: «Juan Perez su esclavo» nombra un grupo y habla de una persona. Mientras nadie lo juzgue, `about` queda vacío en la vista, y no se debe contar como dicho del grupo. La comprobación escribe la fila de cada una, y tú eliges.
- Sirve para enseñar y encontrar, y no pone a nadie en un grupo. Si no está claro dónde va una frase, se deja fuera. Primer archivo: [red-de-palabras-02](../contributions/red-de-palabras-02/report.md).

### Interpretaciones

`says_en`, `why_en` y `sure`: 1 una conjetura, 2 probable, 3 casi seguro. Son propuestas hasta que una persona las acepta.

Si alguien responde a una regla, se añaden `rule_en` (qué regla), `words` y `response`. Cuatro de las respuestas vienen de Jesús Ibáñez, y sus nombres se guardan junto a los nuestros en `v_answers_to_rules`:

| `response` | Qué hacen | Ibáñez |
| --- | --- | --- |
| `accepts` | Dejan la regla en pie: obedecen, dicen que no les alcanza, piden clemencia | conversa |
| `honours_not_applied` | Dicen que la orden se respeta, y que aquí no se ha de cumplir, por la razón que sea | sin nombre |
| `refuses` | No cumplen, o dan la vuelta a sus valores, sin honrarla | perversa |
| `questions_ground` | Atacan su razón, o el derecho a dictarla | subversiva |
| `shows_impossible` | Muestran que nadie puede cumplirla, o que cumplirla deja culpable de todos modos | reversiva |
| `cannot_tell` | Responden, y no está claro cómo | |

Los nombres son los de su texto de 1994 (*Por una sociología de la vida cotidiana*, pp. 243-248), donde la respuesta perversa da la vuelta a lo que dicta la ley. **En 1979 los reparte de otro modo** (*Más allá de la sociología*, p. 205, leída en el escaneo): la «subversión» intenta abolir la ley, y puede ser «irónica», cuando pregunta, o «humorística», cuando se liga totalmente a la ley para mostrar que no se puede aplicar. La «perversión» es allí «un juego con la ley, haciéndola dar un rodeo, estirándola», y necesita que la ley permanezca. Así que `refuses` no es su única «perversa», y los nombres de la vista ayudan a quien lo lea: no son un veredicto sobre una respuesta.

**`accepts` junta posiciones que no se parecen**, y por eso `how` dice cuál es. Es una lista, porque una respuesta puede hacer dos cosas: «era pecado […] más que non era heregía» hace pequeña la falta y dice que la regla sobre la herejía no la alcanza.

| `how` | Qué hacen | Ejemplo |
| --- | --- | --- |
| `carries_out` | Hacen lo que manda la regla, o ayudan a que se haga | El alcalde de Legorreta, que expulsa a los agotes |
| `asks_mercy` | Piden clemencia, permiso o una excepción, o hacen pequeña la falta | «usaran con ella de mysericordia» |
| `outside_it` | Dicen que la regla no alcanza a esta persona o a este acto | «no hera xitano sino castellano» |
| `other` | Nada de esto | |

Dos lectores dieron el mismo `how` en 7 de 8, y la misma `response` en las diez.

**Una orden se puede honrar y no cumplir.** El 16 de marzo de 1651 el corregidor de Berlanga besa una comisión contra gitanos, la pone sobre su cabeza y dice que «en quanto a su cumplimiento no a lugar», porque una certificación había reducido la comisión a Caracena. Eso no es obedecer ni negarse: `honours_not_applied`. Puede que tuviera razón sobre su alcance: el valor no dice nada de eso. Si niega que un cuerpo tuviera el poder, eso es también una fila de `institution_powers`, que descansa en las mismas palabras. Es una cosa guardada dos veces: se cuenta una de las dos.

«No es gitano» es una postura sobre un nombre, y puede ser también la respuesta a una regla (`outside_it`). Son también las mismas palabras, y nunca dos negaciones.

Usar una regla en favor propio no es responderle: eso va en `rules_invoked`, en el lote.

## Cuando un texto deja algo abierto

**La base nunca decide lo que la fuente deja en duda.** Que alguien dijera o pensara una cosa no la hace cierta, y lo que un pasaje insinúa no es algo que diga. Hay que hacerse cuatro preguntas, en este orden:

| Pregunta | Dónde va |
| --- | --- |
| ¿Qué dicen las palabras? | Una declaración y una postura |
| ¿Quién lo dice, lo piensa o lo cuenta? | El dicho, sus papeles y `hearsay` |
| ¿Qué creemos que significa? | Una interpretación, firmada, con su seguridad y su porqué |
| ¿Qué no puede resolver nadie desde aquí? | Un `unknowns`, `undecided` |

- **Un pasaje dudoso es una sola prueba.** Nunca se escribe una postura por cada lectura posible. Se escribe la que comparten todas, se anota lo que queda abierto, y la mejor lectura va en una interpretación.
- **Si no está claro de quién se habla**, el sujeto lo dice, y no se rellena ningún grupo ni identificador.
- **La seguridad es de nuestra lectura, nunca de la fuente.** `why_en` dice también qué habla en contra.
- **Antes de dejar algo abierto se mira el resto del documento**, y se cita el pasaje que ayude.

Cinco casos:

| Palabras | Qué se anota |
| --- | --- |
| Garcés, 1626: «[…] diciendo tienen entre ellos por raçón de estado y pacto no descubrir los delitos» | Garcés afirma que hay un pacto. Si repite palabras de otros queda `undecided`: hay un hueco antes de «diciendo». No se anota como dicho por los gitanos |
| El mismo: «no an de decir la verdad» | Una declaración, cuyo sujeto es «quienes no dirán la verdad». Quiénes son queda `undecided`. Que sean los gitanos que saben el caso es una interpretación (2) |
| Jovellanos: «no serán jamás merecedoras de la mano de un rústico labriego» | El juicio, como lo dan sus palabras. Dos interpretaciones: habla con ironía (3), y apunta a los labriegos (2). Se puede aceptar la primera y no la segunda |
| Úbeda, 1915: «siendo su aspecto bueno y no pareciendo gitano» | Dos declaraciones. Que el juzgado las relacione es una interpretación (2). Un solo anuncio no enseña cómo piensa un juzgado |
| Los caribes, 1602: «pensando que era mulato» | Lo pensaban: afirmado. Lo era: `leaves_open`. Que no lo fuera es una interpretación (2), que descansa en otro pasaje: «por ser muy moreno le dexaron entendiendo ser mulato» |

**No todas las dudas merecen el mismo trabajo.** Si las palabras y la voz están claras, se anotan y se sigue. Si una duda cambia lo que significa el pasaje, se añaden lo que no se sabe y la mejor lectura. Si cambia el grupo de alguien, su situación legal, una acusación o lo que pasó, se dice en el informe, para que lo mire alguien que conozca la época.

## En la base

Diecisiete tablas: `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words`, `interpretations`, `question_replies`, `voices`, `voice_sides`, `voice_people`, `profiles`, `judgements`, `phrase_groups` y `unknowns`. Una clave pasa a ser un identificador. Diez vistas:

- `v_stances`: la entrada más fácil. Quién, dentro del dicho de quién, dice sí o no a qué, con las palabras.
- `v_statement_voices`: las declaraciones sobre las que hay más de una postura.
- `v_questions_answers`: cada cosa dicha en una respuesta, junto a su pregunta. `brought_by_asker` es 1 si quien preguntó ya la había dicho.
- `v_questions_met`: cómo se respondió a cada pregunta, también con silencio, con quién pregunta a quién y las palabras de los dos.
- `v_answers_to_rules`: cómo se responde a las reglas.
- `v_tellings`: cada voz que cuenta un hecho, con sus palabras. `texts` dice cuántos textos lo cuentan.
- `v_kept_twice`: todos los argumentos y todos los retratos, con el número de posturas que se apoyan en las mismas palabras. Para contar lo que se dice se usan estos o las posturas, nunca los dos.
- `v_idea_words`: las palabras que se usan para cada idea, y de quién. Su postura es ante la afirmación: léela con `against`, o usa `v_words_said`, que ya le ha dado la vuelta.
- `v_voices`: una fila por voz, con quién es, su sexo, su condición y de qué vive.
- `v_characters_shown`: una fila por personaje, con cómo lo trata la obra y, aparte, cuántas frases hablan a su favor.

El personaje de una novela tiene un identificador que empieza por `CH-`, y no es nadie real. Hay que separarlos en cualquier cifra: `edition_id` está lleno en las obras y `source_id` en los documentos.

## Cómo se añade un archivo

    python3 tools/check_sayings.py --show contributions/<area>-<tema>-NN

Debe dar 0 errores. `--show` escribe cada texto en líneas sencillas: hay que leerlas junto a las palabras. El programa no sabe si una voz es la correcta, y ahí es donde más fallaron los lectores de la prueba: en dos textos los dos dieron palabras a quien no las dijo.

**Un valor mal puesto se cambia donde está**, en el archivo que lo dio, y `corrections`, en el mismo archivo, guarda el anterior: `{"table": "voice", "id": "VO-…", "field": "stands", "before": "for_them", "after": "own", "reason_es": "…", "on": "2026-12-27"}`. Lo mismo vale para `profile` (`PF-…`) y `judgement` (`JD-…`). Para la idea de un rasgo (`trait_ideas`): `"table": "trait"`, el `id` de su registro (`PO-…`, `AG-…`), sus `words`, `"field": "idea"`, y la idea de antes y la de después. Si después no hay idea, la entrada sale de `trait_ideas`. La comprobación compara las dos con el archivo.

**Cada cosa se dice en una sola carpeta.** Un documento se puede leer en varias carpetas. Entonces cada voz, con su lado, su persona, su perfil y sus juicios, va solo en una de ellas, y un pasaje se descompone en una o se deja fuera en una, nunca las dos cosas. La comprobación compara la carpeta con todas las demás y nombra las dos cuando chocan. `python3 tools/check_together.py` las mira todas a la vez.

## Lo que todavía no está

- **La orden que es ella misma un hecho.** Una carta real no cuenta la orden: la da. Ningún campo une un dicho con el hecho que realiza.
- **Más interrogatorios.** Quién preguntó se ha probado con cinco textos, en [dichos-interrogatorios-01](../contributions/dichos-interrogatorios-01/report.md). Dos lectores unieron las mismas 14 respuestas a las mismas preguntas.
- **Lo que pasa de unas manos a otras** (bienes, personas, mensajes). Dos lectores coincidieron en 6 textos de 20, así que hay que volver a escribir la regla.
- **Casi toda la base.** Hasta el 28 de diciembre de 2026 solo se descompusieron textos elegidos para una prueba o una pregunta. Cada texto nuevo se descompone al anotarlo. `v_passages_apart` dice cuánto está hecho de cada texto. Las cuentas de estas tablas no dicen nada del resto.
