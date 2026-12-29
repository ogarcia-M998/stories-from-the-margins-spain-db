# La Gaceta, requisitorias y citaciones (1): quién habla dentro de quién

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026. **Un solo lector**
- **De dónde salen las palabras:** de pasajes que ya estaban en la base. No se volvieron a mirar las imágenes, y no hay pasajes nuevos
- **Cómo se lee este archivo:** [docs/SAYINGS.es.md](../../docs/SAYINGS.es.md)

**No añade ninguna afirmación a la base y no cambia ninguna.** Son 154 documentos en 180 textos, con 260 dichos, 1228 declaraciones y 1314 posturas. Que alguien diga algo de otro no prueba que fuera así.

## Qué se descompuso

Óscar pidió el 28 de diciembre de 2026 descomponer enteros todos los textos que ya estaban en la base. Lo último es la gaceta: primero los avisos de los juzgados, que siguen una misma fórmula, y después lo demás.

Son avisos de una misma fórmula, y los separó un programa: abajo, en «Cómo se hizo», dice qué se leyó por ojo y qué no. Las fórmulas de escribano sin nada que se afirme, se niegue o se mande no tienen dicho propio.

## Lo que se ve

- **El juez manda buscar o citar, y al hacerlo da un nombre.** De los 180 avisos, 130 llaman a la persona quinquillero o quincallero, 15 gitano y 6 buhonero o vendedor ambulante. Es la palabra del juez o de quien le informó, y no lo que la persona dijo de sí.
- **Una causa no es una condena.** El aviso dice que la persona tiene una causa, y así está anotado. Lo más frecuente es hurto (41), robo (24), lesiones (13), estafa (9), disparo (5). Un ejemplo: «hurto de caballerías».
- **No tener casa fija se escribe como una seña.** Aparece en 12 avisos, con palabras como «sin residencia fija». En 75 se dice además que no se sabe dónde está la persona, y en 64 se describen su cuerpo o su ropa.
- **El castigo por no venir va siempre con un «si».** En 56 avisos se amenaza con la rebeldía. Está como condición, no como algo que pasó.
- **A veces el nombre es solo una impresión.** En 1 avisos el juez escribe que lo parecen: «al parecer». Ahí la postura lleva una marca que la debilita.
- **19 avisos llaman a testigos o perjudicados, o a mozos para las quintas.** A ellos no se les anota ninguna causa.
- **Cómo se hizo.** Estos avisos repiten una misma fórmula. Un programa (`warrants.py`) separó sus partes por las palabras del propio aviso. Después se miraron por ojo la lista de personas citadas y los casos dudosos, y se leyeron enteros 28 avisos sorteados entre los de todos los lotes. No se leyeron enteros los demás: puede quedar algún nombre sin recoger cuando la letra está mal reconocida.
- **Qué falta.** La edad, la vecindad y el estado civil no están aquí como dichos: ya son afirmaciones de la base.
- **Qué hay aquí.** 180 requisitorias y citaciones de la *Gaceta de Madrid*. No son una muestra de los archivos ni de la Gaceta: son los avisos que ya estaban en la base, que se buscaron por palabras como «quinquillero» y «gitano».


## Con qué cuidado hay que leerlo

- **El juicio de un solo lector es provisional.** Las interpretaciones van firmadas y dicen cuánta seguridad tienen.
- **Muchos pasajes empiezan o acaban a media frase.** Cuando no se ve quién habla, el texto dice «not named» y anota la duda.
- **Varios pasajes de un mismo documento repiten el mismo trozo.** La declaración se anotó una vez, con las palabras de uno de ellos.
- **La base no es una muestra de los archivos.** El sorteo representa lo que la base tiene, y no lo que hubo.

## What has no field yet

- **Quién traduce, resume o copia.** Muchos dichos llegan por un resumen del fiscal o de la ejecutoria. Está como una voz que cuenta, y no se puede buscar aparte.
- **Que alguien está presente y calla.** Hoy solo cabe en una duda o en una interpretación.

## Pasajes que no entran en ningún texto

Repiten lo que ya dicen los pasajes usados del mismo documento, o son cuentas, fechas, trámites y detalles de prueba que no dicen nada nuevo de una persona o de un grupo. Quien los quiera descomponer los encuentra aquí.

- `T-8b3792ced0bd` (F-6b29b0aa5c28)
- `T-ed768099bd52` (F-81592370816c)
- `T-fb3af8e915c5` (F-6b29b0aa5c28)

## Los textos

| Texto | Documento | Pasajes | Qué es |
| --- | --- | --- | --- |
| dichos-gaceta-01-000 | [Gaceta de Madrid, 1852/6703](https://www.boe.es/datos/pdfs/BOE//1852/6703/A00004-00004.pdf) | 4 | A search of Isidro Echevarría, Francisco Virosta and Luis Atilano. |
| dichos-gaceta-01-003 | [Gaceta de Madrid, 1883/343](https://www.boe.es/datos/pdfs/BOE//1883/343/A00756-00760.pdf) | 4 | A search of Andrés Gallego García: theft, Lorca. |
| dichos-gaceta-01-004 | [Gaceta de Madrid, 1898/019](https://www.boe.es/datos/pdfs/BOE//1898/019/A00199-00200.pdf) | 2 | A summons of Higinio Simón Lobera, Alustante. |
| dichos-gaceta-01-005 | [Gaceta de Madrid, 1900/166](https://www.boe.es/datos/pdfs/BOE//1900/166/A01287-01290.pdf) | 2 | A search of Manuel Menéndez Bonilla and Antonio Ruiz Portillo, Coria. |
| dichos-gaceta-01-006 | [Gaceta de Madrid, 1922/132](https://www.boe.es/gazeta/dias/1922/05/12/pdfs/D00577-00600.pdf) | 1 | A search of Rafaela Fernández, María Fernández and Dolores: fraud, Priego de Córdoba. |
| dichos-gaceta-01-007a | [Gaceta de Madrid, 1901/108](https://www.boe.es/datos/pdfs/BOE//1901/108/A00263-00267.pdf) | 5 | A search of Ramón Gutiérrez: damage, Astorga. |
| dichos-gaceta-01-007b | [Gaceta de Madrid, 1901/108](https://www.boe.es/datos/pdfs/BOE//1901/108/A00263-00267.pdf) | 3 | A search of Antonio Palacio Expósito: theft of money, Santoña. |
| dichos-gaceta-01-009 | [Gaceta de Madrid, 1878/043](https://www.boe.es/datos/pdfs/BOE//1878/043/A00360-00363.pdf) | 7 | A search of José Martínez Santos, Félix Álvarez Martínez, Inés Martínez Fernández and Francisco Nieto y Montero: theft of horses, mules or donkeys, Fuente. |
| dichos-gaceta-01-012 | [Gaceta de Madrid, 1869/270](https://www.boe.es/datos/pdfs/BOE//1869/270/A00003-00004.pdf) | 3 | A search of Matías Muñiz Vázquez: fraud, Astorga. |
| dichos-gaceta-01-013 | [Gaceta de Madrid, 1905/256](https://www.boe.es/datos/pdfs/BOE//1905/256/A00988-00991.pdf) | 2 | A search of Antonio Notario and Cayetano: theft, Arenas de San Pedro. |
| dichos-gaceta-01-015 | [Gaceta de Madrid, 1878/288](https://www.boe.es/datos/pdfs/BOE//1878/288/A00137-00141.pdf) | 5 | A search of José Bañón Berenguer: robbery, Madrid. |
| dichos-gaceta-01-016 | [Gaceta de Madrid, 1861/212](https://www.boe.es/datos/pdfs/BOE//1861/212/A00003-00003.pdf) | 1 | A search of Juan Moreno Huertas: breaking a sentence, Valladolid. |
| dichos-gaceta-01-017 | [Gaceta de Madrid, 1881/143](https://www.boe.es/datos/pdfs/BOE//1881/143/A00560-00562.pdf) | 5 | A search of Francisco Mena y Román: killing, Escalona. |
| dichos-gaceta-01-018 | [Gaceta de Madrid, 1907/185](https://www.boe.es/datos/pdfs/BOE//1907/185/A00046-00051.pdf) | 2 | A search of Joaquín Muñoz Cortés. |
| dichos-gaceta-01-019 | [Gaceta de Madrid, 1904/062](https://www.boe.es/datos/pdfs/BOE//1904/062/A00886-00891.pdf) | 2 | A search of Manuel Pérez Lorito, La Almunia. |
| dichos-gaceta-01-020 | [Gaceta de Madrid, 1874/138](https://www.boe.es/datos/pdfs/BOE//1874/138/A00445-00448.pdf) | 3 | A search of Pedro de Castro Ortega: forgery, Murcia. |
| dichos-gaceta-01-021a | [Gaceta de Madrid, 1886/348](https://www.boe.es/datos/pdfs/BOE//1886/348/A00805-00807.pdf) | 3 | A search of José Cáncer Sierra: resisting the authorities. |
| dichos-gaceta-01-021b | [Gaceta de Madrid, 1886/348](https://www.boe.es/datos/pdfs/BOE//1886/348/A00805-00807.pdf) | 4 | A summons of Andrés Mateo Mateo and Juan Domingo Mateo Mateo: firing a gun, Almansa. |
| dichos-gaceta-01-022 | [Gaceta de Madrid, 1900/013](https://www.boe.es/datos/pdfs/BOE//1900/013/A00149-00151.pdf) | 4 | A search of Clementa Herrán Cebrián, Puente de. |
| dichos-gaceta-01-023 | [Gaceta de Madrid, 1902/125](https://www.boe.es/datos/pdfs/BOE//1902/125/A00578-00582.pdf) | 2 | A summons of Manuel Martínez Hernández, Arnedo. |
| dichos-gaceta-01-025a | [Gaceta de Madrid, 1877/294](https://www.boe.es/datos/pdfs/BOE//1877/294/A00228-00230.pdf) | 9 | A search of Marcelina Lozano Fernández, Manuela Jiménez Damiano, María Bustamante Jiménez and Paz Heredia Cortés: theft, Riaza. |
| dichos-gaceta-01-025b | [Gaceta de Madrid, 1877/294](https://www.boe.es/datos/pdfs/BOE//1877/294/A00228-00230.pdf) | 1 | A search of Andrés Arangüez Lozano: theft of livestock, Riaza. |
| dichos-gaceta-01-028a | [Gaceta de Madrid, 1888/234](https://www.boe.es/datos/pdfs/BOE//1888/234/A00549-00552.pdf) | 3 | A search of Francisco de la Iglesia: theft of horses, mules or donkeys, León. |
| dichos-gaceta-01-028b | [Gaceta de Madrid, 1888/234](https://www.boe.es/datos/pdfs/BOE//1888/234/A00549-00552.pdf) | 4 | A search of José Virosta, Feliciana Altivérez Sución, Tomasa González and Rosa Santa María: robbery, Briviesca. |
| dichos-gaceta-01-030 | [Gaceta de Madrid, 1892/237](https://www.boe.es/datos/pdfs/BOE//1892/237/A00746-00750.pdf) | 2 | A search of Andrés Mateo Mateos: killing, Hellín. |
| dichos-gaceta-01-032 | [Gaceta de Madrid, 1904/251](https://www.boe.es/datos/pdfs/BOE//1904/251/A00839-00843.pdf) | 2 | A search of Jerónimo de San Segundo, Puente del Arzobispo. |
| dichos-gaceta-01-034 | [Gaceta de Madrid, 1877/291](https://www.boe.es/datos/pdfs/BOE//1877/291/A00199-00205.pdf) | 5 | A search of Juan Ríos Ventura, Tuy. |
| dichos-gaceta-01-035 | [Gaceta de Madrid, 1906/052](https://www.boe.es/datos/pdfs/BOE//1906/052/A00704-00708.pdf) | 2 | A search of Pedro Bargas Santos: theft of money, Mérida. |
| dichos-gaceta-01-036 | [Gaceta de Madrid, 1858/042](https://www.boe.es/datos/pdfs/BOE//1858/042/A00004-00004.pdf) | 3 | A search of Manuel Pérez Blasco: theft of horses, mules or donkeys, Soria. |
| dichos-gaceta-01-037a | [Gaceta de Madrid, 1902/114](https://www.boe.es/datos/pdfs/BOE//1902/114/A00383-00389.pdf) | 4 | A search of Ricardo López and Juan Díaz: attempted robbery, Cogolludo. |
| dichos-gaceta-01-037b | [Gaceta de Madrid, 1902/114](https://www.boe.es/datos/pdfs/BOE//1902/114/A00383-00389.pdf) | 1 | A summons of Felisa García. |
| dichos-gaceta-01-038 | [Gaceta de Madrid, 1903/339](https://www.boe.es/datos/pdfs/BOE//1903/339/A00850-00853.pdf) | 4 | A search of Fulgencia San Pedro Expósito: theft, Alcalá de Henares. |
| dichos-gaceta-01-039 | [Gaceta de Madrid, 1881/011](https://www.boe.es/datos/pdfs/BOE//1881/011/A00101-00103.pdf) | 5 | A search of José Sánchez Navarro: theft. |
| dichos-gaceta-01-041 | [Gaceta de Madrid, 1896/109](https://www.boe.es/datos/pdfs/BOE//1896/109/A00184-00187.pdf) | 5 | A search of María Silva Galindo and Ana Pérez Cruz: fraud, Albacete. |
| dichos-gaceta-01-042 | [Gaceta de Madrid, 1887/346](https://www.boe.es/datos/pdfs/BOE//1887/346/A00716-00720.pdf) | 4 | A search of Vicente Heredia Campos and María de las Mercedes de la Cruz Cabrera: theft of a donkey. |
| dichos-gaceta-01-043 | [Gaceta de Madrid, 1907/120](https://www.boe.es/datos/pdfs/BOE//1907/120/A00426-00431.pdf) | 3 | A search of Serafín Blanca Fernández, Cádiz. |
| dichos-gaceta-01-044 | [Gaceta de Madrid, 1906/101](https://www.boe.es/datos/pdfs/BOE//1906/101/A00136-00138.pdf) | 3 | A search of Vicente Campos: robbery, Segorbe. |
| dichos-gaceta-01-045a | [Gaceta de Madrid, 1886/331](https://www.boe.es/gazeta/dias/1886/11/27/pdfs/GMD-1886-331.pdf) | 1 | A search of la Rosa, la Chiquinaca o Minina and Mariano Blanco Hermosilla, Palencia. |
| dichos-gaceta-01-045b | [Gaceta de Madrid, 1886/331](https://www.boe.es/gazeta/dias/1886/11/27/pdfs/GMD-1886-331.pdf) | 2 | A search of José Fajardo Alameda, Juanarra and Patricio: robbery, Jaén. |
| dichos-gaceta-01-045c | [Gaceta de Madrid, 1886/331](https://www.boe.es/gazeta/dias/1886/11/27/pdfs/GMD-1886-331.pdf) | 1 | A search of Francisco Cortés Flores: wounding, Úbeda. |
| dichos-gaceta-01-045d | [Gaceta de Madrid, 1886/331](https://www.boe.es/gazeta/dias/1886/11/27/pdfs/GMD-1886-331.pdf) | 1 | A search of Adolfo and Luis: fraud, Chinchón. |
| dichos-gaceta-01-046a | [Gaceta de Madrid, 1877/286](https://www.boe.es/datos/pdfs/BOE//1877/286/A00140-00144.pdf) | 3 | A search of Francisco Jiménez: theft, Talavera de la Reina. |
| dichos-gaceta-01-046b | [Gaceta de Madrid, 1877/286](https://www.boe.es/datos/pdfs/BOE//1877/286/A00140-00144.pdf) | 2 | A search of Juan Escudero y Diaz and Tomás Llombart, Chiva. |
| dichos-gaceta-01-047 | [Gaceta de Madrid, 1904/318](https://www.boe.es/datos/pdfs/BOE//1904/318/A00553-00555.pdf) | 1 | A search of Urbán Zunzurreu García: attempted theft, Pamplona. |
| dichos-gaceta-01-048 | [Gaceta de Madrid, 1862/232](https://www.boe.es/datos/pdfs/BOE//1862/232/A00004-00004.pdf) | 3 | A search of Vicente Andreu y Uceda: abuse, Madrid. |
| dichos-gaceta-01-049 | [Gaceta de Madrid, 1880/198](https://www.boe.es/gazeta/dias/1880/07/16/pdfs/GMD-1880-198.pdf) | 3 | A search of Francisca Perez and María Zarranza: theft, Laguardia. |
| dichos-gaceta-01-050a | [Gaceta de Madrid, 1894/130](https://www.boe.es/gazeta/dias/1894/05/10/pdfs/GMD-1894-130.pdf) | 1 | A search of Vicente Gabri Broto and Esteban Navarlaz García: theft, Boltaña. |
| dichos-gaceta-01-050b | [Gaceta de Madrid, 1894/130](https://www.boe.es/gazeta/dias/1894/05/10/pdfs/GMD-1894-130.pdf) | 1 | A search of Miguel Saavedra: robbery of a mule, Castuera. |
| dichos-gaceta-01-051 | [Gaceta de Madrid, 1883/242](https://www.boe.es/datos/pdfs/BOE//1883/242/A00585-00587.pdf) | 4 | A search of Pío Antonio Cajigos y Ruiz, Cervera del Río Alhama. |
| dichos-gaceta-01-052a | [Gaceta de Madrid, 1888/229](https://www.boe.es/datos/pdfs/BOE//1888/229/A00501-00504.pdf) | 2 | A search of Félix López Lacalle: wounding, Calatayud. |
| dichos-gaceta-01-052b | [Gaceta de Madrid, 1888/229](https://www.boe.es/datos/pdfs/BOE//1888/229/A00501-00504.pdf) | 4 | A search of Domingo Ramírez Ramos, Granada. |
| dichos-gaceta-01-053 | [Gaceta de Madrid, 1935/306](https://www.boe.es/gazeta/dias/1935/11/02/pdfs/C00009-00024.pdf) | 1 | A search of el Cojo de Iznájar, Rosario Heredia Martín, Miguel Martín Heredia and Agustín Reyes Amaya: theft of horses, mules or donkeys, Aguilar de la Frontera. |
| dichos-gaceta-01-058 | [Gaceta de Madrid, 1902/267](https://www.boe.es/datos/pdfs/BOE//1902/267/A01277-01279.pdf) | 4 | A search of Francisco Chanes Martín: firing a gun, Posadas. |
| dichos-gaceta-01-061 | [Gaceta de Madrid, 1870/109](https://www.boe.es/datos/pdfs/BOE//1870/109/A00002-00003.pdf) | 3 | A search of Pedro San Julián: robbery, Ateca. |
| dichos-gaceta-01-066 | [Gaceta de Madrid, 1883/039](https://www.boe.es/datos/pdfs/BOE//1883/039/A00287-00288.pdf) | 5 | A search of Agustín Arroyo Puente and Tomás Arroyo Magarzo: theft of livestock, Ledesma. |
| dichos-gaceta-01-067a | [Gaceta de Madrid, 1880/226](https://www.boe.es/datos/pdfs/BOE//1880/226/A00464-00470.pdf) | 5 | A search of Antonio Martín Navarro: robbery, Puente del Arzobispo. |
| dichos-gaceta-01-067b | [Gaceta de Madrid, 1880/226](https://www.boe.es/datos/pdfs/BOE//1880/226/A00464-00470.pdf) | 2 | A search of Joaquín Sánchez García, Córdoba. |
| dichos-gaceta-01-067c | [Gaceta de Madrid, 1880/226](https://www.boe.es/datos/pdfs/BOE//1880/226/A00464-00470.pdf) | 3 | A search of Juan Cámara de Mora: theft, Cebreros. |
| dichos-gaceta-01-068 | [Gaceta de Madrid, 1876/149](https://www.boe.es/datos/pdfs/BOE//1876/149/A00561-00563.pdf) | 2 | A search of Félix Moreno y Sanz and Antonio Sánchez: passing false money, Pastrana. |
| dichos-gaceta-01-069 | [Gaceta de Madrid, 1878/069](https://www.boe.es/datos/pdfs/BOE//1878/069/A00586-00588.pdf) | 2 | A summons of Casimiro Ibáñez: robbery of a mule, Calatayud. |
| dichos-gaceta-01-070 | [Gaceta de Madrid, 1901/249](https://www.boe.es/gazeta/dias/1901/09/06/pdfs/GMD-1901-249.pdf) | 2 | A search of Manuel Castro Romero: resisting the authorities, Martos. |
| dichos-gaceta-01-071 | [Gaceta de Madrid, 1880/124](https://www.boe.es/datos/pdfs/BOE//1880/124/A00286-00290.pdf) | 6 | A search of Carmen Pelechón Blanco, Indalecio García, Francisco Martínez García and Isabel García Pelechón: theft. |
| dichos-gaceta-01-072 | [Gaceta de Madrid, 1865/020](https://www.boe.es/datos/pdfs/BOE//1865/020/A00002-00002.pdf) | 3 | A search of a young man who goes about with his mother, a quinquillera: theft of clothes or cloth, Astorga. |
| dichos-gaceta-01-073 | [Gaceta de Madrid, 1894/126](https://www.boe.es/gazeta/dias/1894/05/06/pdfs/GMD-1894-126.pdf) | 1 | A search of Juan Borrull: robbery of a donkey, Sagunto. |
| dichos-gaceta-01-074 | [Gaceta de Madrid, 1908/028](https://www.boe.es/datos/pdfs/BOE//1908/028/A00396-00399.pdf) | 3 | A search of Sebastián Carrión Segura, Navahermosa. |
| dichos-gaceta-01-075 | [Gaceta de Madrid, 1900/072](https://www.boe.es/datos/pdfs/BOE//1900/072/A00870-00873.pdf) | 11 | A search of Cipriana de Paz and Bárbara Sánchez Carpintero: passing false money, Cuéllar. |
| dichos-gaceta-01-076 | [Gaceta de Madrid, 1879/225](https://www.boe.es/gazeta/dias/1879/08/13/pdfs/GMD-1879-225.pdf) | 3 | A search of a dealer in livestock: theft of clothes or cloth, Motilla del Palancar. |
| dichos-gaceta-01-079 | [Gaceta de Madrid, 1888/247](https://www.boe.es/datos/pdfs/BOE//1888/247/A00666-00668.pdf) | 1 | A summons of Miguel Tomás Pesil: firing a gun, Guadix. |
| dichos-gaceta-01-080 | [Gaceta de Madrid, 1908/208](https://www.boe.es/datos/pdfs/BOE//1908/208/A00388-00388.pdf) | 3 | A search of Pedro José Jiménez Sánchez: wounding, Aracena. |
| dichos-gaceta-01-083 | [Gaceta de Madrid, 1889/040](https://www.boe.es/datos/pdfs/BOE//1889/040/A00369-00371.pdf) | 5 | A search of Eduardo José, Antonio Torres and Hilario Cabrero: robbery of horses, mules or donkeys, Cebreros. |
| dichos-gaceta-01-084 | [Gaceta de Madrid, 1899/239](https://www.boe.es/datos/pdfs/BOE//1899/239/A00743-00746.pdf) | 2 | A search of Antonio Romero y García: theft of a horse, Navahermosa. |
| dichos-gaceta-01-085 | [Gaceta de Madrid, 1881/306](https://www.boe.es/datos/pdfs/BOE//1881/306/A00283-00286.pdf) | 2 | A search of José Aragón Gómez: wounding. |
| dichos-gaceta-01-087 | [Gaceta de Madrid, 1883/063](https://www.boe.es/datos/pdfs/BOE//1883/063/A00483-00485.pdf) | 3 | A search of three unknown quinquilleros and two women: theft of horses, mules or donkeys, Logrosán. |
| dichos-gaceta-01-091 | [Gaceta de Madrid, 1847/4841](https://www.boe.es/datos/pdfs/BOE//1847/4841/A00001-00002.pdf) | 3 | A summons of Andrés Cambronero: robbery, Brihuega. |
| dichos-gaceta-01-092 | [Gaceta de Madrid, 1908/086](https://www.boe.es/datos/pdfs/BOE//1908/086/A01272-01279.pdf) | 6 | A search of Isabel de San Segundo Expósito and María del Carmen Martín Astudillo: theft, Ciudad Rodrigo. |
| dichos-gaceta-01-093 | [Gaceta de Madrid, 1878/131](https://www.boe.es/datos/pdfs/BOE//1878/131/A00390-00392.pdf) | 4 | A search of Francisco Faustino Fuentes y Huerta and Nicolás Guadalupe Rodríguez y Gómez: theft of horses, mules or donkeys, Puente del Arzobispo. |
| dichos-gaceta-01-094 | [Gaceta de Madrid, 1898/172](https://www.boe.es/datos/pdfs/BOE//1898/172/A01105-01108.pdf) | 5 | A summons of Hilario Cabrero Rodríguez: damage, Cebreros. |
| dichos-gaceta-01-095a | [Gaceta de Madrid, 1907/033](https://www.boe.es/datos/pdfs/BOE//1907/033/A00418-00422.pdf) | 3 | A search of María Hernández: theft of horses, mules or donkeys, Alba de Tormes. |
| dichos-gaceta-01-095b | [Gaceta de Madrid, 1907/033](https://www.boe.es/datos/pdfs/BOE//1907/033/A00418-00422.pdf) | 3 | A search of Bernardo Alonso López and Leonardo: robbery, Aranda de Duero. |
| dichos-gaceta-01-095c | [Gaceta de Madrid, 1907/033](https://www.boe.es/datos/pdfs/BOE//1907/033/A00418-00422.pdf) | 1 | A summons of Juan González Simón, Béjar. |
| dichos-gaceta-01-096 | [Gaceta de Madrid, 1904/179](https://www.boe.es/datos/pdfs/BOE//1904/179/A01191-01194.pdf) | 4 | A search of Nicolás López y López: theft of horses, mules or donkeys, Molina de Aragón. |
| dichos-gaceta-01-098 | [Gaceta de Madrid, 1872/177](https://www.boe.es/datos/pdfs/BOE//1872/177/A00893-00894.pdf) | 4 | A search of Antonio Baquero: robbery of horses, mules or donkeys, Puente del Arzobispo. |
| dichos-gaceta-01-100 | [Gaceta de Madrid, 1895/297](https://www.boe.es/datos/pdfs/BOE//1895/297/A00264-00269.pdf) | 2 | A summons of Francisco Herrera Muñoz and Juan José Núñez González: theft of horses, mules or donkeys, Castuera. |
| dichos-gaceta-01-102 | [Gaceta de Madrid, 1884/207](https://www.boe.es/datos/pdfs/BOE//1884/207/A00261-00267.pdf) | 1 | A search of Salvador N.: resisting the authorities, Barcelona. |
| dichos-gaceta-01-105a | [Gaceta de Madrid, 1903/144](https://www.boe.es/gazeta/dias/1903/05/24/pdfs/GMD-1903-144.pdf) | 1 | A search of Pedro Jiménez Urbina and Arturo Gómez Fernández: theft, Ateca. |
| dichos-gaceta-01-105b | [Gaceta de Madrid, 1903/144](https://www.boe.es/gazeta/dias/1903/05/24/pdfs/GMD-1903-144.pdf) | 2 | A search of Pedro Vázquez Hernández: wounding, Arévalo. |
| dichos-gaceta-01-106 | [Gaceta de Madrid, 1868/283](https://www.boe.es/datos/pdfs/BOE//1868/283/A00009-00010.pdf) | 2 | A search of Braulio García: killing, Tarancón. |
| dichos-gaceta-01-107 | [Gaceta de Madrid, 1898/099](https://www.boe.es/datos/pdfs/BOE//1898/099/A00135-00140.pdf) | 7 | A search of Hilario Cabrero and José Iglesias: wounding, Valladolid. |
| dichos-gaceta-01-108 | [Gaceta de Madrid, 1903/118](https://www.boe.es/datos/pdfs/BOE//1903/118/A00352-00353.pdf) | 6 | A search of Juan Ruiz Jiménez and Bárbara Flores Grandes: firing a gun, Marbella. |
| dichos-gaceta-01-111 | [Gaceta de Madrid, 1875/276](https://www.boe.es/datos/pdfs/BOE//1875/276/A00027-00030.pdf) | 3 | A search of José Bernal Sanz: wounding, Brihuega. |
| dichos-gaceta-01-112 | [Gaceta de Madrid, 1863/298](https://www.boe.es/datos/pdfs/BOE//1863/298/A00004-00004.pdf) | 4 | A search of Juan Soriano Fernández: robbery of a mule, Atienza. |
| dichos-gaceta-01-113 | [Gaceta de Madrid, 1897/227](https://www.boe.es/datos/pdfs/BOE//1897/227/A00612-00613.pdf) | 3 | A search of three quinquilleros: robbery, Benavente. |
| dichos-gaceta-01-114 | [Gaceta de Madrid, 1892/227](https://www.boe.es/datos/pdfs/BOE//1892/227/A00645-00647.pdf) | 3 | A search of Ángel Gonzalo Sanz, Juliana Moreno and Encarnación: theft, Molina de Aragón. |
| dichos-gaceta-01-115 | [Gaceta de Madrid, 1870/176](https://www.boe.es/datos/pdfs/BOE//1870/176/A00003-00004.pdf) | 3 | A search of Pedro San Julián: robbery of jewels or silver, Ateca. |
| dichos-gaceta-01-116 | [Gaceta de Madrid, 1897/204](https://www.boe.es/datos/pdfs/BOE//1897/204/A00293-00295.pdf) | 2 | A summons of Tomás Mora: theft, Cáceres. |
| dichos-gaceta-01-117 | [Gaceta de Madrid, 1877/033](https://www.boe.es/datos/pdfs/BOE//1877/033/A00302-00305.pdf) | 2 | A search of Marcela Agustín y Martínez: wounding, Belorado. |
| dichos-gaceta-01-118a | [Gaceta de Madrid, 1906/230](https://www.boe.es/datos/pdfs/BOE//1906/230/A00727-00731.pdf) | 2 | A search of Clemente Martínez Sánchez: robbery, Betanzos. |
| dichos-gaceta-01-118b | [Gaceta de Madrid, 1906/230](https://www.boe.es/datos/pdfs/BOE//1906/230/A00727-00731.pdf) | 6 | A search of Daniel Muslares Berga: breaking a rule, Alcaudete. |
| dichos-gaceta-01-119 | [Gaceta de Madrid, 1907/092](https://www.boe.es/gazeta/dias/1907/04/02/pdfs/GMD-1907-92.pdf) | 3 | A search of Antonio Sillero Pérez, Posadas. |
| dichos-gaceta-01-123 | [Gaceta de Madrid, 1904/316](https://www.boe.es/datos/pdfs/BOE//1904/316/A00533-00535.pdf) | 3 | A search of Fernando Iglesias Expósito, José María Novais Monteagudo, Antonia Clemente Sánchez, Dolores Hermida Domínguez y Rúa and Gabriel Negreira. |
| dichos-gaceta-01-126 | [Gaceta de Madrid, 1902/111](https://www.boe.es/datos/pdfs/BOE//1902/111/A00319-00326.pdf) | 3 | A search of Adolfo Jiménez López: firing a gun, Pozoblanco. |
| dichos-gaceta-01-127a | [Gaceta de Madrid, 1880/269](https://www.boe.es/gazeta/dias/1880/09/25/pdfs/GMD-1880-269.pdf) | 1 | A search of Francisco Sarazola Struk: theft, Sevilla. |
| dichos-gaceta-01-127b | [Gaceta de Madrid, 1880/269](https://www.boe.es/gazeta/dias/1880/09/25/pdfs/GMD-1880-269.pdf) | 3 | A search of Anastasia Morales Gonzalez and Melchora Gonzalez: forgery, Burgos. |
| dichos-gaceta-01-127c | [Gaceta de Madrid, 1880/269](https://www.boe.es/gazeta/dias/1880/09/25/pdfs/GMD-1880-269.pdf) | 1 | A search of Antonio Vidal y Socías: attempted theft. |
| dichos-gaceta-01-127d | [Gaceta de Madrid, 1880/269](https://www.boe.es/gazeta/dias/1880/09/25/pdfs/GMD-1880-269.pdf) | 2 | A search of José Campillo Vera, Murcia. |
| dichos-gaceta-01-128 | [Gaceta de Madrid, 1851/6238](https://www.boe.es/datos/pdfs/BOE//1851/6238/A00002-00002.pdf) | 2 | A summons of a quinquillero, Alcaraz. |
| dichos-gaceta-01-129 | [Gaceta de Madrid, 1906/257](https://www.boe.es/datos/pdfs/BOE//1906/257/A01055-01059.pdf) | 4 | A search of José Juan de Dios Rodríguez López. |
| dichos-gaceta-01-131 | [Gaceta de Madrid, 1877/284](https://www.boe.es/gazeta/dias/1877/10/11/pdfs/GMD-1877-284.pdf) | 1 | A search of Juan José Santiago Heredia, Almería. |
| dichos-gaceta-01-133a | [Gaceta de Madrid, 1894/094](https://www.boe.es/gazeta/dias/1894/04/04/pdfs/GMD-1894-94.pdf) | 1 | A search of Consuelo Serrano y Escudero: fraud, Madrid. |
| dichos-gaceta-01-133b | [Gaceta de Madrid, 1894/094](https://www.boe.es/gazeta/dias/1894/04/04/pdfs/GMD-1894-94.pdf) | 1 | A search of María García González y Fernández. |
| dichos-gaceta-01-134 | [Gaceta de Madrid, 1872/261](https://www.boe.es/datos/pdfs/BOE//1872/261/A00821-00822.pdf) | 2 | A search of Juan José Casanova y Claus: wounding, Castellón de la Plana. |
| dichos-gaceta-01-135 | [Gaceta de Madrid, 1880/086](https://www.boe.es/datos/pdfs/BOE//1880/086/A00801-00806.pdf) | 3 | A search of Juan José Rovira Gómez: theft, Carmona. |
| dichos-gaceta-01-136 | [Gaceta de Madrid, 1899/063](https://www.boe.es/datos/pdfs/BOE//1899/063/A00859-00861.pdf) | 2 | A search of Modesto Gómez Ortiz and José María Fernández: resisting the authorities, Cuéllar. |
| dichos-gaceta-01-139 | [Gaceta de Madrid, 1874/330](https://www.boe.es/datos/pdfs/BOE//1874/330/A00524-00527.pdf) | 2 | A search of Gabriel, Moguer. |
| dichos-gaceta-01-140 | [Gaceta de Madrid, 1889/153](https://www.boe.es/datos/pdfs/BOE//1889/153/A00687-00691.pdf) | 5 | A search of Rutilio Martínez and Andrés Coello: robbery of goods, Valencia de Don Juan. |
| dichos-gaceta-01-143 | [Gaceta de Madrid, 1890/141](https://www.boe.es/datos/pdfs/BOE//1890/141/A00505-00507.pdf) | 2 | A search of Claudio Vergara Pérez: robbery, Arnedo. |
| dichos-gaceta-01-147 | [Gaceta de Madrid, 1881/196](https://www.boe.es/datos/pdfs/BOE//1881/196/A00145-00148.pdf) | 2 | A search of José Aragón Gómez: wounding, Alcalá la Real. |
| dichos-gaceta-01-148 | [Gaceta de Madrid, 1907/320](https://www.boe.es/datos/pdfs/BOE//1907/320/A00638-00641.pdf) | 3 | A search of two travellers from Morocco. |
| dichos-gaceta-01-150 | [Gaceta de Madrid, 1859/308](https://www.boe.es/datos/pdfs/BOE//1859/308/A00003-00004.pdf) | 1 | A search of Francisco Ferrer García: theft of a horse, Priego. |
| dichos-gaceta-01-151 | [Gaceta de Madrid, 1869/030](https://www.boe.es/datos/pdfs/BOE//1869/030/A00003-00004.pdf) | 1 | A search of two unknown men: robbery of jewels or silver, Ilucte. |
| dichos-gaceta-01-152 | [Gaceta de Madrid, 1902/080](https://www.boe.es/datos/pdfs/BOE//1902/080/A01226-01229.pdf) | 3 | A search of José Virosta Altivérez, Castrojeriz. |
| dichos-gaceta-01-154 | [Gaceta de Madrid, 1840/2198](https://www.boe.es/datos/pdfs/BOE//1840/2198/A00004-00004.pdf) | 2 | A search of Alfonso Hilario Cambronero, Puente del Arzobispo. |
| dichos-gaceta-01-155 | [Gaceta de Madrid, 1885/277](https://www.boe.es/datos/pdfs/BOE//1885/277/A00040-00041.pdf) | 1 | A search of unknown men: robbery of horses, mules or donkeys, Pozoblanco. |
| dichos-gaceta-01-157 | [Gaceta de Madrid, 1895/159](https://www.boe.es/gazeta/dias/1895/06/08/pdfs/GMD-1895-159.pdf) | 2 | A search of Juan José Terri Juan, José Antonio Fernández Jiménez and Luisa Jiménez Fernández: theft of a mule, La Carolina. |
| dichos-gaceta-01-158 | [Gaceta de Madrid, 1907/222](https://www.boe.es/datos/pdfs/BOE//1907/222/A00602-00603.pdf) | 3 | A search of Pedro Sánchez: robbery of food or grain, Santa María de Nieva. |
| dichos-gaceta-01-160 | [Gaceta de Madrid, 1892/069](https://www.boe.es/datos/pdfs/BOE//1892/069/A00742-00747.pdf) | 2 | A search of Francisco Pardo Moreno: robbery of a horse, Astorga. |
| dichos-gaceta-01-161 | [Gaceta de Madrid, 1908/282](https://www.boe.es/datos/pdfs/BOE//1908/282/A00111-00117.pdf) | 1 | A summons of Mariano García, Arenas de San Pedro. |
| dichos-gaceta-01-163 | [Gaceta de Madrid, 1877/221](https://www.boe.es/datos/pdfs/BOE//1877/221/A00419-00420.pdf) | 4 | A search of Lucio Lafuente y Morón: theft of money, Pamplona. |
| dichos-gaceta-01-164 | [Gaceta de Madrid, 1885/131](https://www.boe.es/datos/pdfs/BOE//1885/131/A00406-00410.pdf) | 5 | A search of Antonio Cuenca Robles and the man called with him: firing a gun, Cartagena. |
| dichos-gaceta-01-165 | [Gaceta de Madrid, 1892/293](https://www.boe.es/datos/pdfs/BOE//1892/293/A00166-00168.pdf) | 1 | A search of Tomás Picón Zarranza: fraud, Santander. |
| dichos-gaceta-01-166 | [Gaceta de Madrid, 1898/203](https://www.boe.es/datos/pdfs/BOE//1898/203/A00337-00340.pdf) | 2 | A search of Maximino Sánchez Lobera, Albarracín. |
| dichos-gaceta-01-167 | [Gaceta de Madrid, 1883/009](https://www.boe.es/datos/pdfs/BOE//1883/009/A00066-00071.pdf) | 2 | A search of Lorenzo Ibáñez García: theft, Madrid. |
| dichos-gaceta-01-170 | [Gaceta de Madrid, 1895/362](https://www.boe.es/datos/pdfs/BOE//1895/362/A00997-01001.pdf) | 2 | A search of José Iglesias. |
| dichos-gaceta-01-171 | [Gaceta de Madrid, 1889/164](https://www.boe.es/datos/pdfs/BOE//1889/164/A00803-00807.pdf) | 2 | A summons of Juan López Martínez and Francisco Ferrer Francés: theft of money, Pastrana. |
| dichos-gaceta-01-172 | [Gaceta de Madrid, 1902/089](https://www.boe.es/datos/pdfs/BOE//1902/089/A01356-01361.pdf) | 4 | A search of Narciso Viera Martín, María Pilar Riego and Carolina Pilar Gómez: theft, Coria. |
| dichos-gaceta-01-173 | [Gaceta de Madrid, 1877/266](https://www.boe.es/datos/pdfs/BOE//1877/266/A00855-00858.pdf) | 5 | A search of Felipe Trinidad Nieto y Montero and Eusebio de Gracia: theft. |
| dichos-gaceta-01-174 | [Gaceta de Madrid, 1877/043](https://www.boe.es/datos/pdfs/BOE//1877/043/A00409-00410.pdf) | 2 | A search of Juan Peña Molina: theft, Granada. |
| dichos-gaceta-01-177 | [Gaceta de Madrid, 1888/365](https://www.boe.es/datos/pdfs/BOE//1888/365/A01026-01031.pdf) | 2 | A search of Vicente Iturrigurri Bilbao: robbery. |
| dichos-gaceta-01-181 | [Gaceta de Madrid, 1877/099](https://www.boe.es/datos/pdfs/BOE//1877/099/A00076-00078.pdf) | 3 | A search of Felipe Pérez y García and Valentín Pérez y Fernández: wounding, Piedrabuena. |
| dichos-gaceta-01-182 | [Gaceta de Madrid, 1874/341](https://www.boe.es/datos/pdfs/BOE//1874/341/A00620-00626.pdf) | 12 | A search of José Climent y Aguader, Baralides Pastor Pascual, Francisco Climent Aguader and Mariano Climent Aguader: fraud, Dénia. |
| dichos-gaceta-01-183a | [Gaceta de Madrid, 1887/201](https://www.boe.es/datos/pdfs/BOE//1887/201/A00186-00189.pdf) | 2 | A search of Mariano Redondo Pinilla, Cartagena. |
| dichos-gaceta-01-183b | [Gaceta de Madrid, 1887/201](https://www.boe.es/datos/pdfs/BOE//1887/201/A00186-00189.pdf) | 2 | A search of Casto Rodríguez Marín: escaping, Huéscar. |
| dichos-gaceta-01-184a | [Gaceta de Madrid, 1903/274](https://www.boe.es/datos/pdfs/BOE//1903/274/A00011-00015.pdf) | 4 | A search of Tomás Suárez Sánchez: firing a gun, San Sebastián. |
| dichos-gaceta-01-184b | [Gaceta de Madrid, 1903/274](https://www.boe.es/datos/pdfs/BOE//1903/274/A00011-00015.pdf) | 5 | A search of Pedro Bria Saura: a death, Zaragoza-Pilar. |
| dichos-gaceta-01-184c | [Gaceta de Madrid, 1903/274](https://www.boe.es/datos/pdfs/BOE//1903/274/A00011-00015.pdf) | 4 | A search of Antonia Fernández Heredia: theft of money. |
| dichos-gaceta-01-186 | [Gaceta de Madrid, 1883/258](https://www.boe.es/datos/pdfs/BOE//1883/258/A00763-00767.pdf) | 2 | A search of José: theft of a mule. |
| dichos-gaceta-01-187 | [Gaceta de Madrid, 1925/43](https://www.boe.es/gazeta/dias/1925/02/12/pdfs/D00641-00664.pdf) | 1 | A search of Francisco López: robbery of a donkey, Verín. |
| dichos-gaceta-01-193 | [Gaceta de Madrid, 1874/344](https://www.boe.es/datos/pdfs/BOE//1874/344/A00648-00653.pdf) | 5 | A search of Francisco Hernández Plá and Fernando Maestre y Cárdenas, Huéscar. |
| dichos-gaceta-01-194 | [Gaceta de Madrid, 1901/172](https://www.boe.es/datos/pdfs/BOE//1901/172/A01155-01161.pdf) | 4 | A search of three men: theft of horses, mules or donkeys. |
| dichos-gaceta-01-195 | [Gaceta de Madrid, 1874/202](https://www.boe.es/datos/pdfs/BOE//1874/202/A00181-00184.pdf) | 2 | A search of Quintina Orte y López ó Castañel: theft of money, Burgo de Osma. |
| dichos-gaceta-01-197 | [Gaceta de Madrid, 1874/219](https://www.boe.es/datos/pdfs/BOE//1874/219/A00332-00334.pdf) | 2 | A summons of Antonio Sánchez Rico, Martos. |
| dichos-gaceta-01-198 | [Gaceta de Madrid, 1899/203](https://www.boe.es/datos/pdfs/BOE//1899/203/A00279-00282.pdf) | 1 | A search of Juan. |
| dichos-gaceta-01-199 | [Gaceta de Madrid, 1884/076](https://www.boe.es/datos/pdfs/BOE//1884/076/A00693-00695.pdf) | 1 | A search of Juan Expósito: robbery, Navalmoral de la Mata. |
| dichos-gaceta-01-200 | [Gaceta de Madrid, 1868/181](https://www.boe.es/gazeta/dias/1868/06/29/pdfs/GMD-1868-181.pdf) | 1 | A search of Francisco Montoya and another Francisco: wounding. |
| dichos-gaceta-01-201 | [Gaceta de Madrid, 1894/116](https://www.boe.es/gazeta/dias/1894/04/26/pdfs/GMD-1894-116.pdf) | 1 | A search of José Batista Ximénez: fraud. |
| dichos-gaceta-01-204 | [Gaceta de Madrid, 1881/209](https://www.boe.es/datos/pdfs/BOE//1881/209/A00286-00290.pdf) | 1 | A summons of Bernardo Manzanares. |
| dichos-gaceta-01-205 | [Gaceta de Madrid, 1908/097](https://www.boe.es/datos/pdfs/BOE//1908/097/A00088-00095.pdf) | 2 | A search of Anastasia González Marín: theft, Burgos. |
| dichos-gaceta-01-206 | [Gaceta de Madrid, 1903/311](https://www.boe.es/datos/pdfs/BOE//1903/311/A00530-00535.pdf) | 4 | A search of José Sánchez Expósito and Rosa Sánchez Rodríguez, Valladolid. |
| dichos-gaceta-01-209 | [Gaceta de Madrid, 1851/6364](https://www.boe.es/datos/pdfs/BOE//1851/6364/A00002-00003.pdf) | 1 | A search of Julián Carretero: robbery, Villanueva de los Infantes. |
| dichos-gaceta-01-210 | [Gaceta de Madrid, 1877/232](https://www.boe.es/datos/pdfs/BOE//1877/232/A00520-00524.pdf) | 3 | A search of two men: theft, Colmenar Viejo. |
| dichos-gaceta-01-213 | [Gaceta de Madrid, 1907/236](https://www.boe.es/datos/pdfs/BOE//1907/236/A00818-00823.pdf) | 4 | A search of Joaquín Collado Cruz, Cuenca. |
| dichos-gaceta-01-214 | [Gaceta de Madrid, 1888/344](https://www.boe.es/datos/pdfs/BOE//1888/344/A00780-00784.pdf) | 1 | A summons of Santiago: theft, Barco de Valdeorras. |
| dichos-gaceta-01-218 | [Gaceta de Madrid, 1886/063](https://www.boe.es/datos/pdfs/BOE//1886/063/A00672-00675.pdf) | 3 | A search of María Gómez, Torrox. |
| dichos-gaceta-01-221 | [Gaceta de Madrid, 1887/234](https://www.boe.es/datos/pdfs/BOE//1887/234/A00563-00568.pdf) | 2 | A search of Josefa Dazó Simó, Granada. |
| dichos-gaceta-01-222 | [Gaceta de Madrid, 1865/251](https://www.boe.es/datos/pdfs/BOE//1865/251/A00003-00004.pdf) | 3 | A search of José Flores y Herreros: robbery, Illescas. |
| dichos-gaceta-01-225 | [Gaceta de Madrid, 1850/5968](https://www.boe.es/datos/pdfs/BOE//1850/5968/A00001-00002.pdf) | 2 | A search of Julián Arrimón, Belmonte. |
| dichos-gaceta-01-228 | [Gaceta de Madrid, 1884/283](https://www.boe.es/datos/pdfs/BOE//1884/283/A00069-00071.pdf) | 2 | A summons of Ildefonso and Leonardo Notario. |
| dichos-gaceta-01-229 | [Gaceta de Madrid, 1877/176](https://www.boe.es/datos/pdfs/BOE//1877/176/A00854-00856.pdf) | 4 | A search of Juana García Piquer, Nicolasa López Vega and Teresa Flórez Abellán: theft of hens, Colmenar Viejo. |
| dichos-gaceta-01-230a | [Gaceta de Madrid, 1902/012](https://www.boe.es/datos/pdfs/BOE//1902/012/A00173-00175.pdf) | 1 | A search of Antonio el Quinquillero: theft of horses, mules or donkeys. |
| dichos-gaceta-01-230b | [Gaceta de Madrid, 1902/012](https://www.boe.es/datos/pdfs/BOE//1902/012/A00173-00175.pdf) | 1 | A search of Antonio el Quinquillero and María. |
| dichos-gaceta-01-231 | [Gaceta de Madrid, 1904/334](https://www.boe.es/datos/pdfs/BOE//1904/334/A00727-00730.pdf) | 2 | A search of Tomás Ruiz Escobar: robbery of money, Coria. |
| dichos-gaceta-01-232a | [Gaceta de Madrid, 1902/096](https://www.boe.es/datos/pdfs/BOE//1902/096/A00093-00101.pdf) | 3 | A search of Agapito Iristia Melilla, Pamplona. |
| dichos-gaceta-01-232b | [Gaceta de Madrid, 1902/096](https://www.boe.es/datos/pdfs/BOE//1902/096/A00093-00101.pdf) | 5 | A search of María Sánchez Martínez: theft, Chinchilla. |
| dichos-gaceta-01-233 | [Gaceta de Madrid, 1874/295](https://www.boe.es/datos/pdfs/BOE//1874/295/A00182-00184.pdf) | 7 | A summons of Eustaquio Izquierdo and Eusebia Martínez: theft of a donkey, Lerma. |
| dichos-gaceta-01-236 | [Gaceta de Madrid, 1888/310](https://www.boe.es/datos/pdfs/BOE//1888/310/A00389-00392.pdf) | 5 | A search of José Méndez Casanova: theft of jewels or silver, Zaragoza. |
| dichos-gaceta-01-238 | [Gaceta de Madrid, 1897/161](https://www.boe.es/datos/pdfs/BOE//1897/161/A00905-00908.pdf) | 3 | A search of Pedro Osta González: wounding, La Vecilla. |
| dichos-gaceta-01-240 | [Gaceta de Madrid, 1904/120](https://www.boe.es/datos/pdfs/BOE//1904/120/A00398-00401.pdf) | 13 | A search of Felipe Vela, Mariano, Francisco Estallo Borroy, Pedro and Santos Estallo Borroy: robbery, Daroca. |
| dichos-gaceta-01-244 | [Gaceta de Madrid, 1886/214](https://www.boe.es/datos/pdfs/BOE//1886/214/A00342-00344.pdf) | 1 | A search of José, his brother-in-law and one Castillo: theft of horses, mules or donkeys, Navalmoral de la Mata. |
| dichos-gaceta-01-245 | [Gaceta de Madrid, 1906/156](https://www.boe.es/datos/pdfs/BOE//1906/156/A00916-00922.pdf) | 5 | A search of Domingo Carnicero García and Escolástica Romero Fernández: theft of horses, mules or donkeys, Bermillo de Sayago. |
| dichos-gaceta-01-247 | [Gaceta de Madrid, 1904/291](https://www.boe.es/datos/pdfs/BOE//1904/291/A00246-00247.pdf) | 1 | A search of Luis Vázquez: fraud, Potes. |
