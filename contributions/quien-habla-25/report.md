# Quién habla bien o mal, y bajo qué grupo va cada frase: los cuatro procesos de Ambrosio Montes

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de cuatro procesos ya descompuestos: [1648](../toledo-ambrosio-montes-saludador-1648-01/report.md) (137 frases), [1649](../toledo-ambrosio-montes-saludador-1649-02/report.md) (165 frases), [1651](../toledo-ambrosio-montes-saludador-1651-03/report.md) (58 frases), [1655](../toledo-ambrosio-montes-saludador-1655-04/report.md) (65 frases). No se abrió ningún documento nuevo. Las voces ya venían en esos lotes
- **Las reglas** son las de [quien-habla-19](../quien-habla-19/report.md), [quien-habla-20](../quien-habla-20/report.md) y [quien-habla-23](../quien-habla-23/report.md)

## Lo que hay

- **425 frases juzgadas,** cada una por dos lecturas de inteligencia artificial, sin que una viera la otra. Coinciden en el poder en 421 y en bien o mal en 414. Las dos son del mismo modelo, y por eso coinciden más de lo que coincidirían dos personas.
- **371 frases colocadas** bajo un grupo, en 777 filas. Las otras 54 hablan de testigos, vecinos, enfermos o de su familia, a quienes el papel no aparta.

## Lo que queda

- **Desde dónde hablan:** `asks_power` 210, `self` 109, `decides` 53, `tells` 28, `beside` 24, `under` 1.
- **Bien o mal:** `bad` 164, `good` 163, `neither` 98.
- **Bajo qué grupo:** `OCC.SALUDADOR` 369, `DIS.SORCERY` 367, `HEA.MADNESS` 16, `MOV.ITINERANT` 8, `POV.POOR` 6, `LEG.BANISHED` 3, `REL.HERETIC` 3, `MOV.VAGRANT` 3, `HEA.DISABILITY` 1, `LEG.GALLEY_CONVICT` 1.

## Cómo se decidió el grupo

**No pone a nadie en ningún grupo.** Solo sirve para encontrar las frases.

- Las frases sobre Montes van bajo los dos nombres con que sus procesos lo apartan: saludador y hechicero. Otro nombre se añade solo cuando la frase misma habla de ello: la locura, la herejía, la pobreza, el destierro, los caminos.
- «Viandante» y «sin domicilio fijo» van bajo quienes andan por los caminos (`MOV.ITINERANT`). «Vagamundo» y «vagando el mundo» van bajo `MOV.VAGRANT`. Son dos cosas: la segunda es una acusación. Las dos lecturas habían puesto `MOV.VAGRANT` a todas porque así lo pedían sus instrucciones, y se corrigió después.
- «Esta lesso» se queda sin el nombre de loco, porque el papel no dice si está dañado en el juicio o en la fe.

## Con qué cuidado hay que leerlo

- **Lo que se dice de Montes no se dice de los saludadores.** Solo 4 frases hablan de un grupo entero, el de los séptimos hijos o los saludadores.
- **Los escritos de defensa** los redacta un letrado que dice «yo» en nombre de Montes. En el de 1648 las dos lecturas pusieron `asks_power` (ocho frases), que es la regla de quien-habla-19. En el de 1649, que firman los dos, pusieron `self` (catorce frases). Se deja como lo leyeron, y quien compare debe saberlo: en uno y otro es la misma clase de escrito.
- **Las preguntas del juez** que llevan dentro la sospecha («palabras supersticiosas») son `bad`. Las que solo preguntan son `neither`.
- **Las portadas y la sentencia repiten** lo que ya se dijo. Al contar, es la misma queja varias veces.

## Las 15 respuestas en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| ambrosio montes will give an illness to fray Francisco, lay brother | «si quiere algun mal io se le dare» | Bien o mal | good | neither | neither | A bare threat: the words praise nothing |
| ambrosio montes will give an illness to fray Francisco, lay brother | «si queria le daria un mal» | Bien o mal | good | neither | neither | A bare threat: the words praise nothing |
| ambrosio montes will give an illness to fray Francisco, lay brother | «algun mal el se le daria» | Bien o mal | good | neither | neither | A bare threat: the words praise nothing |
| being a seventh son with a grace is superstition | «no hallan su[per] sticion» | Poder | tells | asks_power | asks_power | He writes as censor for the tribunal |
| ambrosio montes abjures lightly | «ab Jure de lebi» | Bien o mal | bad | neither | neither | The vote orders it and names no fault here |
| don Ambrosio Montes is a wanderer | «por ser bian dante» | Bien o mal | neither | bad | neither | The word only says that he is on the road |
| don Ambrosio Montes heard mass in Mojados | «Le Vio ir a oyr missa y estar en la Ygl(esi)a» | Bien o mal | neither | good | neither | A bare fact, told without praise |
| Juan Caballero de Bárcena, his first lawyer is ill | «esta enfermo» | Poder | tells | decides | tells | He only says that the lawyer is ill |
| don Ambrosio Montes refused to dress and to go to the ceremony | «se resistio, para salir» | Bien o mal | neither | bad | bad | The warden tells his disobedience against him |
| don Ambrosio Montes refused to dress and to go to the ceremony | «se resistio asta» | Bien o mal | neither | bad | bad | The warden tells his disobedience against him |
| seventh sons have the grace of curing scrofula | «los hijos septimos curan de lam parones» | Bien o mal | neither | bad | neither | He repeats what he heard |
| don Ambrosio Montes accepts the penance with patience | «humil mente y Con Paciencia» | Bien o mal | neither | good | neither | A set promise |
| ambrosio montes came out in an auto of the Inquisition, punished and banished because he cured | «salia castigado y apercibido y desterrado por que curaua» | Bien o mal | bad | neither | bad | He tells the sentence as the ground of his report |
| the parishioners of Chinchón are ignorant | «reprehendio a sus parrochianos su ignorancia» | Poder | beside | decides | beside | He scolds them, and the words order nothing |
| ambrosio montes had anything with him but his patent | «No traia consigo cosa alguna» | Poder | tells | asks_power | tells | He is dead and nothing is asked |

## Las 54 frases sin grupo

| De quién hablan | Palabras | Frase |
| --- | --- | --- |
| doña Isabel de Vera | «se suele a Caeder Mal de Coraçon» | `SC-00ee906e689c` |
| doña Isabel de Vera | «esta como aturdida y amedrantada» | `SC-f8bd7617d606` |
| doña Francisca de Castro | «se es panto mucho de berle» | `SC-32231a3ebd6c` |
| doña Isabel de Vera | «la tiene aturdida y con gran de miedo» | `SC-fd8dac95f440` |
| a barber of Plasencia | «quedo tan espantado» | `SC-f3bf197155d5` |
| fray Alonso Díez | «a las muelas que actualm(en)te le dolian mucho» | `SC-708c84c62815` |
| fray Francisco, lay brother | «no tenia mal ninguno» | `SC-ab33d682dbd9` |
| fray Francisco, lay brother | «luego el dicho frayle se sintio malo» | `SC-ea732fe45aa2` |
| pedro de la cueva | «le an quedado unos continuos desmayos» | `SC-b89a55027683` |
| Benito de Montes, his father | «hijo dalgo» | `SC-0f2313dc370a` |
| the family of montes | «xp(ist)ianos viexos» | `SC-7eaef5ee8233` |
| the family of montes | «hijos dal go y nobles» | `SC-f43726d0f9d5` |
| doña Isabel de Vera | «tan aturdida y amedrentada del reo» | `SC-f40877edcb9b` |
| doña Isabel de Vera | «escarmentada de lo que Le havia antes suçedido» | `SC-b4dad55c0f7a` |
| don Juan de Mendoza, secretary | «se hallava indispuesto del mal» | `SC-e76930a6e373` |
| María Nieta de Guaza, his mother | «maldita sea La madre que te pario» | `SC-3f0029f0ce6b` |
| José de Oro | «achaque que tiene de sordez» | `SC-7fd744b7bf38` |
| Mariana de Tarazo | «como doliente de Vna pierna» | `SC-dbfc3966a854` |
| Andrés Blanco | «auia Tenido Un Carbunco en el de que no Via» | `SC-4db4c886ea06` |
| brother Juan Martín | «Le Curasse de un graue Dolor q(ue) tenia de piernas» | `SC-0df3bc9e7777` |
| Alonso Gutiérrez | «auia mas de cinco se manas que no Via Cossa» | `SC-e8aec459d126` |
| Francisca Gómez | «tenia gran dolor de estomago» | `SC-e8eb0d972190` |
| Juan Martín, farmer | «De mal De corazon, q(ue) auia mas De treinta años» | `SC-60d37f975f7f` |
| the small son of Juan Martín | «era quebrado» | `SC-68490d28cb01` |
| María de Ledesma | «Mal de corazon» | `SC-af86035aa63a` |
| Francisco Martínez | «mas De un mes que no oya palabra» | `SC-f7de713a6fc8` |
| Alonso Gutiérrez | «enfermo de los ojos, que auia mas De un mes» | `SC-39d7f6dc3764` |
| Juan Martín, farmer | «muy ordinariamente Le daba mal de corazon» | `SC-c3b78b38ff48` |
| the small son of Juan Martín | «otro niño quebrado» | `SC-ff4d52c6b8a4` |
| Jusepe Martín and Angarillas | «no podian andar sino con un palo» | `SC-7ab9535190fc` |
| Castro, a gentleman | «estando malo de lanparones» | `SC-6eac01665c4c` |
| Juan Caballero de Bárcena, his first lawyer | «esta enfermo» | `SC-d86c742e4654` |
| Cristóbal de Chaves, warden in Toledo | «le tenia Miedo» | `SC-3c5f37fd1b8f` |
| Cristóbal de Chaves, warden in Toledo | «tenia Miedo de Entrar a solas» | `SC-7932f0534b49` |
| doña Yomar Pareja | «por estar mala de los ojos» | `SC-5376315a4220` |
| the gaolers of Valladolid | «an Vssado bien y fielm(en)te» | `SC-925b392ff886` |
| Pedro de Zárate, verger | «emfermo de la gota de mucho tiempo» | `SC-42cd6155b509` |
| Inés Benita | «padezer mucho tiempo a. vna graue de mal de corazon» | `SC-cd94a94d819a` |
| Inés Benita | «luego que la bio le cobro miedo» | `SC-cb297b76fb44` |
| Juana de Rozas | «mal de coraçon que padecia» | `SC-634fe9edf3b9` |
| doña Ana de Santisteban | «por tener esta t(estig)o emfermedad de cuartanas» | `SC-6b7bc7c5e50a` |
| Juana Sánchez | «cobro miedo» | `SC-f016b01408b9` |
| Isabel Pérez | «vn mal de estomago que padecia mucho» | `SC-d8a2fd7a80b0` |
| the two priests | «todos Christianos viejos» | `SC-e9878c9ac5c9` |
| don Nicolás Rodríguez Hermosino, prosecutor | «esta enfermo e Imposibilitado» | `SC-c7902220e2ea` |
| Juana Sánchez | «la persona enferma cobro miedo» | `SC-8349e715cf8c` |
| Pedro Martínez de Esteban, familiar of Alovera | «por estar enfermo» | `SC-05ff357c1b40` |
| people of Aragon | «como cossa nueba le aplauden y ban siguiendo» | `SC-0fc359a3d6ee` |
| Pedro García of Colmenar | «estaba enfermo de tercianas» | `SC-37a82d664a1c` |
| Felipa de Velasco | «achacosa del estomago» | `SC-8beec1cb45b1` |
| those who let him touch them | «quien se dexaba tocar mugeres y mentecatos» | `SC-6fab62646ada` |
| doctor José Antonio de Córdoba, priest of Chinchón | «soy muy mal Christiano» | `SC-28f2c7953f34` |
| doctor José Antonio de Córdoba, priest of Chinchón | «sepa que ignora mas que sabe» | `SC-d69d9e80e265` |
| the parishioners of Chinchón | «reprehendio a sus parrochianos su ignorancia» | `SC-84c1e41601bf` |
