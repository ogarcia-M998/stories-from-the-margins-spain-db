# Quién habla y cómo muestra a las personas: gitanillas, negros de escena, Raquel, Urdimalas y los moriscos expulsados

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **De dónde sale:** de las fichas y pasajes de [literatura-gitanillas-01](../literatura-gitanillas-01/report.md), [literatura-negros-escena-01](../literatura-negros-escena-01/report.md), [literatura-raquel-urdimalas-01](../literatura-raquel-urdimalas-01/report.md) y [literatura-expulsion-moriscos-01](../literatura-expulsion-moriscos-01/report.md). No se abrió ningún libro
- **Las reglas** son las de [quien-habla-01](../quien-habla-01/report.md)

## Cuánto coinciden los dos lectores

Los dos son inteligencia artificial y leyeron por separado.

| Lista | Igual | De |
| --- | --- | --- |
| Sexo | 81 | 82 |
| Rango | 77 | 82 |
| Modo de vida | 74 | 82 |
| Si cambia | 78 | 82 |
| Cómo trata la obra al personaje | 67 | 75 |
| Poder de quien habla | 281 | 298 |
| Bien o mal | 281 | 298 |

## Quién muestra bien o mal

| Obra | Quien habla | Frases | Bien | Mal | Las dos cosas | Ninguna |
| --- | --- | --- | --- | --- | --- | --- |
| La gitanilla de Madrid, comedia | Los del grupo | 19 | 6 | 4 | 0 | 9 |
| La gitanilla de Madrid, comedia | Los demás | 11 | 0 | 8 | 1 | 2 |
| La gitanilla de Madrid, romance | Los del grupo | 2 | 0 | 0 | 0 | 2 |
| La gitanilla de Madrid, romance | Los demás | 11 | 3 | 2 | 0 | 6 |
| Villancicos de Valladolid, 1748 | Los del grupo | 4 | 2 | 1 | 0 | 1 |
| Villancicos de Valladolid, 1748 | Los demás | 3 | 1 | 2 | 0 | 0 |
| El negro valiente en Flandes, segunda parte | Los del grupo | 20 | 4 | 8 | 0 | 8 |
| El negro valiente en Flandes, segunda parte | Los demás | 26 | 5 | 19 | 0 | 2 |
| La negra por el honor | Los demás | 12 | 5 | 0 | 0 | 7 |
| El negro más prodigioso | Los del grupo | 21 | 9 | 4 | 0 | 8 |
| El negro más prodigioso | Los demás | 21 | 4 | 12 | 2 | 3 |
| La Raquel | Los del grupo | 19 | 11 | 3 | 0 | 5 |
| La Raquel | Los demás | 20 | 2 | 18 | 0 | 0 |
| Pedro de Urdimalas | Los del grupo | 6 | 0 | 2 | 0 | 4 |
| Pedro de Urdimalas | Los demás | 18 | 4 | 4 | 0 | 9 |
| La expulsión de los moriscos | Los del grupo | 26 | 15 | 2 | 0 | 9 |
| La expulsión de los moriscos | Los demás | 39 | 16 | 21 | 0 | 2 |
| La morisca | Los del grupo | 10 | 5 | 2 | 0 | 3 |
| La morisca | Los demás | 10 | 3 | 4 | 0 | 3 |

- Son frases elegidas y no miden la obra entera. En Pedro de Urdimalas hay una frase más de los demás, que no se puede decidir (`cannot_tell`).
- «Los del grupo» son: Preciosa, Maldonado, el padre gitano de Estela, la gitanilla de los villancicos y los gitanos del mesón; don Juan de Alba, Antonillo y Filipo; Raquel y Rubén; Diego Alcacer, Molina, Alamín, Mari-Cruz y Ben Afar.
- **Quien se disfraza no va con los del grupo.** Don Juan de Oviedo, Julio y el conde de Valverde se visten de gitanos, Lucrecia se viste de gitano, y doña Leonor Centellas se tiñe la cara. Su voz va como ajena (`other`).
- **Preciosa va con los del grupo**, aunque al final resulte hija de caballeros: habla como gitana y así la tienen todos.
- **Doña Leonor defiende a don Juan de Alba ante el rey.** Esas tres frases van como `asks_power`.
- **Lo que se dice de quien no está** va como `tells`: el judío en los villancicos, la negra en boca de Preciosa.
- **La lástima sola va como `neither`.** «Los moriscos desdichados» no culpa a nadie. «Para siempre, de España arrojados fuimos» sí dice quién sufre un daño, y va como `good`.

## Los casos en que no coinciden

| Quién o qué | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- |
| Francisco Molina | Rango | commoner | not_stated | not_stated | no words give him a standing |
| Francisco Molina | Modo de vida | arms | taking | taking | he comes with a pirate ship, and the defence of Galera was before the story |
| Francisco Molina | Si cambia | changes | all_through | all_through | he is the same from beginning to end |
| Francisco Molina | Rango al final | commoner | - | - | nothing changes from beginning to end |
| Francisco Molina | Modo de vida al final | taking | - | - | nothing changes from beginning to end |
| Fernando Alamín | Rango | not_stated | commoner | commoner | he works as a gardener |
| Fernando Alamín | Modo de vida | not_stated | service | service | he is the gardener of a convent |
| Fernando Alamín | Si cambia | changes | all_through | all_through | passing for an Old Christian changes neither his rank nor his work |
| Fernando Alamín | Rango al final | commoner | - | - | nothing changes from beginning to end |
| Fernando Alamín | Modo de vida al final | land | - | - | nothing changes from beginning to end |
| Fernando Alamín | Cómo trata la obra al personaje | neither | badly | badly | he opens the door to the pirates, and the work gives him no merit |
| doña Isabel de Torrellas | Modo de vida | kept | not_stated | not_stated | being named as a daughter is not enough |
| don Vicente Torrellas | Modo de vida | not_stated | arms | not_stated | his war against the moriscos was before the story |
| Teodora | Cómo trata la obra al personaje | neither | badly | neither | the work gives her one line and does not judge her |
| Maldonado | Cómo trata la obra al personaje | mixed | badly | mixed | he steals and orders others to steal, and he is devout and gives alms |
| el padre gitano de Estela | Si cambia | all_through | changes | all_through | the goods are given only when the story closes |
| el padre gitano de Estela | Rango al final | - | not_stated | - | nothing changes from beginning to end |
| el padre gitano de Estela | Modo de vida al final | - | property | - | nothing changes from beginning to end |
| la madre gitana de Estela | Si cambia | all_through | changes | all_through | the goods are given only when the story closes |
| la madre gitana de Estela | Rango al final | - | not_stated | - | nothing changes from beginning to end |
| la madre gitana de Estela | Modo de vida al final | - | property | - | nothing changes from beginning to end |
| la madre gitana de Estela | Cómo trata la obra al personaje | neither | mixed | mixed | she kept a child who was not hers, and she confesses and saves her |
| la hija del mesonero | Rango | not_stated | commoner | commoner | her house lives from an inn |
| el virrey y la virreina | Rango | noble | not_stated | not_stated | the office is told and their own standing is not |
| el virrey y la virreina | Cómo trata la obra al personaje | mixed | neither | mixed | he condemns innocent people, and in the end he is the father who finds his daughter |
| el Príncipe de Orange | Modo de vida | not_stated | office | office | he rules, like the other princes and kings of these works |
| Mons de Bibamblec | Cómo trata la obra al personaje | neither | badly | neither | he mourns his father, and the work does not judge him |
| Cosicurbo | Cómo trata la obra al personaje | neither | well | well | he is wise and takes in the child |
| Teodora | Modo de vida | kept | not_stated | not_stated | no words tell what she lives from |
| Raquel | Modo de vida | kept | office | office | she has ruled in the name of the king for seven years |
| Rubén | Modo de vida | office | service | service | he serves Raquel, and holds no office |
| acompañamiento de judíos y judías | Rango | commoner | not_stated | not_stated | they come on and do not speak |
| los gitanos y las gitanas del mesón | Cómo trata la obra al personaje | neither | mixed | neither | they dance and accompany, and the work does not judge them |
| lyric | Sexo | no_sex | not_stated | no_sex | it is only the voice of the song |
| «descendiente / del último rey moro de Valencia» | Poder de quien habla | self | beside | self | both belong to the group |
| «eras un cristiano viejo / supusiste: que, admitido / de jardinero, habitabas / en este» | Poder de quien habla | self | beside | self | both belong to the group |
| «que tu raza, que tu ley, / que tu nobleza envidiable / y la voluntad paterna, / dicien» | Poder de quien habla | beside | decides | decides | he is her father and forbids her that love |
| «ni sangre judía» | Poder de quien habla | tells | not_stated | tells | the words speak of people who are not there |
| «tomàra ser yo una negra» | Poder de quien habla | tells | not_stated | tells | the words speak of people who are not there |
| «hurtada, mejor le cuelguen / à quien quiera que tal piensa» | Poder de quien habla | self | beside | self | she speaks of what people think of gitanos, and she is one |
| «es menester que las manos / jueguen de todos los dedos» | Poder de quien habla | self | decides | self | he is one of them |
| «embustes / las Gitanas oy celebran, / engañando mentecatos» | Poder de quien habla | tells | self | tells | it is a heading in an account book |
| «aquella / noche anduvo una Gitana / por el barrio» | Poder de quien habla | tells | beside | tells | the words speak of people who are not there |
| «vistiendo nuestra librea / dos años corriendo Mundo» | Poder de quien habla | self | beside | self | he says "our dress": he speaks of his own people |
| «te amaga el Hebreo / con el azote» | Poder de quien habla | tells | not_stated | tells | the words speak of people who are not there |
| «sacudiendo Hebreos determino, / y acabarè con ellos» | Poder de quien habla | tells | not_stated | tells | the words speak of people who are not there |
| «essos Tyranos» | Poder de quien habla | tells | not_stated | tells | the words speak of people who are not there |
| «aun siendo bozal Negro, / fuerte, brioso y bizarro» | Poder de quien habla | beside | asks_power | asks_power | she defends him before the king |
| «(aunque Negro) quiera honrado / defenderle, como otro / Cán» | Poder de quien habla | beside | asks_power | asks_power | she defends him before the king |
| «aun siendo humildes sugetos, / hay alientos sublimados» | Poder de quien habla | beside | asks_power | asks_power | she defends him before the king |
| «su pálido color / adulterinos los llama» | Poder de quien habla | tells | beside | tells | he speaks of a people of lighter skin, who are not there |
| «¡Tú eres morisco tambien!» | Bien o mal | neither | bad | neither | the words only give the name |
| «los míseros, los vencidos, / nosotros que, para siempre, / de España arrojados fuimo» | Bien o mal | neither | good | good | he says that they were thrown out of Spain for ever |
| «los moriscos desdichados» | Bien o mal | neither | good | neither | it is pity alone, and blames nobody |
| «los moros labradores» | Bien o mal | neither | good | neither | the words only name them |
| «la sangre que tuviste un día, / ¡contigo, en los altares, casaría / el señor de Torr» | Bien o mal | neither | good | good | she finds her worthy of the lord, and blames only the regard for blood |
| «Conde soi, y ella Gitana; / mas qué importa que lo sea» | Bien o mal | neither | good | good | he says that it does not matter |
| «sobornar á aqueste Negro» | Bien o mal | neither | bad | bad | he takes it for granted that he can be bought |
| «á librar / á Antonillo apriesa vamo» | Bien o mal | neither | good | neither | he asks for help for himself, and nobody wrongs him in these words |
| «me he hecho / negra, por guardar su honor» | Bien o mal | neither | good | neither | she tells what she has done |
| «yo quien se dió / á la esclavitud gustoso» | Bien o mal | neither | good | good | he denies that anybody made him a slave |
| «borron que con estudio / la Naturaleza vária, / del tintero de la noche / echó en el p» | Bien o mal | neither | good | good | he turns the blot into something that nature made with care |
| «aquel carbon, / oyga su oído inhumano» | Bien o mal | bad | mixed | mixed | he calls him inhuman, and trusts that he can be set alight |
| «mi color te lo diga, / que ya otra seña no tengo / de lo que fuí, y esta guardo / para» | Bien o mal | neither | bad | neither | he tells of the contempt and accepts it as penance |
| «Yo te he criado; / por mi astucia, Raquel, y mi doctrina» | Bien o mal | neither | good | good | he boasts of what he has done for her |
| «¿Asi remedias / la ruína y eversion del Pueblo Hebreo? / ¿Asi Raquel redimes las mis» | Bien o mal | neither | good | good | he asks that his people be saved |
| «ustè obisparà, señora, / esta semana, y el Jueves / saliò con una coroza» | Bien o mal | neither | good | neither | it is a joke in which the fortune comes true |
| «si de la Quiromancia / verdades el arte informan» | Bien o mal | good | neither | neither | she says it with an "if" |

## Las ideas de los rasgos

187 ideas, puestas por un solo lector. En `against` van los rasgos que dicen lo contrario de la idea.

**33 rasgos se quedan sin idea:**

| Palabras | Rasgo | Ficha |
| --- | --- | --- |
| «soberbia» | son soberbios | `expulsion-moriscos-velilla-p02` |
| «Vencida» | son un pueblo vencido | `expulsion-moriscos-velilla-p03` |
| «vestir á la usanza española» | visten como los españoles | `expulsion-moriscos-velilla-p16` |
| «esposas cristianas» | se casan con cristianas | `expulsion-moriscos-velilla-p20` |
| «NUESTROS» | son de los nuestros | `la-morisca-marquina-p01` |
| «humilde» | es de condición baja | `gitanilla-madrid-comedia-p01` |
| «pidiente» | pide dinero | `gitanilla-madrid-comedia-p03` |
| «Humilde» | es de nacimiento bajo | `gitanilla-madrid-comedia-p05` |
| «tan quieta» | viven tranquilos | `gitanilla-madrid-comedia-p17` |
| «huye de aqui la embidia» | no se tienen envidia | `gitanilla-madrid-comedia-p22` |
| «la paz habita» | viven en paz | `gitanilla-madrid-comedia-p22` |
| «baxa esfera» | es de condición baja | `gitanilla-madrid-romance-p03` |
| «Madre / fingida» | crió a una niña que no era suya | `gitanilla-madrid-romance-p12` |
| «gracejo» | tiene gracia al hablar | `villancicos-valladolid-1748-p01` |
| «mis caricias» | es cariñosa | `villancicos-valladolid-1748-p05` |
| «mosca en leche» | es negro entre blancos | `negro-valiente-segunda-p19` |
| «humildes sugetos» | son de condición baja | `negro-valiente-segunda-p36` |
| «baxeza» | es de condición baja | `negro-valiente-segunda-p38` |
| «Rey» | es rey | `negro-prodigioso-p30` |
| «Estrañeza» | es extraño | `negro-prodigioso-p32` |
| «humilde» | es humilde | `negro-prodigioso-p36` |
| «humilde» | es humilde | `negro-prodigioso-p41` |
| «capricho» | manda por capricho | `raquel-huerta-p04` |
| «los honores» | reciben los cargos de los nobles | `raquel-huerta-p08` |
| «altiva» | es altiva | `raquel-huerta-p21` |
| «arrogancia» | es arrogante | `raquel-huerta-p21` |
| «humilde» | es de origen humilde | `raquel-huerta-p24` |
| «conserve yo mi vida» | mira por su vida antes que por nadie | `raquel-huerta-p36` |
| «sobervia» | fue soberbia | `raquel-huerta-p39` |
| «cuenta con el dinero» | miran por el dinero | `urdimalas-ingenio-p04` |
| «ustè obisparà» | adivinan a medias | `urdimalas-ingenio-p08` |
| «desatinos» | dicen tonterías | `urdimalas-ingenio-p10` |
| «caras de rosa» | dicen piropos | `urdimalas-ingenio-p11` |
