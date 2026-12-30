# Lo que una palabra dice y lo que hace

Un documento cuenta cosas, y también hace cosas. Decir que un hombre es judío entre los judíos y cristiano entre los cristianos es describirlo. Dicho a un embajador que le había dado limosna, puede además cerrarle una puerta.

El sociólogo español **Jesús Ibáñez** (*Más allá de la sociología*, 1979) mira los dos lados de un discurso. Trabaja con lo que llama la «función "conativa"» del lenguaje: el efecto práctico sobre quien lo recibe (p. 323). De él tomamos esa pregunta. Las reglas que siguen son nuestras, y él no responde de ellas.

*Esta página explica cómo leer las palabras que se citan en esta base de datos. Desde la versión 6.0.41 la base puede guardar las razones que da un documento y, aparte, una lectura de lo que hacen ([cómo](ARGUMENTS.es.md)). De momento solo cubre ocho documentos.*

*Traducción del original inglés, `SAYING_AND_DOING.md`, hecha por un sistema de IA y sin revisar por una persona. Si las dos versiones difieren, vale la inglesa.*

## Tres casos

### El documento cuenta el efecto

A Pedro Coen, quinquillero judío, lo procesó la Inquisición en 1753-54. Según el expediente, había ido dos veces a pedir limosna al embajador de España en Inglaterra. La segunda vez, un inglés dijo al embajador que lo echase porque era un «picaron», judío entre los judíos y cristiano entre los cristianos. «Con esta noticia», el embajador mandó a los criados que lo echasen a palos ([AHN, Inquisición, 3735, exp. 388](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/1682132)).

- **Lo que dicen las palabras:** que cambia de religión según con quién está.
- **Lo que hacen:** consiguen que lo echen. El propio documento une una cosa con la otra.

**Cómo lo guardamos:** como algo que cuenta el documento (`document_tells`), con su fuente. Este proceso no se ha metido todavía así. Sigue siendo un relato hecho en un proceso, y no un hecho probado.

### Lo muestran las propias palabras

En 1595 acusaron a Francisco Hernández de gitano y vagabundo. Su parte respondió que no era gitano, «sino castellano español», y que, «en caso negado que fuera xitano», no se le debía castigar sin haber cometido delito ([ARCHV, Registro de Ejecutorias, caja 1794,35](https://pares.mcu.es/ParesBusquedas20/catalogo/description/6039424)).

- **Lo que dicen las palabras:** que no es gitano y que no ha cometido delito.
- **Lo que hacen:** dos cosas. Primero niegan que el nombre le corresponda. Después niegan que el nombre baste para castigar a nadie. Una ficha que solo dijera «niega ser gitano» perdería la segunda.

**Cómo lo guardamos:** como una inferencia (`words_show`), con las palabras exactas, lo que habla en su contra y lo que la desmentiría. Esta ya está en la base, y una persona la ha aceptado. El segundo argumento es una suposición, y nunca debe leerse como si lo admitiera.

### Con el texto solo no se puede saber

En 1761 Melchora Fernández Jiménez, presa de la Inquisición, dijo que varias personas la maltrataban, «asta darla de bofetadas, diciendola morisca» ([AHN, Inquisición, 3732, exp. 54](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3656641)).

- **Lo que dicen las palabras:** que la llaman morisca.
- **Lo que hacen:** no lo sabemos. La palabra puede ser la razón del golpe, una excusa para darlo o un golpe más.

**Cómo lo guardamos:** como una pregunta abierta (`cannot_tell`), con lo que cada lectura tiene en contra. Este proceso no se ha metido todavía así.

## Qué preguntar a una cita

1. **¿Quién habla, y a quién?** La misma palabra es una cosa ante un vecino y otra ante un juez.
2. **¿Quién preguntó?** Muchas de estas palabras son respuestas. La respuesta sigue a la pregunta, y la pregunta la eligió quien podía preguntar. Para Ibáñez, que aquí sigue a Michel Foucault, la encuesta judicial encontró su modelo acabado en la Inquisición (1979, p. 115).
3. **¿Quién lo escribió?** Entre quien habla y nosotros hay casi siempre un escribano, y a menudo un abogado.
4. **¿Qué nombre se eligió?** Si un albañil de Ronda que es gitano comete un delito, un periódico puede llamarlo de cualquiera de las tres maneras. Ibáñez observó que en las noticias de su tiempo aparecían los «gitanos», pero no los «payos» (1979, p. 341, nota 57). Hay que preguntar también quién se queda sin nombre.
5. **¿Qué pasó después?** Una respuesta, una sentencia o un golpe muestran que las palabras tuvieron efecto. Querer convencer no prueba que alguien quedara convencido.

## Qué muestra hoy la base de datos

- **Quién dice cada nombre**, y si lo afirma, lo niega o solo lo repite. Cuando nadie lo anotó, la ficha dice que se supuso.
- **Algunos documentos con su texto entero**, para poder leer una frase en su sitio.
- **En ocho documentos, las razones que se dan**: 398, con quién las da, quién eligió las palabras, a quién se dirigen y qué razón responde a cuál. Quince lecturas dicen lo que hacen algunas de ellas. Las propuso una IA y las aceptó una persona.

Y lo que no muestra todavía, fuera de esos ocho documentos:

- **La pregunta.** Hay una manera de marcar que algo se preguntó y de unir a la pregunta cada respuesta. Su primer uso es [la familia Días, Castellón, 1739](../contributions/preguntas-respuestas-castellon-1739-01/report.md). Ningún campo dice a quién hablaba alguien.
- **La mano.** Se puede nombrar al escribano de un suceso, pero nada lo une a las palabras.
- **El efecto.** Ningún campo une una palabra con lo que vino después.

*Comprobado en la versión 6.0.41 (25 de diciembre de 2026).*

**Desde el 27 de diciembre de 2026** hay sitio para tres de estas cosas, y por ahora lo usan pocos textos ([cómo](SAYINGS.es.md)):

- **A quién habla alguien**, quién preguntó, y quién trajo la idea: quien pregunta o quien responde.
- **La mano:** quién escribió las palabras va aparte de quién las dijo.
- **Un mismo hecho contado por varias voces**, cada una con sus palabras.

El efecto de una palabra sigue sin campo ahí.

**En la versión 6.0.92 (29 de diciembre de 2026)** ya no son unos pocos textos: hay 7.333 textos descompuestos en 21.178 dichos, y se guardan 1.783 argumentos. El efecto sigue sin campo. Un caso en que lo cuenta el propio documento es el de [Isabel de la Peña](../contributions/toledo-isabel-de-la-pena-1644-01/report.md) (Toledo, 1644): una criada llama a una niña «sobrina de la que estubo presa en la ynquisicion», sigue una bofetada, y después otra detención.

## Lo que no hacemos

- **No presentamos como un hecho un efecto que suponemos.**
- **No dejamos que una IA decida qué significa un texto.** Una IA puede proponer una lectura. Ibáñez sostenía que ningún procedimiento como los que usa un ordenador puede producir la unidad de un discurso: una persona tiene que intuirla, y después ponerla a prueba (1979, p. 320).
- **No explicamos un silencio solo por la posición de alguien.** Si el documento no lo dice, escribimos que no lo dice.

Qué más tomamos de Ibáñez, y qué dejamos, está en [Autores y términos](AUTHORS_AND_TERMS.es.md).
