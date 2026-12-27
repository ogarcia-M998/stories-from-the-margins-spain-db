# Quién habla y cómo se muestra a las personas

- **Hecho por:** claude-opus-5-6, 27 de diciembre de 2026
- **Pedido por:** Óscar, el 27 de diciembre de 2026. Preguntó si se recogen rasgos de las voces y los personajes, como la clase social, y si se los muestra bien o mal. Después pidió construirlo todo
- **De dónde sale:** de los registros de la base y de los archivos de obras literarias de `contributions/`. No se volvieron a abrir las imágenes. Para 22 personajes, el rango y el modo de vida se buscaron después en el texto de los libros
- **Qué no añade:** ninguna afirmación, ninguna persona y ningún pasaje

## Qué hay aquí

Cada caso recibe un solo valor en cada lista, y cada lista tiene un valor para cuando no se dice y otro para cuando no viene al caso.

| Lista | De qué se dice | Cuántos | Lecturas |
| --- | --- | --- | --- |
| Rango (`rank`) | Personajes y voces | 375 | dos en los personajes, una en las demás voces |
| De qué vive (`living`) | Personajes y voces | 375 | igual |
| Sexo (`sex`) | Voces sin ficha de personaje | 186 | una |
| Poder sobre quienes nombra (`power`) | Cada frase | 860 | dos |
| Favor (`favour`): cómo los muestra quien habla | Cada frase | 860 | dos |
| Trato (`treated`): cómo los trata la obra entera | Cada personaje | 189 | dos |

**El favor no es la verdad.** Dice cómo muestra una voz a otras personas con esas palabras. Negar un delito cuenta como favor, y una ley que castiga cuenta en contra, aunque no insulte.

## Lo que se ve

**Quien habla de los suyos los defiende; quien habla de otros, los acusa.** En los documentos la distancia es mayor que en la literatura.

### Documentos

| | Frases | Voces | Bien | Mal | Ninguna | Mixto o no se sabe |
| --- | --- | --- | --- | --- | --- | --- |
| Habla de sí o de los suyos | 26 | 11 | 24 | 0 | 2 | 0 |
| Es su amo o quien les paga | 23 | 11 | 6 | 9 | 8 | 0 |
| Decide sobre ellos | 99 | 42 | 16 | 77 | 6 | 0 |
| Acusa o pide ante quien decide | 57 | 31 | 12 | 43 | 2 | 0 |
| Vive o trata con ellos | 2 | 2 | 1 | 1 | 0 | 0 |
| Solo cuenta o estudia | 13 | 11 | 2 | 7 | 4 | 0 |
| No se dice | 3 | 3 | 0 | 2 | 1 | 0 |

### Literatura

| | Frases | Voces | Bien | Mal | Ninguna | Mixto o no se sabe |
| --- | --- | --- | --- | --- | --- | --- |
| Habla de sí o de los suyos | 215 | 45 | 137 | 20 | 50 | 8 |
| Es su amo o quien les paga | 10 | 5 | 3 | 4 | 3 | 0 |
| Decide sobre ellos | 27 | 18 | 8 | 15 | 3 | 1 |
| Acusa o pide ante quien decide | 7 | 6 | 3 | 3 | 1 | 0 |
| Depende de ellos | 1 | 1 | 1 | 0 | 0 | 0 |
| Vive o trata con ellos | 144 | 78 | 35 | 85 | 19 | 5 |
| Solo cuenta o estudia | 213 | 53 | 41 | 71 | 96 | 5 |

### Literatura: cuando se habla de otros, según el rango

| | Frases | Voces | Bien | Mal | Ninguna | Mixto o no se sabe |
| --- | --- | --- | --- | --- | --- | --- |
| Nobles | 49 | 19 | 20 | 20 | 8 | 1 |
| Clero | 9 | 5 | 2 | 6 | 1 | 0 |
| Gente común | 88 | 38 | 16 | 60 | 9 | 3 |
| No se dice | 20 | 17 | 2 | 12 | 5 | 1 |
| Narradores, canciones y otros sin rango | 228 | 67 | 47 | 77 | 99 | 5 |

Los nobles muestran bien a otros más a menudo que la gente común. Son pocas voces y casi todas de cuatro obras de teatro, así que **es un indicio y no un resultado**.

### Cómo trata cada obra a sus personajes

Bien 58, mal 45, de las dos maneras 29, sin juicio 55, no se sabe 2. Donde la obra se leyó solo en parte, el valor vale para esa parte (`covers`).

### Cuidado al leer estas cuentas

- Las tablas cuentan 840 frases. Las otras 20 son de *La gitanilla* y *Gloria*, están desglosadas en `dichos-y-declaraciones-01` y repiten pasajes ya contados.
- Los textos no son una muestra. Las leyes contra gitanos se leyeron más y se copian unas a otras.
- Se cuentan frases y no personas. Una voz que habla mucho pesa más: por eso la tabla da también las voces.
- «No se dice» es frecuente en el rango. Los lectores solo tenían la ficha. Se buscaron 22 personajes en los libros, y los demás pueden decir más.
- «Judío» se dice a veces como insulto de alguien que no lo es. Ese favor se dirige a la persona insultada.

## La prueba y el acuerdo

Leyeron dos lectores, sin ver uno lo que puso el otro. **Los dos eran Claude**, así que entre personas el acuerdo puede ser menor.

| Lista | Prueba | Todo |
| --- | --- | --- |
| Sexo | 39 de 40 | 189 de 189 personajes |
| Rango | 40 de 40 | 182 de 189 |
| De qué vive | 38 de 40 | 183 de 189 |
| Si cambia (`phase`) | 40 de 40 | 182 de 189 |
| Trato de la obra | 27 de 28 | 177 de 189 |
| Poder | 48 de 50 | 831 de 860 |
| Favor | 47 de 50 | 830 de 860 |

Después de la prueba se aclararon las reglas, y todo se volvió a leer con las nuevas. Casi sin probar quedan `under`, `freed` y los cambios de rango: salieron muy pocos casos.

El sexo de los personajes ya estaba en su ficha, y los lectores lo veían en el resumen: ese acuerdo dice poco.

### Lo que las reglas no resuelven bien

- **Las canciones.** Quien canta a su amor y lo llama gitano trata con esa persona, y no con el grupo. Se puso `tells` cuando el grupo es solo una comparación.
- **La mera descripción de un odio.** «Era la chueta. Sólo podía juntarse con las de su raza» no culpa a nadie con sus palabras, y quedó en `neither`.
- **Defender a unos rebajando a otros.** «No fue accion de Negro, fue accion de Principe» alaba a Juan y rebaja a los negros. Quedó en `mixed`.
- **El capataz y el sargento.** Mandan, pero no son amos ni jueces.
- **La opinión sin dueño**, como «lo que dice la gente». Quedó en `not_stated`.

## Los casos en que no coincidieron

| Registro | Lista | Lector 1 | Lector 2 | Queda | Por qué (en inglés, como en el archivo) |
| --- | --- | --- | --- | --- | --- |
| `PO-e37cf39d5164` | favour | neither | good | good | He praises purity of type. |
| `PO-57915735cebe` | favour | good | mixed | mixed | Gratitude is praised, by likening him to a dog. |
| `PO-ad9820d4a040` | favour | good | neither | neither | The words tell the killing without judging it. |
| `PO-7e9b1a68bc92` | favour | bad | neither | bad | He puts agote below everything, also if with bitterness. |
| `PO-d51602ff2520` | favour | good | mixed | mixed | A fawning smile, and a people always persecuted. |
| `PO-390bd8ac9e85` | favour | mixed | bad | mixed | A charge of begging and theft, and docility as a merit. |
| `PO-801bfebe989e` | favour | bad | cannot_tell | cannot_tell | It may be harsh or bitter irony. |
| `PO-beb778c7f6da` | favour | neither | good | neither | The words tell the ban without judging it. |
| `PO-d18c0546daab` | favour | good | cannot_tell | cannot_tell | Mock titles may honour or laugh. |
| `PO-e90216299efc` | favour | neither | bad | bad | The narrator gives the ancestor’s contempt. |
| `PO-bab18d30603a` | favour | good | neither | neither | The praise is only around these words. |
| `PO-2d8625ad3b29` | power | self | beside | self | He speaks of himself, dying. |
| `PO-2d8625ad3b29` | favour | good | neither | neither | A call for help praises nobody. |
| `PO-3ac245a1dd2e` | favour | good | neither | good | They forge suns: their trade is raised to the heavens. |
| `PO-9ea7e59f6497` | favour | good | neither | good | He sets the merit of the singing on the side of "ours". |
| `PO-ce95f9d1b408` | favour | bad | neither | bad | The name alone is the ground of the arrest. |
| `PO-870162671b47` | favour | good | neither | neither | He only asks for water. |
| `PO-e0499d210f17` | favour | good | neither | good | He says "poor" to defend his shop. |
| `PO-3f1f9317b19d` | favour | mixed | bad | mixed | A good heart is granted among the scorn. |
| `PO-a763e54a5454` | favour | neither | good | good | He gives his poverty as the ground of his choice. |
| `AG-c0718a891d77` | power | asks_power | owner | asks_power | The item does not say that he holds him. |
| `H-08455173aa0a` | power | beside | asks_power | asks_power | He testifies for them; nothing says that he is one of them. |
| `SC-80a9073783d5` | power | asks_power | owner | owner | The attorney speaks for her owner. |
| `SC-8dae91916ded` | power | not_stated | decides | decides | A town certifies; who signs is not told. |
| `SC-e76cc2f5f6cd` | power | asks_power | owner | owner | The attorney speaks for her owner. |
| `SC-f764a8be7108` | power | asks_power | owner | owner | The attorney speaks for her owner. |
| `SC-1957ec43dd69` | favour | mixed | good | mixed | Sharp wit is praised beside "embusteros". |
| `CH-0ee58191ac85` | treated | mixed | well | mixed | He mocks Alcaparrón, and saves Mari-Cruz and stands up to the master. |
| `CH-e59d1f2342c0` | treated | neither | badly | badly | The joke laughs at their fear and the narrator approves of the compulsion. |
| `CH-c075ed2d8d9b` | treated | badly | mixed | mixed | The narrator calls them born thieves, and the tale gives them laws, friendship and good company. |
| `CH-c9b8cac51ab4` | treated | neither | badly | neither | He only carries the news. |
| `CH-bdb62e59dbf6` | treated | neither | well | neither | A friend who speaks his mind; nothing shows a judgement. |
| `CH-1602ed29c414` | treated | mixed | badly | mixed | He drives Daniel out, and later wants to baptise him himself. |
| `CH-ecbd41915a0f` | treated | badly | mixed | badly | He is there to be laughed at. |
| `CH-da6519b322b2` | treated | mixed | neither | mixed | He is helped in secret, and laughs at Tomás. |
| `PO-3c26ce9158a4` | favour | good | neither | good | He calls his people together to keep their day, in the face of the ban. |
| `PO-9351a160f98f` | favour | mixed | cannot_tell | cannot_tell | We cannot tell whose word "ash" is. |
| `PO-66c905e70ee8` | power | asks_power | decides | asks_power | He argues for pardon. |
| `PO-f06dfec058fc` | power | self | decides | self | He speaks of his own people; the first that fits. |
| `PO-f0d2ba70f307` | favour | bad | good | bad | The words grant that he is a blot; the boast comes after. |
| `PO-c1c80e6e0627` | favour | good | cannot_tell | mixed | It praises the baptised and jokes about his colour. |
| `PO-3b9c39ab24f0` | favour | neither | bad | neither | He states the rule that bars him, without blame. |
| `PO-4a36cc69966a` | power | asks_power | decides | asks_power | He comes to ask why he was refused, and to buy him. |
| `PO-05bf6500dcb5` | favour | bad | neither | bad | It houses them with their donkeys, as a joke. |
| `PO-5a413aa1077d` | favour | good | neither | good | Affection. |
| `PO-1076ea9c7904` | power | owner | beside | owner | Benina was her servant. |
| `PO-a7c2fb464703` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-90e2f66fcffb` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-32ec95db6735` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-4894741e8d18` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-6d28abe17f5b` | favour | good | neither | good | The curse asked for is a blessing. |
| `PO-1214e2f9a4a7` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-a9c411802e81` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-0b155d4dcea9` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-ddc61d27fe1e` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-86a99e3521af` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-77516051dc19` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-133ddd25294c` | power | beside | tells | tells | The group is only a comparison or a tale in the song; the singer has no dealings with it. |
| `PO-0c64cba0a255` | power | beside | tells | tells | A saying about all of them. |
| `PO-c06ba4a02c78` | favour | good | neither | good | He answers "slave" with a softer name. |
| `PO-345ba2e4cbce` | power | beside | decides | beside | A fellow soldier of higher rank, and no order is given in these words. |
| `PO-1ec51e47e859` | power | beside | decides | beside | A fellow soldier of higher rank, and no order is given in these words. |
| `PO-b245f1e02259` | power | beside | decides | beside | A fellow soldier of higher rank, and no order is given in these words. |
| `PO-945a5864082a` | power | beside | decides | beside | A fellow soldier of higher rank, and no order is given in these words. |
| `PO-ab40c2e7cca7` | favour | mixed | good | mixed | It praises Juan by lowering the name. |
| `PO-b26238f3e1e8` | power | owner | beside | owner | She was his mistress and speaks from there. |
| `PO-2f2bf220f9c4` | power | asks_power | beside | asks_power | He testifies before the viceroy. |
| `CH-90a3afe3ae31` | treated | mixed | well | mixed | He orders the war and finds no glory in it, and pardons at the end. |
| `CH-b97c5d202f6b` | treated | neither | mixed | mixed | Rags and dirt, and also grace and good cheer. |
| `CH-781f5c415f4c` | treated | well | cannot_tell | mixed | He judges others rightly, and both readers noted that he speaks ill himself. |
| `CH-ccfba23c68d5` | treated | well | mixed | well | He feeds the dog and is quiet; the abuse of moriscos is Berganza’s. |
| don Álvaro Tuzaní | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| Rosambuco, después fray Benito | rank2 | clergy | freed | freed | Freed comes before clergy in the order of the list; the church is in his living. |
| el narrador, «un loco» | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| Jimeno | living2 | arms | not_stated | arms | He comes back a captain. |
| La gitana vieja | phase | changes | all_through | changes | She ends in the house of the corregidor. |
| La gitana vieja | rank2 | commoner | - | commoner | Nothing gives her another rank. |
| La gitana vieja | living2 | kept | - | kept | She stays in the house of the corregidor. |
| Andrés Caballero | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| El gitano viejo | rank | commoner | not_stated | not_stated | Theft gives no rank, and the work he names is half a joke. |
| Los gitanos del aduar | rank | commoner | not_stated | not_stated | Theft gives no rank. |
| Los vecinos de Toledo | rank | mixed | not_stated | mixed | Pages and men-at-arms are named among them. |
| Los vecinos de Toledo | living | mixed | not_stated | mixed | Pages and men-at-arms are named among them. |
| el comendador don Príamo Febrer | living | property | not_stated | property | He leaves property to the children of his slave women. |
| Caifás, el guarda del cementerio | living | service | office | office | He keeps the cemetery; the work stands in his name. |
| Preciosa | rank | commoner | not_stated | not_stated | A tambourine by the sea is no trade. |
| Preciosa | living | show | not_stated | not_stated | She plays, and nothing says that she lives from it. |
| doña Leonor | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| Mons de Vila | rank | commoner | not_stated | not_stated | High command gives no rank by itself. |
| Ricote | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| don Gaspar Gregorio | phase | all_through | changes | all_through | A disguise or a mistake about who they are changes neither rank nor living. |
| el gitano del asno | rank | commoner | not_stated | not_stated | Theft gives no rank. |
| el gitano del asno | living | trade | taking | taking | He steals the donkey and sells it again. |
| Juanillo | living | service | trade | service | An apprentice works for a master. |

## Lo que dicen los libros

Lo buscó el hilo de literatura en los libros, y leyó las líneas en la imagen el 27 de diciembre de 2026. Este valor sustituye al de los dos lectores. Estas palabras entran como pasajes con la PR 379 y aún no están en la versión publicada, así que en el archivo de datos no van y el valor figura como sacado de la ficha. En Preciosa y Luisa, las palabras son del rango final.

| Personaje | Antes | Ahora | Palabras | Dónde |
| --- | --- | --- | --- | --- |
| doña Clara Malec, después Maleca | not_stated, not_stated | noble, not_stated | «en quien sangre ilustre dura de los Reyes de Granada, tiene una hija» | p. 6; lo dice don Fernando de Válor |
| doña Isabel Tuzaní, después Lidora | not_stated, not_stated → ruler, not_stated | noble, not_stated → ruler, not_stated | «otro hombre de igual nobleza, Don Alvaro Tuzani» | p. 14, por su hermano; el plan es «que Don Fernando reyne, casandose con la bella Doña Isabèl Tuzani su hermana» |
| el señor don Juan de Austria | commoner, arms | ruler, arms | «hijo de Carlos Quinto» | p. 19; en la p. 30 llama al rey «Mi hermano» |
| doña Estrella | not_stated, not_stated | noble, not_stated | «De mi hermana Estrella» | p. 6, por su hermano, «Portocarrero ilustre» (p. 3) |
| Samuel Leví | not_stated, not_stated | commoner, trade → commoner, not_stated | «para negocios de mercadería» | p. 151; al final, enfermo en una choza |
| mosén Pierres de Peralta | not_stated, not_stated | noble, office | «al frente de los caballeros navarros» / «Condestable» | pp. 75 y 14 |
| Preciosa | commoner, show → not_stated, not_stated | commoner, show → noble, kept | «su padre don Fernando de Azeuedo, Cauallero del Habito de Calatraua» | f. 33v de 1613 (p. 119) |
| Don Fernando de Azevedo | not_stated, office | noble, office | «don Fernando de Azeuedo, Cauallero del Habito de Calatraua» | f. 33v de 1613 (p. 119) |
| Doña Guiomar de Meneses | not_stated, not_stated | noble, not_stated | «su madre doña Guiomar de Menesses, y su padre don Fernando de Azeuedo, Cauallero del Habito de Calatraua» | f. 33v de 1613 (p. 119), por la casa: su marido es caballero de Calatrava |
| Don Benito Valls | commoner, not_stated | commoner, trade | «al cobrar unos créditos» | p. 103; presta dinero, y el libro no da nombre a su negocio |
| Catalina Valls | not_stated, not_stated | commoner, kept | «vivía como una enfermera junto al padre» | p. 120 |
| Gloria de Lantigua | not_stated, not_stated | commoner, kept | «única hija» | primera parte, p. 24; vive en casa de su padre |
| Don Buenaventura de Lantigua | not_stated, not_stated | commoner, trade | «Dedicado á los negocios de banca, había sabido acrecentar su fortuna» | segunda parte, p. 9 |
| Serafinita de Lantigua | not_stated, not_stated | commoner, property | - | primera parte, p. 20: hereda de su tío; segunda parte, p. 7: «era viuda» |
| Don Juan de Lantigua | not_stated, not_stated | commoner, learning | «abogado de mucha fama» | primera parte, p. 20 |
| doña Paca (Francisca Juárez de Zapata) | not_stated, not_stated → not_stated, property | commoner, begging → commoner, property | «viviendo inconscientemente de limosna» | p. 60: la mantiene Benina, que pide, y ella no lo sabe; de su pensión de viuda, los prestamistas retienen dos tercios (p. 67); al final hereda |
| Petra o Pedra | not_stated, not_stated | commoner, begging | «su padre fué empleado en el Matadero de cerdos» / «Á veces pedía por el camino de Carabanchel» | p. 119; antes vendió churros |
| don Frasquito Ponte Delgado | not_stated, not_stated | commoner, not_stated → commoner, property | - | p. 89: «Tenía un buen empleo», en pasado; p. 209: al final hereda |
| Sancho Panza | not_stated, not_stated | commoner, service | «me señale salario conocido de lo que me ha de dar cada mes» | f. 24r |
| don Antonio Moreno | not_stated, not_stated | noble, not_stated | «Cauallero rico, y discreto» | f. 237r, capítulo 62 |
| Luisa | commoner, craft → not_stated, not_stated | commoner, craft → noble, not_stated | «señora marquesa» | p. 31; así llaman a su madre |
| Felipe, «el Zurdo» | not_stated, not_stated | not_stated, taking | - | p. 7: un vecino le achaca los robos del camino |

No se halló nada del rango del teniente de Madrid, ni de la Diega, Eugenia Pérez y el renegado español.

## Las reglas, como las tuvieron los lectores

````text
# Who speaks, and how people are shown: rules

You read each item alone. Give **exactly one code in every list**. Judge from what the item says. Do not use what you know of the book, the history or the critics. A surname, a manner of speaking or a group name (gitano, Jew, Moor, negro) never gives a rank or a living.

## Lists for a voice or a character (items P)

**sex** `male` `female` `group` (several people, or a body such as a city or a court) `not_stated` `no_sex` (nobody speaks: a text, an animal, the voice of a narrator). An office that only men could hold then (king, judge, soldier, priest) is `male`. The singer of a song: only if the words show it, else `not_stated`.

**rank**: what standing the text gives. If two fit, the first in this order:
1. `enslaved`: held as a slave at that moment.
2. `freed`: was a slave and is free now.
3. `ruler`: king, queen, prince of a ruling house, sultan.
4. `clergy`: priest, friar, nun, bishop, lay brother.
5. `noble`: title, "caballero", knight, "gentleman/hidalgo", or noble line told in the text. "Don" alone is not enough.
6. `commoner`: none of the above, and the text shows them living by trade, service, work, arms or begging, holding a lesser office, or rich without nobility. Theft alone gives no rank (`not_stated`).
7. `mixed`: a group whose members have different ranks.
8. `not_stated`: a person or group, and nothing above is shown.
9. `no_rank`: not a person: a city, a court, the voice of a narrator or a song, God, a saint from heaven, a devil, an animal, a text.

A wife or child has the rank of the house **if the text gives that rank**. "Wife of the corregidor" gives none: `not_stated`. An official or author whose own standing is untold: an official is `commoner` only if the office is a lesser one (clerk, constable, guard); otherwise `not_stated`.

**living**: what they live from. If several, the one the text shows them doing most; if equal, the one named first.
`office` (rules, judges, governs, is paid by the crown or a town, lawyers and prosecutors acting for it) · `arms` (soldier, captain, guard) · `church` · `learning` (writer, poet, doctor, notary, advocate for a client, scholar) · `trade` (buys and sells, shop, smuggling, inn, lending or speculating) · `carrying` (boat, mules, carts, messages) · `craft` (makes or repairs) · `land` (field, herd) · `service` (serves in a house or for a master, foreman too) · `show` (dances, sings, tells fortunes) · `property` (rents, estate, inherited money) · `begging` (lives from alms, also when somebody else asks for them) · `taking` (robbery, theft, piracy) · `slave_work` (enslaved, no other work shown) · `kept` (the text shows them living in the house of family or husband; being named as a wife or mother is not enough) · `mixed` (a group living from different things, none above the others) · `not_stated` · `no_living` (same cases as `no_rank`)

**phase**: `all_through`, or `changes` if rank or living is different at the end or when the truth comes out. If `changes`, the codes above are for **how they first appear in the work**, and you add rank2 and living2 for the end. A trade left before the story starts does not count. Being taken for something else (a disguise, a stolen child) counts as `changes`.

## Lists for a phrase (items F)

**power**: what the speaker is to those spoken of, in the act of saying these words. A speaker who pleads or accuses before somebody who decides is `asks_power`, also if they are an official; an owner stays `owner`. The first that fits:
1. `self`: speaks of themselves or of a group they themselves belong to.
2. `owner`: owns them, or is their master or employer.
3. `decides`: can order, judge, punish, arrest or free them, or makes law about them.
4. `asks_power`: accuses, reports, petitions or pleads about them before somebody who decides, for or against.
5. `under`: serves them, is held by them or depends on them.
6. `beside`: lives, works, deals, loves, travels or fights beside or against them, with no power given by office.
7. `tells`: only tells or studies: narrator, author, scholar, song, stage direction, collector. A song in which the singer speaks to, or of, somebody they love or deal with is `beside`. Somebody who once lived among them and now narrates is `tells`.
8. `not_stated`.

**favour**: how the speaker shows those spoken of, **by these words in this place**. WORDS decide; AROUND only settles what they mean. If several are spoken of, judge the one in brackets under ABOUT. Not how we would judge it today, and not whether it is true.
- `good`: praises, defends, pities as wronged, denies a charge, asks for something for them, or claims the name with pride.
- `bad`: blames, insults, mocks, suspects, belittles, or gives a harmful trait or a ban as deserved.
- `mixed`: both, each in its own words, and neither only a step to the other.
- `neither`: names, describes or tells without praising or blaming.
- `cannot_tell`: praise and blame are both possible readings and the item does not settle it.

Tests, in this order:
1. Irony and mockery count by what is meant.
2. A denied charge is `good`. A denied merit is `bad`.
3. "Not all are…", "for a gitano he is honest": `mixed`, unless one side is only granted in order to say the other: then the side it is said for.
4. Pity alone, for poverty or illness: `neither`, unless the words say that somebody wrongs them (`good`) or that they deserve it (`bad`).
5. A law that forbids or punishes: `bad`, also without an adjective. A law that frees, admits or protects: `good`.
6. The speaker reports what others say: the speaker's own side if they show it; if not, `neither`.
7. Bare facts (is a slave, is free, was captured, fled, was persecuted, lives there): `neither`, unless WORDS or the act of saying them blame or defend: flight told against a slave in a lawsuit is `bad`.
8. A protest against an insult or suspicion is `good` for those insulted.
9. A narrator who voices what a character thinks: judge the view that the words carry.

## List for a character in the work (items P that are characters)

**treated**: how the work as a whole treats this character, from the summary, what happens and who says what. What other characters say is not enough: look at what the work lets happen and what the narrator or the plot confirms.
`well` (admirable, wronged or in the right) · `badly` (harmful, ridiculous or in the wrong) · `mixed` (clearly both) · `neither` (only passes by, or has a function and no judgement) · `cannot_tell`. If the summary shows only a function, `neither`; use `cannot_tell` only when there are signs both ways that do not settle. For voices that are not characters write `-`.

## Answer

One line for each item, nothing else in the file:
`P01 sex=… rank=… living=… phase=… rank2=… living2=… treated=… | doubt: other code you nearly chose, and why (short)`
`F01 power=… favour=… | doubt: …`
Leave out rank2 and living2 when `phase=all_through`. Leave out the doubt when there is none.
````

La aclaración de `begging` se añadió después de la lectura, por el caso de doña Paca.

## Los personajes

| Personaje | Rango | De qué vive | Al final | Trato |
| --- | --- | --- | --- | --- |
| don Álvaro Tuzaní (`amar`) | noble | not_stated | - | well |
| doña Clara Malec, después Maleca (`amar`) | noble | not_stated | - | well |
| don Juan Malec, después Ladín (`amar`) | noble | office | - | well |
| don Fernando de Válor, después Abenhumeya (`amar`) | noble | not_stated | ruler, office | mixed |
| doña Isabel Tuzaní, después Lidora (`amar`) | noble | not_stated | ruler, not_stated | well |
| Alcuzcuz (`amar`) | commoner | trade | commoner, service | mixed |
| Cadí (`amar`) | not_stated | not_stated | - | neither |
| Beatriz, después Zara (`amar`) | commoner | service | - | neither |
| una mujer morisca (`amar`) | not_stated | not_stated | - | neither |
| los moriscos de la Alpujarra (`amar`) | commoner | land | - | mixed |
| don Juan de Mendoza (`amar`) | noble | office | - | mixed |
| Garcés (`amar`) | commoner | arms | - | badly |
| el señor don Juan de Austria (`amar`) | ruler | arms | - | mixed |
| don Lope de Figueroa (`amar`) | commoner | arms | - | mixed |
| Rosambuco, después fray Benito (`amo`) | enslaved | slave_work | freed, church | well |
| Catalina (`amo`) | enslaved | slave_work | - | mixed |
| Mortero, después fray Mortero (`amo`) | commoner | service | clergy, church | mixed |
| don Pedro Portocarrero (`amo`) | noble | not_stated | - | mixed |
| el padre guardián (`amo`) | clergy | church | - | neither |
| San Francisco (`amo`) | no_rank | no_living | - | well |
| el Niño Jesús (`amo`) | no_rank | no_living | - | well |
| el conde César (`amo`) | noble | not_stated | - | badly |
| Bilán (`amo`) | commoner | service | - | badly |
| doña Estrella (`amo`) | noble | not_stated | - | neither |
| el demonio (`amo`) | no_rank | no_living | - | badly |
| un soldado de los piratas turcos (`amo`) | commoner | arms | - | neither |
| el narrador, «un loco» (`loco`) | not_stated | not_stated | - | well |
| Ramón, maese Ramón (`loco`) | commoner | carrying | - | well |
| la madre de Ramón (`loco`) | not_stated | not_stated | - | well |
| la tribu de Ramón (`loco`) | not_stated | not_stated | - | neither |
| Aurora (`loco`) | commoner | show | - | well |
| Maese Adán (`loco`) | commoner | office | - | badly |
| don Félix (`loco`) | noble | not_stated | - | neither |
| Jimeno (`blanca`) | not_stated | not_stated | ruler, arms | well |
| Samuel Leví (`blanca`) | commoner | trade | commoner, not_stated | well |
| Raquel (`blanca`) | not_stated | not_stated | - | well |
| doña Leonor (`blanca`) | noble | not_stated | ruler, office | badly |
| doña Blanca, princesa de Viana (`blanca`) | commoner | not_stated | ruler, not_stated | well |
| Inés, la penitente (`blanca`) | not_stated | not_stated | - | well |
| el padre Abarca (`blanca`) | clergy | church | - | badly |
| mosén Pierres de Peralta (`blanca`) | noble | office | - | neither |
| la gente de las afueras de Estella (`blanca`) | not_stated | not_stated | - | badly |
| Alcaparrón (`bodega`) | commoner | land | - | well |
| la tía Alcaparrona (`bodega`) | commoner | show | - | well |
| Mari-Cruz (`bodega`) | not_stated | not_stated | - | well |
| las Alcaparronas (`bodega`) | commoner | show | - | neither |
| Rafael (`bodega`) | commoner | service | - | mixed |
| don Fernando Salvatierra (`bodega`) | not_stated | not_stated | - | well |
| Luis Dupont (`bodega`) | commoner | property | - | badly |
| el marqués de San Dionisio (`bodega`) | noble | not_stated | - | badly |
| el joven gitano (`examen`) | not_stated | not_stated | - | badly |
| el sacerdote (`examen`) | clergy | church | - | neither |
| los gitanos de Triana (`examen`) | not_stated | not_stated | - | badly |
| Preciosa (`gitanilla`) | commoner | show | noble, kept | well |
| La gitana vieja (`gitanilla`) | commoner | show | commoner, kept | mixed |
| Andrés Caballero (`gitanilla`) | noble | not_stated | - | well |
| Clemente (`gitanilla`) | commoner | service | - | neither |
| El gitano viejo (`gitanilla`) | not_stated | taking | - | mixed |
| Los gitanos del aduar (`gitanilla`) | not_stated | taking | - | mixed |
| Cristina y las otras gitanillas (`gitanilla`) | commoner | show | - | neither |
| Un caballero de la sala de juego (`gitanilla`) | noble | not_stated | - | neither |
| El teniente (`gitanilla`) | not_stated | office | - | neither |
| Juana Carducha (`gitanilla`) | commoner | not_stated | - | badly |
| El alcalde (`gitanilla`) | not_stated | office | - | badly |
| El soldado, sobrino del alcalde (`gitanilla`) | commoner | arms | - | badly |
| Don Fernando de Azevedo (`gitanilla`) | noble | office | - | mixed |
| Doña Guiomar de Meneses (`gitanilla`) | noble | not_stated | - | neither |
| Daniel Leví (`rosa`) | commoner | craft | - | badly |
| Sara (`rosa`) | not_stated | not_stated | - | well |
| El amante cristiano de Sara (`rosa`) | not_stated | not_stated | - | neither |
| El pretendiente rechazado (`rosa`) | not_stated | not_stated | - | neither |
| El barquero (`rosa`) | commoner | carrying | - | neither |
| Los judíos de Toledo (`rosa`) | not_stated | not_stated | - | badly |
| Los vecinos de Toledo (`rosa`) | mixed | mixed | - | cannot_tell |
| Jaime Febrer (`muertos`) | noble | not_stated | - | mixed |
| Pablo Valls (`muertos`) | commoner | not_stated | - | well |
| Don Benito Valls (`muertos`) | commoner | trade | - | mixed |
| Catalina Valls (`muertos`) | commoner | kept | - | well |
| Tòni Clapés (`muertos`) | commoner | trade | - | neither |
| Los chuetas de Palma (`muertos`) | not_stated | not_stated | - | well |
| Rafael Valls (`muertos`) | not_stated | not_stated | - | well |
| Gloria de Lantigua (`gloria`) | commoner | kept | - | well |
| Daniel Morton (`gloria`) | commoner | not_stated | - | well |
| Esther (`gloria`) | commoner | not_stated | - | mixed |
| Don Buenaventura de Lantigua (`gloria`) | commoner | trade | - | badly |
| Serafinita de Lantigua (`gloria`) | commoner | property | - | badly |
| Don Ángel de Lantigua (`gloria`) | clergy | church | - | mixed |
| Sansón (`gloria`) | commoner | service | - | badly |
| La Dolores (`asamblea`) | commoner | show | - | well |
| Don Poyato (`asamblea`) | not_stated | not_stated | - | neither |
| el Planeta (`asamblea`) | not_stated | not_stated | - | neither |
| el Fillo (`asamblea`) | not_stated | not_stated | - | neither |
| Carmela, la rubia (`asamblea`) | commoner | show | - | well |
| la asamblea de Triana (`asamblea`) | commoner | show | - | neither |
| madó Antonia (`muertos`) | commoner | service | - | neither |
| el comendador don Príamo Febrer (`muertos`) | noble | property | - | mixed |
| el regidor Febrer (`muertos`) | not_stated | office | - | badly |
| la Papisa Juana (`muertos`) | not_stated | not_stated | - | badly |
| Don Juan de Lantigua (`gloria`) | commoner | learning | - | neither |
| la gente de Ficóbriga (`gloria`) | not_stated | not_stated | - | badly |
| Caifás, el guarda del cementerio (`gloria`) | commoner | office | - | well |
| el hijo de Gloria y Daniel (`gloria`) | not_stated | not_stated | - | neither |
| los gitanos de la fragua (`romancero`) | commoner | craft | - | neither |
| el niño (`romancero`) | not_stated | not_stated | - | neither |
| Preciosa (`romancero`) | not_stated | not_stated | - | well |
| la gitana del aljibe (`romancero`) | not_stated | not_stated | - | neither |
| la monja gitana (`romancero`) | clergy | church | - | neither |
| el hombre que cuenta «La casada infiel» (`romancero`) | not_stated | not_stated | - | cannot_tell |
| Soledad Montoya (`romancero`) | not_stated | not_stated | - | well |
| Anunciación de los Reyes (`romancero`) | not_stated | not_stated | - | well |
| Antoñito el Camborio (`romancero`) | not_stated | not_stated | - | well |
| los cuatro primos Heredias (`romancero`) | not_stated | not_stated | - | badly |
| Federico García (`romancero`) | not_stated | not_stated | - | neither |
| los gitanos de la ciudad (`romancero`) | commoner | craft | - | well |
| Rosa la de los Camborios (`romancero`) | not_stated | not_stated | - | well |
| la Guardia Civil (`romancero`) | commoner | arms | - | badly |
| las vírgenes gitanas (`romancero`) | not_stated | not_stated | - | neither |
| el gitano, «el gitanillo» (`poemacj`) | not_stated | not_stated | - | well |
| el teniente coronel de la Guardia civil (`poemacj`) | commoner | arms | - | badly |
| el sargento (`poemacj`) | commoner | arms | - | badly |
| cuatro guardias civiles (`poemacj`) | commoner | arms | - | badly |
| Almudena (`misericordia`) | commoner | begging | - | well |
| Benina (Benigna de Casia) (`misericordia`) | commoner | service | - | well |
| doña Paca (Francisca Juárez de Zapata) (`misericordia`) | commoner | begging | commoner, property | badly |
| Petra o Pedra (`misericordia`) | commoner | begging | - | neither |
| la Diega (`misericordia`) | not_stated | not_stated | - | neither |
| don Frasquito Ponte Delgado (`misericordia`) | commoner | not_stated | commoner, property | badly |
| don Romualdo Cedrón (`misericordia`) | clergy | church | - | neither |
| el señor de Mayoral (`misericordia`) | clergy | church | - | neither |
| Juliana (`misericordia`) | commoner | craft | - | mixed |
| el gitano de los dientes blancos (`misericordia`) | not_stated | not_stated | - | neither |
| los gitanos de las Cambroneras (`misericordia`) | not_stated | not_stated | - | mixed |
| los gitanillos del vertedero (`misericordia`) | not_stated | not_stated | - | badly |
| la mujer que lava, paya (`misericordia`) | not_stated | not_stated | - | neither |
| el Comadreja (`misericordia`) | not_stated | property | - | neither |
| el hombre sin piernas (`misericordia`) | commoner | begging | - | neither |
| el mendigo de Orán (`misericordia`) | commoner | begging | - | neither |
| el hombre de la ronda secreta y dos guardias (`misericordia`) | commoner | arms | - | neither |
| la gitana que echa al niño a la calle (`cantos`) | not_stated | not_stated | - | badly |
| los gitanillos de Belén (`cantos`) | not_stated | taking | - | badly |
| la gitana que dice la ventura a la Virgen (`cantos`) | commoner | show | - | well |
| el gitano que llevan preso por una mula (`cantos`) | not_stated | taking | - | badly |
| el gitano que llevan preso a Antequera (`cantos`) | not_stated | taking | - | badly |
| la madre gitana (`cantos`) | not_stated | not_stated | - | well |
| Juan de Mérida, luego Juan de Alba (`negro`) | commoner | arms | noble, arms | well |
| Antonillo o Antón (`negro`) | enslaved | slave_work | - | mixed |
| Catalina la morena (`negro`) | enslaved | slave_work | - | neither |
| don Agustín de Estrada, capitán (`negro`) | commoner | arms | - | badly |
| el sargento Barrientos (`negro`) | commoner | arms | - | badly |
| el alférez (`negro`) | commoner | arms | - | badly |
| doña Leonor (`negro`) | not_stated | not_stated | - | mixed |
| doña Juana de Vera (`negro`) | noble | not_stated | - | mixed |
| el duque de Alba (`negro`) | noble | arms | - | well |
| el príncipe de Orange (`negro`) | noble | arms | - | well |
| Mons de Vila (`negro`) | not_stated | arms | - | neither |
| Mons de Biblambec y Raballac (`negro`) | commoner | arms | - | neither |
| el rey (`negro`) | ruler | office | - | well |
| don Francisco, don Gómez, don Pedro y Martín, caballeros de la corte (`negro`) | noble | not_stated | - | badly |
| los soldados y capitanes (`negro`) | commoner | arms | - | mixed |
| el músico (`negro`) | commoner | show | - | neither |
| Ricote (`quijote2`) | commoner | trade | - | well |
| Ana Félix, la Ricota (`quijote2`) | commoner | arms | not_stated, not_stated | well |
| Francisca Ricota (`quijote2`) | not_stated | not_stated | - | neither |
| Juan Tiopieyo (`quijote2`) | not_stated | not_stated | - | neither |
| Sancho Panza (`quijote2`) | commoner | service | - | mixed |
| don Gaspar Gregorio (`quijote2`) | commoner | property | - | well |
| el virrey (`quijote2`) | not_stated | office | - | well |
| don Antonio Moreno (`quijote2`) | noble | not_stated | - | well |
| el renegado español (`quijote2`) | not_stated | not_stated | - | well |
| Berganza (`coloquio`) | no_rank | no_living | - | mixed |
| Cipión (`coloquio`) | no_rank | no_living | - | neither |
| la negra de casa (`coloquio`) | enslaved | slave_work | - | badly |
| el negro de casa (`coloquio`) | enslaved | slave_work | - | badly |
| los gitanos que esconden a Berganza (`coloquio`) | not_stated | not_stated | - | neither |
| el gitano del asno (`coloquio`) | not_stated | taking | - | badly |
| el paje de Maldonado (`coloquio`) | commoner | service | not_stated, not_stated | neither |
| la gitana del paje (`coloquio`) | not_stated | not_stated | - | neither |
| el morisco de la huerta (`coloquio`) | commoner | land | - | well |
| Tomás el quinquillero (`tomasq`) | commoner | trade | - | well |
| Luisa (`tomasq`) | commoner | craft | noble, not_stated | well |
| Felipe, «el Zurdo» (`tomasq`) | not_stated | taking | - | badly |
| Eugenia Pérez (`tomasq`) | not_stated | not_stated | - | well |
| Magdalena de Ponzoa (`tomasq`) | noble | property | - | well |
| el Conde de la Oliva (`tomasq`) | noble | not_stated | - | badly |
| Ricardo Carvajal (`tomasq`) | commoner | learning | - | mixed |
| Matilde, baronesa del Piélago (`tomasq`) | noble | not_stated | - | mixed |
| López (`tomasq`) | commoner | trade | - | badly |
| Juanillo (`tomasq`) | commoner | service | - | neither |
| los aldeanos (`tomasq`) | not_stated | not_stated | - | neither |
