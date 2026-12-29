# Quién habla y cómo muestra a las personas: la Gaceta, los impresos, los libros y los registros

- **Hecho por:** claude-opus-5-6, 28 y 29 de diciembre de 2026
- **De dónde sale:** de los textos ya descompuestos en los lotes `dichos-*` que aún no tenían voz ni juicio: sobre todo dichos-gaceta, dichos-impresos, dichos-libros y dichos-registros. No se abrió ningún documento nuevo
- **Las reglas** son las de [quien-habla-01](../quien-habla-01/report.md)

1.851 voces y 2.806 frases que llevan una idea sobre un grupo: 1.570 leídas una a una y 1.236 de fórmula. que se explican abajo.

## Las frases de fórmula: hay que contarlas aparte

**1.236 frases son la misma fórmula repetida** en las requisitorias y emplazamientos de los juzgados:

- 409 dicen que, si no se presenta, se declarará rebelde a la persona: `decides`, `neither`.
- 827 dicen por qué delito se la procesa o está presa: `decides`, `bad`, porque son una acusación hecha por quien puede castigar.

Se decidió una vez para cada fórmula, y no frase por frase. **El primer lector había visto las respuestas del segundo antes de escribir las suyas**, así que en estas no hay dos lecturas a ciegas, y no entran en la tabla de abajo. Quien cuente cuántas frases hablan mal de un grupo debe separarlas: si no, la forma del aviso judicial pesa más que todo lo demás. Se reconocen porque quien habla es un juez y la frase dice «is declared», «is on trial for» o «is in prison for».

## Los perfiles por regla

En 984 voces, el perfil sale de una regla y no de una lectura: un juez o un alcalde es hombre, con oficio y sin rango dicho; un tribunal es un cuerpo, sin rango ni modo de vida.

## Cuánto coinciden los dos lectores

Los dos son inteligencia artificial y leyeron por separado. **Dieciséis voces y frases difíciles quedan fuera de la tabla**, porque el primer lector conocía ya la duda del segundo: F0045, F0285, F0333, F0457, F0552, F1001, F1099, F1102, F1107, F1249, F1362, F1464, F1481, P1797, P1055, P1049 en las notas de trabajo.

| Lista | Igual | De | Parte |
| --- | --- | --- | --- |
| Sexo | 854 | 864 | 99 % |
| Rango | 810 | 864 | 94 % |
| Modo de vida | 824 | 864 | 95 % |
| Poder de quien habla | 1452 | 1557 | 93 % |
| Bien o mal | 1441 | 1557 | 93 % |

La coincidencia es más alta de lo que valdría en textos difíciles: muchas voces son la Gaceta, un rey o un cuerpo, y su perfil sale casi solo.

## Quién muestra bien o mal

Solo las 1570 frases leídas una a una.

| Quien habla | Frases | Bien | Mal | Las dos cosas | Ninguna | No se puede decir |
| --- | --- | --- | --- | --- | --- | --- |
| Los del grupo | 263 | 82 | 33 | 0 | 148 | 0 |
| Quien habla por ellos | 40 | 17 | 7 | 0 | 16 | 0 |
| Los demás | 1267 | 254 | 482 | 3 | 528 | 0 |

- Son frases elegidas y no miden los papeles enteros.
- **Las palabras de los de un grupo pasan por el escribano, el secretario o el inquisidor**, o por el periodista. En una carta real, lo que alguien pide se lee como el rey lo repite.
- **Quien pide algo dice de sí lo que le conviene.** Que se declare buen cristiano no prueba que lo fuera.

## Reglas que se fijaron al comparar

- **Huir, alzarse o estar en busca** es `neither` si se cuenta sin reproche. Los dos lectores habían vacilado.
- **Reclamar la libertad contra quien los tiene** es `good`: lo dicen de sí para defenderse.
- **Querer ser cristiano**, contado por la Gaceta como mérito, es `good`. Es el punto de vista del periódico, no el nuestro.
- **Un rey que habla de los sarracenos con quienes está en guerra** es `beside`: no puede mandarles.
- **Un rey que escribe a otro soberano o al papa** sobre alguien es `asks_power`.
- **Quien acusa a otros de su mismo grupo** ante el rey es `asks_power`, y no `self`.
- **Pescadores y salineros** van en `land`, a falta de un valor propio.
- **Quien se declara rebelde o prófugo por un trámite** es `neither`.

## What has no field yet

- **La pesca, las salinas y el servicio en galeras** no tienen modo de vida propio.
- **Quien ha sido cautivo y está rescatado** no es ni `enslaved` ni `freed` en el sentido de la lista. Queda como `not_stated` o con el rango de su trabajo.
- **Los animales y los bienes que se cuentan junto a personas** en las cuentas (esclavos entre quesos y yeguas) se ven solo en las palabras.

## Los 331 casos en que no coinciden

| Quién o qué | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- |
| Cayetana, 17 de septiembre de 1876 | Modo de vida | slave_work | service | slave_work | It is what the text shows them doing |
| Cayetana, 10 de agosto de 1878 | Modo de vida | slave_work | service | slave_work | It is what the text shows them doing |
| Julia, 7 de julio de 1880 | Rango | enslaved | not_stated | not_stated | The text does not show their rank |
| Julia, 7 de julio de 1880 | Modo de vida | slave_work | not_stated | not_stated | The text does not say what they live from |
| Moisés Azancot | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Moisés Azancot | Modo de vida | learning | office | learning | It is what the text shows them doing |
| El ciego, en una carta | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Una carta desde la población, en la Gaceta de 1828 | Sexo | not_stated | no_sex | not_stated | The words do not show it |
| Una carta desde la población, en la Gaceta de 1828 | Rango | not_stated | no_rank | not_stated | The text does not show their rank |
| Una carta desde la población, en la Gaceta de 1828 | Modo de vida | not_stated | no_living | not_stated | The text does not say what they live from |
| Un artículo de la Gaceta, 22 de diciembre de 1855 | Sexo | not_stated | no_sex | not_stated | The words do not show it |
| Un artículo de la Gaceta, 22 de diciembre de 1855 | Rango | not_stated | no_rank | not_stated | The text does not show their rank |
| Un artículo de la Gaceta, 22 de diciembre de 1855 | Modo de vida | learning | no_living | learning | It is what the text shows them doing |
| Un artículo de la Gaceta, 9 de septiembre de 1844 | Sexo | not_stated | no_sex | not_stated | The words do not show it |
| Un artículo de la Gaceta, 9 de septiembre de 1844 | Rango | not_stated | no_rank | not_stated | The text does not show their rank |
| Un artículo de la Gaceta, 9 de septiembre de 1844 | Modo de vida | learning | no_living | learning | It is what the text shows them doing |
| Una carta desde Cádiz, 11 de febrero de 1845 | Sexo | not_stated | no_sex | not_stated | The words do not show it |
| Una carta desde Cádiz, 11 de febrero de 1845 | Rango | not_stated | no_rank | not_stated | The text does not show their rank |
| Una carta desde Cádiz, 11 de febrero de 1845 | Modo de vida | not_stated | no_living | not_stated | The text does not say what they live from |
| El joven turco, enfermo | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| El capitán de un barco mercante | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Una carta desde Valladolid, 18 de octubre de 1854 | Sexo | not_stated | no_sex | not_stated | The words do not show it |
| Una carta desde Valladolid, 18 de octubre de 1854 | Rango | not_stated | no_rank | not_stated | The text does not show their rank |
| Una carta desde Valladolid, 18 de octubre de 1854 | Modo de vida | not_stated | no_living | not_stated | The text does not say what they live from |
| La reina Isabel II y las Cortes | Rango | no_rank | mixed | mixed | Members of different ranks speak together |
| La reina Isabel II y las Cortes | Modo de vida | no_living | office | office | It is what the text shows them doing |
| Frailes y personas prudentes de todos los estados | Modo de vida | not_stated | mixed | mixed | It is what the text shows them doing |
| La junta de teólogos | Rango | clergy | no_rank | no_rank | A body or a text that speaks as such has no rank |
| La junta de teólogos | Modo de vida | church | no_living | no_living | A body or a text that speaks as such has no living |
| Luis de Aliaga | Rango | not_stated | clergy | clergy | The text calls the speaker a friar |
| Luis de Aliaga | Modo de vida | not_stated | church | church | It is what the text shows them doing |
| El informante de Salamanca, Rivera | Sexo | male | not_stated | not_stated | The words do not show it |
| La gitana vieja de la posada | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| La gitana vieja de la posada | Modo de vida | not_stated | trade | trade | It is what the text shows them doing |
| L. Bello | Sexo | not_stated | male | male | The text names a man |
| El hospital de la Santa Caridad de Arahal | Sexo | no_sex | group | group | Several people, or a body |
| Jaume Tora | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| El lugarteniente del baile, Azmet Gaceni y los principales de la aljama | Rango | mixed | not_stated | mixed | Members of different ranks speak together |
| El emperador Carlos V y su consejo | Rango | mixed | ruler | mixed | Members of different ranks speak together |
| Los hermanos Amador | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Antonio Álvarez de Alcocer, tesorero de la renta de la seda, y los mercaderes | Rango | mixed | not_stated | mixed | Members of different ranks speak together |
| El hospital de San Juan de Dios | Sexo | no_sex | group | group | Several people, or a body |
| Las cartas antiguas de los reyes | Sexo | group | no_sex | no_sex | A text speaks, and not a person |
| Las cartas antiguas de los reyes | Rango | ruler | no_rank | no_rank | A body or a text that speaks as such has no rank |
| Las cartas antiguas de los reyes | Modo de vida | office | no_living | no_living | A body or a text that speaks as such has no living |
| Maria Torras | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Peyrolet, del barrio de los cagots de Luc | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Bernardo Brusco | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Bernardo Ribalta | Modo de vida | office | not_stated | office | It is what the text shows them doing |
| Juan de Bona Fe, los maestres Jorge, Colalonga, Ángel y Jorge el Griego, y su compañía | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Andrés Caranza, capitán y guía de unos griegos | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Andrés Caranza, capitán y guía de unos griegos | Modo de vida | not_stated | begging | begging | It is what the text shows them doing |
| Unas personas de la isla de La Gomera | Rango | enslaved | not_stated | enslaved | Held as slaves when they speak |
| Unas personas de la isla de La Gomera | Modo de vida | slave_work | not_stated | slave_work | It is what the text shows them doing |
| Leonor de Belvís | Rango | not_stated | noble | noble | The text gives the house as noble |
| Juan Gaspar, de Rosas | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Juan Navarro, de Alicante | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Juan Navarro, de Alicante | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Pedro Sánchez Calero | Rango | not_stated | freed | not_stated | The text does not show their rank |
| Alfonso Rojo | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Alfonso Rojo | Modo de vida | not_stated | arms | arms | It is what the text shows them doing |
| Alfonso de Valladolid, de Guardamar | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Diego López, de Benalmádena | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Diego López, de Benalmádena | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Jaime Ivanyes, de Guardamar | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Jaime Ivanyes, de Guardamar | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Francisco Valenciano | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Francisco Valenciano | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Rodrigo de Herrera | Modo de vida | arms | begging | arms | It is what the text shows them doing |
| Alfonso Moreno, de Alicante | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Alfonso Moreno, de Alicante | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Bernardo de Torres, de Ibiza | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Bernardo de Torres, de Ibiza | Modo de vida | not_stated | arms | arms | It is what the text shows them doing |
| Juana, mujer de Bernardo Gil | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Juan del Prado, de Orihuela | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Juan del Prado, de Orihuela | Modo de vida | not_stated | arms | arms | It is what the text shows them doing |
| Juan Vidal, de Alicante | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Juan Vidal, de Alicante | Modo de vida | not_stated | land | land | It is what the text shows them doing |
| Domingo de Ordis | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Domingo de Ordis | Modo de vida | not_stated | carrying | carrying | It is what the text shows them doing |
| Lope de Chibelz y Miguel de Ycu, arrendadores de las aduanas de Navarra | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Lope de Chibelz y Miguel de Ycu, arrendadores de las aduanas de Navarra | Modo de vida | office | trade | office | It is what the text shows them doing |
| Antonia, mujer de Gabriel Canyelles, carpintero | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Alonso del Río, de Mallorca | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Alonso del Río, de Mallorca | Modo de vida | not_stated | trade | trade | It is what the text shows them doing |
| Sadalla y otros moros retenidos en Menorca | Rango | not_stated | enslaved | enslaved | Held as slaves when they speak |
| Sadalla y otros moros retenidos en Menorca | Modo de vida | not_stated | slave_work | slave_work | It is what the text shows them doing |
| Tomás, de Calabria | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Los cuatro nuevos convertidos | Rango | not_stated | freed | not_stated | The text does not show their rank |
| Juan de Coste, caballero griego | Modo de vida | not_stated | begging | begging | It is what the text shows them doing |
| El conde de Oliva | Modo de vida | not_stated | property | property | It is what the text shows them doing |
| Los señores | Modo de vida | not_stated | property | property | It is what the text shows them doing |
| Juan de Vargas | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Joan de Puigmoltó, por la villa de Alcoy | Modo de vida | not_stated | office | not_stated | The text does not say what they live from |
| El mayordomo de Orduña | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| El mayordomo de Orduña | Modo de vida | office | service | office | It is what the text shows them doing |
| María Juan de Yradi, mujer de Lope | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Antoni Vidal, oficial de Antonia de Alagón | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Antoni Vidal, oficial de Antonia de Alagón | Modo de vida | office | service | service | It is what the text shows them doing |
| Jaume Montull | Rango | not_stated | freed | not_stated | The text does not show their rank |
| Jaume Montull | Modo de vida | not_stated | begging | begging | It is what the text shows them doing |
| Damiana, mujer de Pere Pau Pontgem | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| Los secretarios y la comunidad de los judíos de Cervera | Rango | not_stated | no_rank | no_rank | A body or a text that speaks as such has no rank |
| Los secretarios y la comunidad de los judíos de Cervera | Modo de vida | office | no_living | no_living | A body or a text that speaks as such has no living |
| Pere Miquel Carbonell, archivero real de Barcelona | Modo de vida | office | learning | office | It is what the text shows them doing |
| Catherina, mujer de Galceran Bertran | Rango | not_stated | commoner | commoner | The text shows them living by a trade, service, work, arms or begging |
| «se ha fugado de la cárcel de Huelves», El juez de Cuenca, 2 de septiembre de 1859 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «su libertad, que es frecuentemente el premio de su trabajo», La Gaceta, 27 de septiembre de 1856 | Bien o mal | neither | good | neither | Told as a fact, without praise |
| «que han venido expulsados de la isla de Cuba por causa de conspiracion», Un periódico de Sevilla, febrero de 1845 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «estos infelices se hallan completamente desnudos y reunidos en una cuadra húmeda», Un periódico de Sevilla, febrero de 1845 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «expuestos á contraer enfermedades y á perder quizá la vida», Un periódico de Sevilla, febrero de 1845 | Bien o mal | neither | good | neither | Bare need or bare illness: pity alone does not count |
| «manifestado los mas vivos deseos de ser Christiana», La Gaceta, 1786 | Bien o mal | neither | good | good | The wish to be Christian is told as a merit |
| «una cuerda de hombres y otra de mujeres que por delito de vagancia van destinado», La Gaceta, 22 de agosto de 1856, de otro periódico | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «se trata á aquellos infelices con excesiva dureza», Personas sin nombre | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «No quieren abandonar la casa de sus Príncipes de Orange», Los ancianos y miembros de la comunidad judía de Ámsterdam, diciembre de 1868 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «cuyos sugetos se cree sean fugados de Cárceles», El alcalde de Dehesa de Romanos | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «eran tristes víctimas de las molestias de un viage tan dilatado, y del poco cuid», Personas sin nombre | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «nacieron solo para vivir en el ocio y la mendicidad», Juan Manuel Ballesteros, 20 de febrero de 1842 | Bien o mal | neither | bad | neither | The speaker reports what others hold and does not make it theirs |
| «anhelando desde los 10 abrazar el Catolicismo», La Gaceta, octubre de 1783 | Bien o mal | neither | good | good | The wish to be Christian is told as a merit |
| «habiéndose sublevado el 5 del mismo mes los negros de un ingenio en la jurisdicc», El capitán general de Cuba, 8 de noviembre de 1843 | Bien o mal | bad | neither | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «por haberse fugado del presidio de Málaga», La audiencia de Catalonia, 23 de diciembre de 1820 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «el neófito es un jóven ilustrado», Gente de la ciudad | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «se propone fundar un colegio de los indicados idiomas», Gente de la ciudad | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «se propone fundar un colegio de los indicados idiomas», Gente de la ciudad | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «siempre que se asegure y acredite la libertad con que», La reina Isabel II, a través de Castro, 26 de abril de 1867 | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «que se fugó del arresto», Un juez, enero de 1906 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «reo ausente», Bernardo Lillo, juez de Cazorla, 21 de enero de 1861 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «un albergue cómodo, ventilado y del todo á propósito para aquellos infelices», Un periódico, en la Gaceta de 3 de julio de 1846 | Poder de quien habla | tells | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «le haya concedido facultad de tener estudio abierto de gramática en Madrid», La Gaceta, 23 de septiembre de 1783 | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «promete enseñarlos con un método particular, á fin de que los muchachos puedan i», Pedro Melitón de Nieva | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «se ausentó de esta Corte, sin voluntad de su amo, un Negro, esclavo, llamado Est», El dueño, a través de la Gaceta de 19 de agosto de 1794 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «los infelices gallegos, que huyendo del hambre se vieron trasladados á extrañas », La mayoría de la comisión, Arias Uría, Bayarri y Carballo, 18 de junio de 1855 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «una fuerza mayor, la miseria, le obligaba á abandonar sus hogares», La mayoría de la comisión, Arias Uría, Bayarri y Carballo, 18 de junio de 1855 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «una litografía, cuya piedra se presentó, de D. Manuel Silvestre Lopez», La Gaceta, 22 de enero de 1841 | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «se fugó de su casa en Enero del presente año», El capitán Brahim Querris, súbdito de Marruecos | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «haberse sublevado unos cuantos negros en una hacienda del pueblo de Toa-baja», La Gaceta, 10 de mayo de 1843 | Bien o mal | bad | neither | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «la misma que dias ántes nos insultó con su cañon», Un corresponsal, en la Gaceta de 5 de mayo de 1858 | Poder de quien habla | tells | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «le mostrò el Santo à Mahoma en las penas que padece», La gente | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «D. Vicente Repullés, ciego, que le auxîlia en la enseñanza», La Gaceta, 1843 | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «haber socorrido en sus propias casas á los verdaderos pobres», La hermandad de caridad de Alicante, en la Gaceta de 25 de enero de 1788 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «á 150 personas de todas edades y sexôs, totalmente desamparadas», La hermandad de caridad de Alicante, en la Gaceta de 25 de enero de 1788 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «de correccion para mugeres de vida licenciosa», La hermandad de caridad de Alicante, en la Gaceta de 25 de enero de 1788 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «para poder formar luego unos vecinos útiles al Estado», La hermandad de caridad de Alicante, en la Gaceta de 25 de enero de 1788 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «aun se encuentran detenidos gubernativamente en cárceles, arsenales y presidios », El Gobierno del rey Alfonso XII, febrero de 1875 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «se creen independientes y aman con pasion su libertad», La Gaceta, 16 de julio de 1841 | Bien o mal | neither | cannot_tell | neither | It tells what they feel; praise is possible, but the words do not give it |
| «por sospechas de que fueran robadas por los quinquilleros», La Guardia Civil, 28 de enero de 1873 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «los cuales se fugaron de la cárcel de Martorell», Acisclo Casanovas y Fossé, juez interino de Igualada, 6 de abril de 1888 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «llevaban dos escopetas de dos cañones», Juan Aragónés, juez de Palencia, 3 de octubre de 1873 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «hace que el dueño y el esclavo se corrompan y depraven mútuamente», La comisión de legislación de las Cortes, 1837 | Bien o mal | neither | bad | neither | Both sides are named alike, and slavery is what is blamed |
| «como el instrumento necesario, como el medio único de asegurar aquellos interese», No se dice | Poder de quien habla | not_stated | tells | not_stated | Nothing says who speaks |
| «la miserable y tristísima situación que han sufrido sus desgraciados habitantes», El Gobierno, en la Gaceta de 4 de mayo de 1927 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «se fugó de la carcel pública en 20 del corriente», La audiencia de Asturias, 23 de diciembre de 1820 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «para venderlos quando puedan, como otro qualquier efecto comerciable», El rey Carlos IV, 28 de febrero de 1789 | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «el abandono en que se miraban estos infelices despues de su lactacion», La Gaceta, 5 de septiembre de 1783 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «es alto, bien parecido, color bueno, poca barba», El juez de instrucción de Ciudad Rodrigo, 3 de enero de 1883 | Bien o mal | neither | good | neither | Told as a fact, without praise |
| «por haberse ausentado en el acto», El juez de instrucción de Ciudad Rodrigo, 3 de enero de 1883 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «haber tenido siempre vivos deseos de su agregacion á la Religion Católica», José María Joaquín | Bien o mal | neither | good | good | The wish to be Christian is told as a merit |
| «como autores del robo y muerte de Bernal», Francisco Martínez y otros dos presidiarios | Poder de quien habla | beside | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «la irregular conducta que observaba», Su padre | Poder de quien habla | beside | decides | beside | The speaker deals with them and has no office over them |
| «comenzando por el empedrado de diferentes calles de esta ciudad», Una junta municipal, en la Gaceta de 10 de marzo de 1812 | Poder de quien habla | tells | owner | owner | The speaker owns them, or hires and pays them |
| «ó fugádose de algún establecimiento penal», La Guardia Civil | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «pueden ya regresar á su país cuando les convenga», El rey Alfonso XII, junio de 1877 | Bien o mal | good | neither | good | The words protect them, admit them or let them do something |
| «había sido maltratado de obra por la familia de éste», Julia, 7 de julio de 1880 | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «unido este conocimiento al del hebreo y árabe que posee», La Gaceta, 20 de diciembre de 1825 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «sabe guisar, coser y aplanchar», Gerónima Velasco y Polonia Nicolasa Parrilla, a través de la Gaceta de 2 de agosto de 1808 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «tiene personas que la abonen», Gerónima Velasco y Polonia Nicolasa Parrilla, a través de la Gaceta de 2 de agosto de 1808 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «declarar rebeldes á las procesadas hasta que sean habid», El juez de Toro, 18 de junio de 1879 | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «solicitando se las declare rebeldes», El fiscal | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «la obra de redención social y económica de los indígenas», El Gobierno de Franco, en el boletín de 2 de octubre de 1938 | Bien o mal | neither | good | neither | It tells what they feel; praise is possible, but the words do not give it |
| «rescate de 58 jóvenes en poder de los mismos», Eduardo Dato, ministro, 10 de febrero de 1903 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «Podrán asimismo ser declarados peligrosos como antisociales», Cándido Casanueva y Gorjón, ministro de Justicia, 17 de julio de 1935 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «por expendición de moneda falsa», No se dice | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «por su fidelidad al Rey nuestro Señor», La lista de Caracas, 3 de junio de 1818 | Poder de quien habla | decides | tells | tells | The speaker has no power over them and only tells it |
| «se le confirió la nobleza personal», La lista de Caracas, 3 de junio de 1818 | Poder de quien habla | decides | tells | tells | The speaker has no power over them and only tells it |
| «se le confirió la nobleza personal», La lista de Caracas, 3 de junio de 1818 | Bien o mal | good | neither | good | The words protect them, admit them or let them do something |
| «recibió el convértido los santos Sacramentos», Una carta desde la población, en la Gaceta de 1828 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «tres funcionarios especiales nombrados por el Gobierno superior con el nombre de», La Asamblea Nacional, 22 de marzo de 1873 | Bien o mal | neither | good | neither | A step of the court or the army: no word on what they are like |
| «que padecia una monomanía homicida», Los médicos de la casa | Poder de quien habla | asks_power | tells | asks_power | It is said before a body that decides |
| «hurtadas, según sospechas, por unos quinquilleros», Gente, no se dice quién | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «sabe escribir, contar», Un joven | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «serán apartados de la de sus padres, que fueren vagos y sin oficio», El rey Carlos III | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «aparecerá al ver de algunos la mas necesitada por su corta edad», Algunas personas | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «para que le reduxesse à nuestra Santa Fè», El rey viejo | Poder de quien habla | decides | owner | owner | The speaker owns them, or hires and pays them |
| «dió á conocer el método que habia inventado para enseñar la música á los ciegos», Luis Zoilo de Cuencas, en la Gaceta de 6 de diciembre de 1817 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «la compra-venta de mujeres jóvenes destinadas á tratos inmorales», El Gobierno | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «la compra-venta de mujeres jóvenes destinadas á tratos inmorales», El Gobierno | Bien o mal | good | neither | good | It denounces what is done to them |
| «alejando á los forasteros», El gobernador de la provincia | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «hacer una completa leva de vagos y de otras personas de dudosos antecedentes», Gente, no se dice quién | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «Wals á toda orquesta, compuesto por el alumno Cayetano Pullés», Un periódico de Barcelona, 1 de diciembre de 1844 | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «un alzamiento de los negros de tres ingenios en la jurisdiccion de Cimarrones», El gobernador de Cuba, 29 de marzo de 1843 | Bien o mal | bad | neither | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «Hurtos 1.100», La dirección de prisiones, en la Gaceta de 15 de julio de 1862 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «Infanticidio 70», La dirección de prisiones, en la Gaceta de 15 de julio de 1862 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «Vagancia y mendicidad 10», La dirección de prisiones, en la Gaceta de 15 de julio de 1862 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «Inútiles 144», La dirección de prisiones, en la Gaceta de 15 de julio de 1862 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «Reincidentes 275», La dirección de prisiones, en la Gaceta de 15 de julio de 1862 | Poder de quien habla | decides | tells | decides | The speaker holds, governs or can order those spoken of |
| «se ha casado el reo en la capilla con una presa j encausada por delito de infant», Gente en Badajoz | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «Dementes acomodados que pagan estancias en los establecimientos donde se hallan», El Gobierno, en la Gaceta de 7 de octubre de 1848 | Poder de quien habla | decides | tells | tells | The speaker has no power over them and only tells it |
| «recibieron el santo y noble carácter de cristianos», El Heraldo, copiado por la Gaceta, 6 de mayo de 1844 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «un conato de sublevacion hecho el dia de S. Fernando por los negros de la Habana», Quienes llegaron en un barco a El Havre | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «un conato de sublevacion hecho el dia de S. Fernando por los negros de la Habana», Quienes llegaron en un barco a El Havre | Bien o mal | bad | neither | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «el moreno libre Julian Povea», Pedro Menocal y Ramos, 31 de mayo de 1831 | Poder de quien habla | asks_power | tells | asks_power | It is said before a body that decides |
| «son generalmente orgullosos, maliciosos, cobardes y perezosos hasta lo sumo», Un oficial de la expedición española, en la Gaceta de 23 de agosto de 1858 | Poder de quien habla | beside | tells | beside | The speaker deals with them and has no office over them |
| «los cuales permanecen toda su vida en la mayor inercia», Un oficial de la expedición española, en la Gaceta de 23 de agosto de 1858 | Poder de quien habla | beside | tells | beside | The speaker deals with them and has no office over them |
| «hacen un papel secundario y muy degradado», Un oficial de la expedición española, en la Gaceta de 23 de agosto de 1858 | Poder de quien habla | beside | tells | beside | The speaker deals with them and has no office over them |
| «por sus resultados le ha declarado prófugo esta corporación», Cecilio Sanz, alcalde de Arenas de San Pedro, abril de 1878 | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «sabe coser todo género de ropa, lava y aplancha», La Gaceta de 12 de julio de 1808 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «cuantos evitaron la deportacion y destierro refugiándose en pais extranjero», La reina Isabel II y las Cortes | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «usa reloj y está vestido decentemente», El juez de Cazorla, 20 de noviembre de 1886 | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «los que se dice ser autores del hurto de dicha burra», Gente del pueblo, sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «andan diferentes Quadrillas de Ladrones agavillados», Personas a las que no se nombra | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «la suposicion de ser Ministros de nuestra Real Persona, llevando despachos falso», Personas a las que no se nombra | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «del grave desorden con que viven los Gitanos», Noticias cuyo portador no se nombra | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «a cometer robos, y otros insultos», Noticias cuyo portador no se nombra | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «era suficient de la far», Las cuentas de la villa de Riscle | Poder de quien habla | decides | owner | owner | The speaker owns them, or hires and pays them |
| «ina estava tocada de la dicha emfermedad de San [Lazaro]», El licenciado Enciso | Poder de quien habla | asks_power | tells | asks_power | It is said before a body that decides |
| «serian muy aproposito para reforzar las galeras de chusma», Pedro Alós | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «los últimos Moriscos que todavía quedaron rebelados en las Sierras deste Reyno, », Luis Carrillo de Toledo, marqués de Caracena | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «El tipo de la bruja es siempre el de la mujer vieja, pobre y sucia», Rafael Salillas | Bien o mal | bad | neither | neither | The speaker reports what others hold and does not make it theirs |
| «la bruja más reconocida como tal», El informe de Fuentepelayo | Bien o mal | bad | neither | neither | The speaker reports what others hold and does not make it theirs |
| «algunos obreros temporeros que huyen cuando cobran los jornales sin pagar en la », Ciento veintitrés comerciantes libres | Poder de quien habla | beside | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «for which and the reckoning they had exchanged their own beautiful borrico», George Borrow | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «I did it a private mischief», La gitana vieja de la posada | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «Is there not a false brother in this foros», Un gitano pobre de Granada | Poder de quien habla | self | beside | self | The speaker belongs to the group and speaks for it |
| «las mujeres de los obreros, en número de unas quinientas, lanzáronse á la calle », El periódico | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «viven como semisalvajes, medio vestidos», Una persona respetable | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «los pobres “vaqueiros”», Carlos Miranda | Bien o mal | neither | good | neither | Bare need or bare illness: pity alone does not count |
| «hun sclau negre stimat Cent cinquanta ll(iu)res», El oficial del rey en Alghero | Poder de quien habla | tells | decides | tells | The speaker lists or tells, and decides nothing here |
| «estaban tocados del dicho mal de San Lazaro», El médico Enciso | Poder de quien habla | asks_power | tells | asks_power | It is said before a body that decides |
| «en res no es obligada», Eça | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «pro egregio et magnifico viro Petro comite In egipto minori», La reina María de Aragón | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «christianorum perfidis persecutoribus», El emperador Carlos V y su consejo | Poder de quien habla | decides | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «a sarracenis Inimicis nostre sancte fidei Catholice», El emperador Carlos V y su consejo | Poder de quien habla | decides | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «non absque eorum animarum et vite periculo», Los cautivos liberados y sus parientes | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «quedo por n(uest)ro mandado Çacarias el Modoni, por off(ici)al de tintorero», Gaspar Gutiérrez | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «sin perjuiçio del derecho que los d(ic)hos moriscos puedan tener a su libertad», El rey Felipe II | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «su amo le dio no solamente livertad, pero caudal», Alonso García | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «algo coxo de vna pierna», Teresa de Nájera | Poder de quien habla | owner | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «los moros vezinos della se le derrivaron y destruyeron», Pedro de Haro | Poder de quien habla | beside | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «se deguen vendre los dits catius», El rey Fernando II de Aragón | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «ubi famem sitim labores corporeos et etiam alia tormenta pro fide christi paciun», Los parientes de los cautivos | Poder de quien habla | beside | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «fuit venditus quidam servus nacione sarracenorum», Francesc Valls, cirujano | Poder de quien habla | owner | asks_power | owner | The speaker owns them, or speaks for the owner |
| «per causa del Insult e robo fet», El rey Fernando II de Aragón | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «la qual estaba enferma de enfermedad de lepra», Diego Martínez de Enciso, médico | Poder de quien habla | asks_power | tells | asks_power | It is said before a body that decides |
| «los expellin e foragitau de tots los officis dela dita Aljama», Bonjua Jona, Yento de Palencia, Benvenist Cohen y cinco más | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «los expellin e foragitau de tots los officis dela dita Aljama», Bonjua Jona, Yento de Palencia, Benvenist Cohen y cinco más | Bien o mal | good | bad | bad | It is used against them |
| «p(ri)uilegiu(m) memoratu(m) et Insaculacione(m) Infringere nitu(n)tur», Los principales de la aljama | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «tacito de dicto p(ri)uilegio et Insaculac(i)one litteras a nob(is) obtinueru(n)t», Los principales de la aljama | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «per singulas domos disperse vagantur et habitant», El rey Fernando II de Aragón | Bien o mal | bad | neither | neither | A step of the court or the army: no word on what they are like |
| «abia tres meses que deseaba ser christiano», Mahamet Candia | Bien o mal | neither | good | good | The wish to be Christian is told as a merit |
| «pareçe estar indiciado de Portuges y Judaiçante», La Inquisición de Aragón | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «auer curado à muchos niños, hombres y Mugeres de mal de ojo», Maria Torras | Bien o mal | good | neither | good | The words praise what they know, do or are |
| «possunt libere se transferre de uno loco In alium licite et Impune», Los moros de Benissanet | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «de la race des condamnés à être pendus aux galères», Un declarante | Poder de quien habla | not_stated | tells | tells | The speaker has no power over them and only tells it |
| «foren tornats en libertat axi los dalt anomenats com molts altres crestians», Don Fadrique, arzobispo de Zaragoza | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «Ab Infidelibus sarracenis sancte catholice fidei nostre perfidis Inimicis», El rey Carlos | Poder de quien habla | decides | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «sarracenis cristianorum perfidis persecutoribus», El rey Carlos | Poder de quien habla | decides | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «ell per la dita condemnacio era privat de officis, honors e beneficis», Joan Mir, de Mallorca | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «q(ue)l mayoral e enfermos q(ue) a la sazon eran en la d(ic)ha casa las escondier», Hearsay | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «la fagan juntamente con los d(ic)hos confadres xpianos viejos», La reina Juana | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «prefatum eius servum et mulum», El infante Juan de Aragón | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «contra sarracenos Sancte et Catholice fidei christiane perfidos Inimicos», El rey Fernando | Poder de quien habla | decides | beside | beside | An enemy or an equal, whom the speaker cannot command |
| «assi sean libres todos los moros y judios que fuyeren», Amet de Muça, Amer Benzale y Mahomet Abenzatal, enviados de Argel | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «non posset In hui(us)mo(d)i causa recte Iudicare», El infante Enrique | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «tratar com a frances de nou vingut de frança», Unos oficiales reales | Bien o mal | neither | bad | neither | A step of the court or the army: no word on what they are like |
| «tenia vn catiu cristia de edat poch menys de xv anys qui en lany p(re)sent fugi», Perot de Toledo y su mujer | Poder de quien habla | beside | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «por ser como es fijo de condenado por el d(ic)ho delito», El Consejo de los Reyes | Bien o mal | neither | bad | bad | It is used against them |
| «todas las mas enfermas e corronpidas del mal de las bubas», Maestre Alonso, cirujano | Bien o mal | neither | bad | bad | It is used against them |
| «por miedo de muerte q(ue) cada dia les amenazaua(n)», Juana de Castriota | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «por el trauajo que pusieron en aderessar el forno y casilla», El tesorero de Balmaseda | Poder de quien habla | tells | owner | owner | The speaker owns them, or hires and pays them |
| «super proclamacione libertat(is) dictorum seruor(um)», Las gentes de La Gomera y de otros lugares, por el procurador de los pobres | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «la relacio(n) que nos fue fecha quel dicho corrador tenia vn fijo y dos fijas di», Somebody sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «la relacio(n) que nos fue fecha quel dicho corrador tenia vn fijo y dos fijas di», Somebody sin nombre | Bien o mal | neither | bad | neither | It denies a fact, and says nothing of what they are like |
| «heretico apostota condempnado y quemada su statua», El rey Fernando, Burgos, 28 de febrero de 1512 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «q(ue) se fuyo por miedo delos Inquisidores», El rey Fernando, Burgos, 28 de febrero de 1512 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «q(ue) se fuyo por miedo delos Inquisidores», El rey Fernando, Burgos, 28 de febrero de 1512 | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «porq(ue) cometio cierta maldat fue echado dela co(n)gregacion», El rey Fernando, Burgos, 28 de febrero de 1512 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «allego libertad», Una esclava negra de Melchor de Monte | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «dela gomera proclama(n)cium libertate(m)», Las gentes de La Gomera | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «los dits moros pretenen esser franchs», Sadalla y otros moros retenidos en Menorca | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «gentes pagana nares et manum sinistram absciserunt et etiam manum aliam obtrunca», Tomás, de Calabria | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «cierto delicto de que le Inculpauan», Unos oficiales reales | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «stan en tanto peligro de renegar n(uest)ra santa fe catholica», La princesa Juana, Valladolid, 7 de septiembre de 1558 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «qui i(n) vasconie partibus p(ro) leprosis sunt h(ab)iti», Bernard de Navalles y otros vecinos de Monzón | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «aco redundaria a total destructio de dita moreria», El rey Fernando, Sevilla, 1508 | Bien o mal | neither | good | good | It is said to defend them from a burden or a charge |
| «ellos estan […] apartados del seruicio de dios», La princesa Juana, Valladolid, 23 de diciembre de 1554 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «vinyeron a hazer daño a los xpianos destos mys Reynos e cabtivaron», Los cuatro nuevos convertidos | Bien o mal | neither | bad | bad | It is used against them |
| «patria et fortunis omnibus privati vitam Inhumanam et crudelissimam sustinendo», Personas sin nombre | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «lo qual seria la total perdicion de aquellos», El baile general | Bien o mal | neither | good | good | It is said to defend them from a burden or a charge |
| «siendo los nuevos convertidos en tercio dela ciudad y pagando muchos cargos de a», El baile general | Bien o mal | neither | good | good | It is said to defend them from a burden or a charge |
| «hauem deliberat de trametre a vendre alguns catius moros», El rey Fernando, Murcia, 22 de mayo de 1488 | Poder de quien habla | decides | owner | owner | The speaker owns them, or hires and pays them |
| «llevaron della muchos xpianos entre los q(ua)les fue el d(ic)ho su padre», Pedro de Aben Alel, nuevo convertido de Berja | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «fogia en les parts o muntanyes de Cerdanya», El rey Fernando, Girona, 8 de octubre de 1503 | Poder de quien habla | decides | owner | owner | The speaker owns them, or hires and pays them |
| «com a bens vacants es stat fet n(ost)re», El rey Fernando, Girona, 8 de octubre de 1503 | Poder de quien habla | decides | owner | owner | The speaker owns them, or hires and pays them |
| «saquearlos como se hizo en tiempo dela germania», Los señores | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «por algun tiempo dexeys y pongays en deposito las armas q(ue) teneys», El rey Carlos, Valladolid, 18 de mayo de 1537 | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «por redemir la vexacion q(ue) reciben y sienten los nuevos convertidos», El rey Carlos, Barcelona, 22 de abril de 1538 | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «se tomen a mano dela Justicia y se trayan al collegio», El rey Carlos, Madrid, 18 de octubre de 1539 | Bien o mal | bad | neither | bad | The words belittle, blame or bar them |
| «no(n)nullos Insule dela gomera proclamantes libertate(m)», Gentes de La Gomera, con Bartolomé Hernando y el procurador de los pobres | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «dela gomera p(ro)clamantib(us) libertate(m)», Gentes de La Gomera | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «por despacho de los quatro esclauos por concierto», El mayordomo del marqués de Santa Cruz | Poder de quien habla | owner | beside | owner | The speaker owns them, or speaks for the owner |
| «estavan tocados de enfermedad de San Lazaro», Personas sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «fugi dell una sclava sua mora appellada Mariem», Joan Cristià | Bien o mal | neither | bad | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «fazen andar fuydos de sus casas por los montes», Menén Coque de Cangas, por los vaqueiros y labradores de Valdés, Tineo y Corias | Poder de quien habla | self | asks_power | self | The speaker belongs to the group and speaks for it |
| «todos los vecinos de la dicha tierra son robados e destruydos», Menén Coque de Cangas, por los vaqueiros y labradores de Valdés, Tineo y Corias | Poder de quien habla | self | asks_power | self | The speaker belongs to the group and speaks for it |
| «se passaron en tierras de mosiur de bandoma», Los inquisidores de Aragón | Bien o mal | bad | neither | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «en reconexence de lor chrestianetat et séparation», P. de Balauc, guarda de Moumour, 4 de agosto de 1471 | Bien o mal | neither | bad | neither | A step of the court or the army: no word on what they are like |
| «fonch mes enla p(re)so hun sclau de nacio de turchs», Francesc Salavert, carcelero de Barcelona | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «lo dit sclau fugi dela dita preso», Francesc Salavert, carcelero de Barcelona | Poder de quien habla | decides | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «Mariam proclamantem libertatem», María | Bien o mal | neither | good | good | They claim to be free against those who hold them |
| «los dits moros se son morts e·s moren de pestilencia», Personas sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «puesto en la Madalena desta villa por enfermo de lepra», Personas sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «se fue a Panplona a reçevir el santo jubileo», Personas sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «no le a querido reçevir la serora della», Personas sin nombre | Poder de quien habla | not_stated | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «pro dicta petenda Elemosina de ambulare», El rey Fernando, Barcelona, 29 de agosto de 1506 | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «diversos moros estrangeros y no nadivos dela dicha moreria», La comunidad de los moros de Zaragoza | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «diversos moros estrangeros y no nadivos dela dicha moreria», La comunidad de los moros de Zaragoza | Bien o mal | neither | bad | neither | It denies a fact, and says nothing of what they are like |
| «catiuando sus mugeres y hijos sin perdonar a nadi», La princesa Juana, Valladolid, 27 de noviembre y 14 de diciembre de 1558 | Bien o mal | neither | good | good | The words show them as wronged or forced, and not only as poor |
| «petere et acaptare elemosinas et suffragia», El rey Fernando, Mallorquí, 24 de octubre de 1510 | Bien o mal | neither | good | good | The words protect them, admit them or let them do something |
| «se son absentats o apartats apres q(ue) han vista la rigor», El príncipe Enrique, Barcelona, 21 de junio de 1482 | Bien o mal | neither | good | neither | Flight, revolt or being wanted, told without blame: a bare fact |
| «quinse esclavos de la presa que hiso la galeota q se vendieron en Mecina», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «con los esclavos que lleva a Ancona a rescatar», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «por una esclava negra ciento y dies ducados», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «a vicencio esclavo, por dos sillas siete ducados», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «por la cura q hizo a los esclauos de casa», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «a Usain de costantinopla por otros tantos que ha gastado para la despensa de cas», El contable del marqués de Santa Cruz, Nápoles, 1568 a 1578 | Poder de quien habla | tells | beside | tells | The speaker lists or tells, and decides nothing here |
| «sed Christianorum natura originem traxerat», Pere Miquel Carbonell, archivero real de Barcelona | Bien o mal | good | neither | neither | Told as a fact, without praise |
| «de amagat ella manjaria e no feu dit dejuni», Joana Libiana, viuda | Bien o mal | good | neither | good | It is said to defend them from a burden or a charge |
| «aço deya trahent se scarn», Marquesa, mujer de Pau Badia | Poder de quien habla | self | asks_power | asks_power | The words are said before somebody who decides: they report or ask |
| «aço deya trahent se scarn», Marquesa, mujer de Pau Badia | Bien o mal | neither | bad | bad | It is used against them |
| «pensant e creent era cosa bona e sancta», Gabriel Rabacer, sastre | Bien o mal | neither | good | neither | It denies a fact, and says nothing of what they are like |
| «ella no pensava lavons que guardar la ley de Moyses e dels Juheus fos peccat», Isabel, mujer de Francesc Pallares | Bien o mal | neither | good | good | It is said to defend them from a burden or a charge |

## Años corregidos el 29 de diciembre de 2026

El año de una voz es el de sus palabras. En 255 voces de `quien-habla-16`, `-17`, `-18` y `toledo-joaquin-santa-teresa-1758-01` se había puesto otro:

- **El de la edición moderna o del libro que las copia** (25 voces): los textos de los agotes que imprime Michel en 1847 son de 1515 a 1817; el edicto de los Reyes Católicos, de 1492 y no de 1887; las conversaciones de Borrow, de 1836 y 1839 y no de 1841.
- **El del primer documento del volumen o del expediente** (230 voces): el registro de la Corona de Aragón de 1530 a 1536, el de cédulas de 1575 a 1579, el libro de Carbonell de 1482 a 1507.

Cómo se decidió: para cada voz se buscó el pasaje donde están sus palabras y se tomó la fecha escrita en él; si no la lleva, la de los hechos y afirmaciones que esta base saca de ese mismo pasaje. Si habla en varios, el año más antiguo. Los expedientes de causa y las ediciones se leyeron uno a uno. En 11 voces ningún texto da el año, o hablan en textos separados por tres siglos, y se quedan sin él. Cada cambio guarda el año de antes y la razón en `corrections`.

**Lo que no se sabe:** unas 60 voces más, casi todas de expedientes de uno a cuatro años de duración, hablan en pasajes sin fecha y conservan el año en que empieza el expediente. Vale como aproximación, no como fecha leída. La más ancha es la de los testigos del capitán de Abanilla (1614 a 1626).
