# La vida de Lazarillo de Tormes, leída entera

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **De dónde salen las palabras:** de las imágenes de dos ediciones, 1573 y 1884. Después se compararon con el texto por máquina.
- **Qué hay:** las fichas de la obra en `works.json`, y cada pasaje desmontado en `sayings.json`: quién habla dentro de quién, qué dice, y si lo afirma, lo niega, lo pregunta o lo prohíbe ([docs/SAYINGS.es.md](../../docs/SAYINGS.es.md))
- **Confianza:** 97 en las palabras; 95 en quién habla y de quién; 80 en los resúmenes y en las lecturas

Es la primera obra que se lee entera y se desmonta en la misma lectura en que se registra, como pidió Óscar el 28 de diciembre de 2026. **Nadie de aquí es una persona de la base** ([docs/WORKS.es.md](../../docs/WORKS.es.md)).

## Lo que cuenta

Un pregonero de Toledo escribe su vida a alguien a quien llama «Vuestra Merced». Pasan por ella un molinero preso por robar, una lavandera viuda, un hombre negro y esclavo, un niño negro que se asusta de su padre, un ciego que vive de rezar, un hidalgo que come de limosna, los pobres de fuera, azotados por las calles, y unas hilanderas que reparten lo poco que tienen.

## Avisos

- **La edición de 1573 está corregida con licencia de la Inquisición.** Su título es «Lazarillo de Tormes castigado». El aviso al lector (f. 374r) dice que el libro «estaua prohibido en estos reynos», que «se leya, y imprimia de ordinario fuera dellos», y que «con licencia del consejo de la santa inquisicion, y de su Magestad, se emendo de algunas cosas porque se hauia prohibido, y se le quito toda la segunda parte».
- **Al quitar una frase, esa edición quitó la esclavitud.** Falta «No nos maravillemos de un clérigo, ni de un fraile […] cuando á un pobre esclavo el amor le animaba á esto». Es el único lugar de la obra que dice que Zaide es esclavo. En la de 1573 es solo «moreno» y «negro». Que se quitó por lo que dice de clérigos y frailes es una lectura nuestra. La frase se ha tomado de la edición de 1884, con otra ortografía.
- **También faltan en 1573** los capítulos del fraile de la Merced y del buldero, y cambian frases sueltas: «alumbrado no sé por quien» (f. 391r) donde las otras dicen «alumbrado por el Espíritu Santo», y el juramento del final (f. 417v) sin «sobre la hostia consagrada».
- **El nombre Zaide no prueba nada.** La obra no dice de dónde viene ni qué fe tiene.
- **La edición de 1884 pone la novela a nombre de Diego Hurtado de Mendoza.** Aquí queda como anónima: la de 1573 no da autor.
- **La edición de 1922 añade entre corchetes trozos que solo trae la impresión de Alcalá.** De ellos no se copia nada en las fichas. Están resumidos más abajo.

## Cómo define a cada grupo

- **A los negros, por el color, y lo desarma.** Lázaro teme a Zaide «viendo el color y mal gesto que tenia». Le toma cariño porque trae pan. El niño huye de su padre porque no es blanco, sin saber que él tampoco lo es. De ahí saca Lázaro una regla para todos: «quantos deue d'auer enel mundo, que huyen de otros, porque no se veen a si mismos».
- **Al esclavo, por lo que lo mueve.** Roba por amor, y se le pone por delante de clérigos y frailes, que roban a los pobres.
- **Al ciego, por el oficio.** Es «vn aguila» en lo suyo, y también avaro y cruel. La ceguera solo da pie a dos burlas (ff. 382v y 387v) y a un juego de palabras: «siendo ciego me alumbrô».
- **Al que pide, por el cuerpo.** Mientras tiene la herida abierta le dan limosna. En cuanto sana es «bellaco» y «gallofero» (f. 398v). El escudero dice que pedir es de «hombre de bien», y a la vez que nadie sepa que vive con quien pide (f. 405v).
- **A los pobres de fuera, por no ser de la ciudad.** «Todos los pobres estrangeros» deben irse, y al que quede se le azota (f. 408r). La razón que se da es un año sin pan.
- **A las mujeres del río, sin nombrarlas.** «De las que en aquel lugar no hazen fálta». Y pone el origen de la costumbre en los hidalgos.
- **A los condenados, con el evangelio.** Su padre, preso por robar, «padecio persecucion por justicia». Al final Lázaro acompaña a «los que padecen persecuciones por justicia» y grita sus delitos.

## Quién habla

- Zaide dice cuatro palabras en toda la obra: «o hide puta ruyn», riendo, a su hijo.
- El niño dice dos: «mama coco».
- Los pobres azotados no dicen nada.
- La orden del ayuntamiento no se cita: la cuenta Lázaro.
- Todo está dentro de la voz de Lázaro, y a él lo inventó alguien que no firma. Que hable un pobre no quiere decir que lo escribiera un pobre.

## Lo que juzgaron dos lectores

El segundo lector, en el hilo del análisis del discurso, leyó las mismas fichas sin ver las respuestas del primero. Los dos son el mismo modelo de IA, así que coincidir prueba poco.

| Qué se juzga | Coinciden | De |
| --- | --- | --- |
| Sexo | 22 | 22 |
| Rango | 20 | 22 |
| De qué vive | 20 | 22 |
| Si cambia, y cómo acaba | 22 | 22 |
| Cómo lo trata la obra | 13 | 16 |
| Qué poder tiene quien habla sobre aquellos de quienes habla | 50 | 53 |
| Si las palabras hablan a favor o en contra | 46 | 53 |

Las diferencias se resolvieron con las reglas y no por quién leyó primero. En `sayings.json` quedan las dos lecturas y la razón. Se siguió la segunda en cinco: el trato a la mujer de Lázaro (no se puede decir), «padecio persecucion por justicia» (no se puede decir si defiende o se burla), «la triste se esforçô» (a favor), y dos sobre el poder de quien habla.

En rango y modo de vida se mantuvo la primera en las tres personas en que diferían: el hermano pequeño tiene el rango de su casa, porque el texto da el de su madre; de la vieja que ensalmaba no se dice de qué vive; y el escudero vive de limosna, aunque sea otro quien la pide.

Además, el segundo lector desmontó desde cero dos textos de siete, sacados a suerte. En «esclavo» salieron las mismas afirmaciones. En «padre-y-madre» vio dos cosas que faltaban y se han añadido: que confesar es también decir, y que «sangrias» encierra la acusación de robar. Lo que le faltaba a él, las razones que unen unas frases con otras, ya estaba.

## Rango y modo de vida

| Quién | Rango | De qué vive | Al final |
| --- | --- | --- | --- |
| Lázaro | del común | sirve | oficio del rey: pregonero |
| Zaide | esclavo | cuida caballos | |
| El hermano pequeño | del común, como la casa de su madre | lo mantienen | |
| Antona Pérez | del común | guisa, lava, sirve en un mesón | |
| Tomé González | del común | molinero | acemilero desterrado |
| El ciego | del común | limosna por rezar | |
| El clérigo de Maqueda | clero | iglesia | |
| El calderero | del común | oficio | |
| La vieja que ensalmaba | no se dice | no se dice | |
| El escudero | hidalgo | de lo que Lázaro pide | |
| Las mujeres rebozadas | no se dice | no se dice; se insinúa | |
| Los pobres de fuera | del común | limosna | |
| Las hilanderas | del común | hilan algodón y hacen bonetes | |
| La mujer de Lázaro | del común | sirve al arcipreste | |
| El arcipreste | clero | iglesia | |

## Las fichas de las bibliotecas, copiadas

**1573, con las palabras de este lote** (abierta el 28 de diciembre de 2026)

- identifier: propaladiadebart00torr
- title: Propaladia de Bartolome de Torres Naharro, y Lazarillo de Tormes : todo cor. y emendado, por mandado del consejo de la santa, y general inquisicion
- creator: Torres Naharro, Bartolome de, active 1517
- date: 1573
- publisher: Madrid : P. Cosin
- description: 1 preliminary leaf, [22] pages, 417 leaves [i.e. 834] pages ; 15 cm; Mutilated t.p; The Lazarillo de Tormes has special t.p; Cataloged 201905
- language: spa
- contributor: Boston Public Library
- sponsor: Associates of the Boston Public Library
- call_number: BRLL
- collection: bplscticknor; bostonpubliclibrary; americana
- imagecount: 876
- ppi: 300
- identifier-ark: ark:/13960/t6j180z86
- publicdate: 2019-09-18 17:50:12

Portada de esta parte (f. 373r, imagen 783): «LAZARILLO DE TORMES Castigado. IMPRESSO CON LICENcia, del Consejo de la santa Inquisicion, Y con preuilegio de su Magestad, para los reynos de Castilla y Aragon». El privilegio empieza en la imagen 784, el aviso al lector está en la 785 y el prólogo acaba en la 788. El texto va del f. 376r (imagen 789) al f. 417v (872). El recto del folio *n* es la imagen 2*n* + 37.

**1884, solo para la frase del esclavo** (abierta el mismo día)

- identifier: ellazarillodetor00toro
- title: El Lazarillo de Tormes
- creator: Toro y Gómez, Miguel de
- date: 1884
- publisher: Paris, Garnier
- description: Formerly attributed to Hurtado de Mendoza; 26
- language: spa
- contributor: Robarts - University of Toronto
- sponsor: University of Toronto
- call_number: AES-8386
- collection: robarts; toronto; university_of_toronto
- imagecount: 510
- ppi: 650
- identifier-ark: ark:/13960/t0tq86x7g
- publicdate: 2013-11-13 16:35:58

**1922, leída entera por el texto de máquina** (abierta el mismo día; prólogo y notas de H. J. Chaytor, de los que no se copia nada)

- identifier: 30081001736937
- title: La vida de Lazarillo de Tormes
- date: 1922
- publisher: The University press;
- language: spa
- contributor: Chaytor, H. J. (Henry John), 1871-1954
- collection: vanderbilt-university
- imagecount: 104
- identifier-ark: ark:/13960/s29qgg0nvwp
- publicdate: 2026-07-03 00:47:47

## El texto, por partes

- **Prólogo (ff. 375-375v, imágenes 787 y 788).** Escribe porque «vuessa merced» le pide que le cuente «el caso». Quiere que consideren «los que heredaron nobles estados, quan poco se les deue: pues fortuna fue con ellos parcial».
- **El origen (ff. 376r-378r).** Padres, Tomé González y Antona Pérez, de Tejares. Nace en el molino, dentro del río Tormes, y de ahí el nombre. A los ocho años prenden a su padre. La madre se muda a Salamanca. Zaide trae «pan: pedaços de carne, y el inuierno leños». Roba cebada, salvados, leña, almohazas, mandiles, mantas y sábanas de los caballos, y si no puede otra cosa, las herraduras. Lázaro vende algunas a un herrero por orden de su madre, y lo confiesa con amenazas. A ella le dan «el acostumbrado centenario», palabra que la obra no explica. Sirve en el mesón de la Solana.
- **El ciego (ff. 378r-387v).** El toro de piedra del puente de Salamanca. Le enseña «gerigonça», la jerga. Oraciones para mujeres que no parían, para las que estaban de parto, para las mal casadas; pronósticos a las preñadas; remedios de muelas, desmayos y mal de madre. Lleva el pan en un fardel con candado. Lázaro cambia blancas por medias blancas, que guarda en la boca. El vino: la paja, el agujero con cera, el jarrazo. Las uvas de Almorox: «en que comía yo dos a dos y callabas» (letra de 1922). La longaniza cambiada por un nabo en Escalona: el ciego le mete la nariz en la boca. Todos se ríen cuando lo cuenta. El poste.
- **El clérigo (ff. 388r-398v).** Maqueda. Una cebolla cada cuatro días, el caldo de «cinco blancas de carne». Lázaro desea que muera gente para comer en los entierros: mueren veinte en seis meses. El calderero, la llave, los ratones, la culebra, el garrotazo, tres días sin sentido.
- **El escudero (ff. 398v-414v).** Toledo. La casa vacía, la espada, el palillo de dientes sin haber comido. Las mujeres del río. La uña de vaca. La bolsa vacía. La expulsión de los pobres. El entierro que Lázaro cree que va a su casa. El escudero dejó su tierra por no quitarse primero el bonete ante un vecino caballero, y dice que sabría lisonjear a un señor. Huye debiendo doce o trece reales. El alguacil, el escribano, las vecinas.
- **Los últimos amos (ff. 415r-416r).** Un maestro que pinta panderos. Un capellán que le da un asno y cuatro cántaros: treinta maravedís al día para el amo, y lo demás para él. En cuatro años compra ropa vieja y una espada. Un alguacil, al que apedrean unos retraídos.
- **El pregonero (ff. 416r-417v).** Vinos, almonedas, cosas perdidas y condenados. La criada del arcipreste, los rumores, el trato entre los tres. «Esto fue el mismo año que nuestro victorioso Emperador en esta insigne ciudad de Toledo entrô, y tuuo en ella cortes».
- **Lo que solo está en las ediciones de 1884 y 1922:** el fraile de la Merced, gran andador, al que las «mujercillas» llaman pariente; y el buldero, que finge con el alguacil un castigo del cielo para vender bulas.
- **Lo que la de 1922 trae entre corchetes, de Alcalá:** el ciego anuncia a Lázaro la soga y los cuernos; reza sobre todo por mesoneras, bodegoneras, turroneras «y rameras, y así por semejantes mujercillas»; el buldero pide para rescatar cautivos cristianos «que estan en tierra de Moros»; y Lázaro ayuda a ahorcar a un ladrón en Toledo.

## Lo que no tiene campo todavía

- **Una edición que quita palabras de otra.** Aquí quitó la condición de esclavo de un personaje. Se cuenta en la nota de la edición y en una nota de `sayings.json`.
- **Lo que come cada uno**, que en esta obra dice quién manda.
- **El dinero:** blancas, medias blancas, maravedís, el real del escudero, los treinta maravedís del aguador, los doce o trece reales de deuda.
- **El parecido entre dos frases lejanas:** la madre se arrima «a los buenos» (f. 376v), y Lázaro también, al final (f. 416v). El padre y los condenados «padecen persecución por justicia» (ff. 376v y 416r).
- **La jerga** que el ciego enseña a Lázaro, «gerigonça» (f. 379r).
- **La risa de los que miran** cuando a Lázaro le pegan (ff. 382v y 385v).

## Lo que no se ha visto

- Las tres impresiones de 1554.
- En imagen, los ff. 383v-385r, 388v-389v, 391v-397r, 399v-403r y 409v-413r de la de 1573. Lo que se cuenta de ellos sale del texto de 1922.
- Quién dio la sentencia contra Zaide: la obra no lo dice.
- Si Toledo dio de verdad una orden así.
- Que «las vezinas» que lo defienden sean las mismas hilanderas. Se han unido porque viven al lado y le dan de comer.
- El texto entero no se copia. Es libre y está en los tres enlaces.

## Las palabras copiadas

Entre paréntesis, las letras que en la imagen van abreviadas con una tilde.

### 1573, `laz-1573`

**`lz-padre`**, f. 376r-376v, imagen 789

```
achacaron a mi padre ciertas sangrias mal hechas en los costales de los que alli a moler venian. Porlo qual fue preso y confessô, y no nego, y padecio persecucion por justicia. Espéro en Dios, que está en la gloria pues el euangelio los lláma bienauenturados. En éste tiempo se hizo cierta armada contra Moros, entre los quales fue mi padre, que a la sazon estaua desterrado por el desastre ya dicho, con cargo de azemilero de vn cauallero que alla fue, y con su señor como leal criado fenecio su vida.
```

**`lz-madre`**, f. 376v, imagen 790

```
Mi biuda madre como sin marido, y sin abrigo se viesse, determinô arrimarse a los buenos por ser vno d'ellos, y vinose a biuir a la ciudad, y alquilô vna casilla, y metiose a guisar de comer a ciertos estudiantes, y lauaua la ropa a ciertos moços de cauallos del Comendador de la Madalena. Demanera que frequentando las cauallerizas, ella y vn hombre moreno de aquellos q(ue) las bestias curauan vinieron en conocimiento.
```

**`lz-miedo`**, f. 377r, imagen 791

```
Yo al principio de su entrada pesauame con el, y auiale miedo, viendo el color y mal gesto que tenia: mas desque vi que co(n) su venida mejoraua el comer, fuyle queriendo bie(n) porque siempre traya pan: pedaços de carne, y el inuierno leños a que nos calentauamos. Demanera, que continuando la possada, y conuersacion: mi madre vino a darme d(e)l vn negrito muy bonito: el qual yo brincaua, y ayudaua a acallar.
```

**`lz-coco`**, f. 377r, imagen 791

```
Y acuerdome, qu'estando el negro de mi padrastro, trebejando con el moçuelo: como el niño via a mi madre y a mi blancos, y a el no, huya del con miedo para mi madre, y señalando con el dedo, dezia, mama coco. Y el respo(n)dio rie(n)do, o hide puta ruyn. Yo au(n)que bien mochacho notê aq(ue)lla palabra de mi hermanico: y dixe éntre mi: quantos deue d'auer enel mundo, que huye(n) de otros, porque no se vee(n) a si mismos.
```

**`lz-hurtos`**, f. 377r-377v, imagen 791

```
Quiso nuestra fortuna que la conuersacion del Zayde, que assi se llamaua, llego a oydos del mayordomo, y hecha pesquisa, hallóse que la mitad por medio de la ceuada que para las bestias le dauan hurtaua: y saluados, leña, almohaças, ma(n)diles: y las mantas, y sauanas de los cauallos hazia perdidas, y qua(n)do otra cosa no podia, las bestias desherraua, y con todo esto acudia a mi madre para criar a mi hermanico, y prouosele quanto digo, y aun mas,
```

**`lz-pena`**, f. 377v, imagen 792

```
Al triste de mi padrastro açotaron, y pringaro(n), y a mi madre pusiero(n) pena por justicia sobre el acostu(m)brado ce(n)tenario, qu'en casa d(e)l sobredicho come(n)dador no entrasse, ni al lastimado Zayde en la suya acogiesse. Por no echar la soga tras el caldero, la triste se esforçô y cu(m)plio la sentencia, y por euitar peligro, y quitarse de malas le(n)guas se fue a seruir a los q(ue) al presente biuia(n) enel meson d(e) la solana: y alli padecie(n)do mil importunidades se acabô de criar mi hermanico,
```

**`lz-entrega`**, f. 378r, imagen 793

```
Eneste tiempo vino a possar al meson vn ciego, el qual parecie(n)dole, que yo seria para adestralle, me pidio a mi madre, y ella m'encomendo a el, dizie(n)dole como era hijo d(e) vn bue(n) ho(m)bre: el qual por ensalçar la fê, hauia muerto en la de los Gelues, y q(ue) ella co(n)fiaua en Dios, no saldria peor ho(m)bre q(ue) mi padre, y q(ue) le rogaua, me tratasse bien, y mirasse por mi: pues era huerfano. El respondio q(ue) assi lo haria, y q(ue) me recebia, no por moço, sino por hijo.
```

**`lz-toro`**, f. 378v, imagen 794

```
y como sintio, que tenia la cabeça par de la piedra: affirmô rezio la mano, y diome vna gra(n) calabaçada enel diablo del Toro: que mas de tres dias me turô el dolor d(e) la cornada: y dixome: necio, aprénde: qu'el moço del ciego vn punto ha de saber mas que el diablo: y rio mucho de la burla.
```

**`lz-alumbro`**, f. 379r, imagen 795

```
y fue assi, que despues de Dios, éste me dio la vida, y siendo ciego me alumbrô, y adestrô en la carrera de biuir. Huelgo de contar a vuessa merced éstas niñerias, para mostrar quanta virtud sea saber los hombres subir siendo baxos: y dexarse baxar siendo altos, quanto vicio. Pues torna(n)do al bueno de mi ciego: y contando sus cosas: vuessa merced sepa, que desde que Dios crio el mundo: ninguno formô mas astuto, ni sagaz, en su officio era vn aguila: ciento y tantas oraciones sabia de coro,
```

**`lz-ganancia`**, f. 379v, imagen 796

```
Con esto andauase todo el mundo tras el, especialme(n)te mugeres, que qua(n)to les dezia creyan, d'estas sacaua el grandes prouechos, con las artes q(ue) digo, y ganaua mas en vn mes, que cien ciegos en vn año. Mas tambien quiero que sepa vuessa merced, que con todo lo que adquiria, y tenia, jamas, tan auariento, ni mezquino hombre no vi, tanto que me mataua a mi de hambre,
```

**`lz-jarro`**, f. 382r, imagen 801

```
Desde aquella hora, quise mal al mal ciego, y au(n)que me queria y regalaua, y me curaua, bien vi, que se auia holgado del cruel castigo.
```

**`lz-caminos`**, f. 382v, imagen 802

```
Y en esto, yo sie(m)pre le lleuaua por los peores caminos, y adrede por le hazer mal y daño, si auia piedras, por ellas, si lodo, por lo mas alto, que aunq(ue) yo no yua por lo mas enxuto, me holgaua de q(ue)brarme a mi vn ojo, por q(ue)brar dos, al que ninguno tenia.
```

**`lz-pesar`**, f. 386v, imagen 810

```
Mas el pronostico del ciego no salio me(n)tiroso, que despues aca muchas vezes me acuerdo d'aquel ho(m)bre: que sin duda, deuia tener espiritu de profecia, y me pesa de los sinsabores que le hize, aunque bien se lo pague,
```

**`lz-poste`**, f. 387v, imagen 812

```
Aun apenas lo hauia acabado de dezir, quando se abalança el pobre ciego, como cabron, y de toda su fuerça arreméte, tomando vn pásso atras de corrida, para hazer mayor salto, y da co(n) la cabeça enel poste, que sono tan rezio como si diera con vna gran calabaça, y cayô luego para atras medio muerto, y hendida la cabeça. Como, olistes la lo(n)ganiza, y no el poste? ole, ole, le dixe yo: y déxole en poder de mucha ge(n)te q(ue) lo hauia ydo a socorrer,
```

**`lz-calderero`**, f. 391r, imagen 819

```
vn dia qu'el cuytado, ruyn y lazerado de mi amo auia ydo fuera del lugar, llegose a cáso a mi puerta vn calderero, el qual yo creo que fue angel embiado a mi porla mano d(e) Dios en aquel habito, preguntome si tenia algo que adobar,
```

**`lz-ensalma`**, f. 398r, imagen 833

```
A ésta hora entrô vna vieja que ensalmaua y los vezinos, y comiençanme a quitar trapos de la cabeça y curar el garrotazo,
```

**`lz-despido`**, f. 398r-398v, imagen 833

```
Lazaro, de oy mas eres tuyo, y no mio, búsca amo, y vete con Dios, que yo no quiero en mi co(m)pañia tan dilige(n)te seruidor, no es possible sino que ayas sido moço de ciego, y santiguandose de mi, como si yo estuuiera endemoniado, se torna a meter en casa, y cierra su puerta.
```

**`lz-gallofero`**, f. 398v, imagen 834

```
y mie(n)tras estaua malo, sie(m)pre me dauan alguna limosna, mas despues que estuue sáno, todos me dezian. Tu bellaco, gallofero eres, busca, busca vn ámo a quie(n) siruas. Y ado(n)de se hallarâ esse? dezia yo entre mi, si Dios agora de nueuo (como crio el mu(n)do) no le criasse. Andando assi discurriendo de puerta en puerta con harto poco remedio (porque ya la caridad se subio al cielo) topóme Dios con vn escudero que yua por la calle,
```

**`lz-rebozadas`**, f. 404r-404v, imagen 845

```
donde en vna huerta vi a mi ámo en gran requesta con dos reboçadas mugeres, al parecer de las que en aquel lugar no hazen fálta: antes muchas tienen por estylo de yrse a las mañanicas del verano a refrescar y almorzar sin lleuar quê, por aquellas frescas riberas, con confiança que no ha de faltar quien se lo dê, segun las tienen puestas en ésta costumbre aquellos Hidalgos del lugar. Y como digo el estaua entre ellas hecho vn Macias, diziendoles mas dulçuras que Ouidio escriuio. Pero como sintieron d'el que estaua bien enternecido, no se les hizo de verguença pedirle d'almorzar con el acostumbrado págo.
```

**`lz-oficio`**, f. 405r, imagen 847

```
mas como yo éste officio le vuiesse mamado en la leche, quiero dezir que co(n) el gra(n) maestro el ciego lo apre(n)di, tan suficiente dicipulo sali, que aunque en este pueblo no hauia caridad, ni el año fuesse muy abundante, tan buena maña me di, que antes que el relox diesse las quatro, ya yo tenia otras tantas libras de pan ensiladas enel cuerpo, y mas de otras dos en las mangas y senos.
```

**`lz-honra`**, f. 405v, imagen 848

```
Mas tu hazes como hombre de bien en esso, q(ue) mas vale pedillo por Dios que no hurtallo. Y assi el me ayúde como ello me parece bien, y solamente te encomiendo, no sepan q(ue) biues comigo, por lo que tóca a mi honrra,
```

**`lz-pobre`**, f. 407v, imagen 852

```
Este (dezia yo) es pobre, y nadie dà lo que no tiene, mas el auariento ciego, y el malauenturado mezquino clerigo, que con darselo Dios a ambos, al vno de máno besada, y al otro de lengua suelta, me matauan de hambre, aquellos es jústo desamar, y aqueste es de auer manzilla.
```

**`lz-expulsion`**, f. 408r, imagen 853

```
Y fue, como el año en ésta tierra fuesse esteril de pa(n), acordaro(n) en el ayu(n)tamie(n)to, que todos los pobres estrangeros se fuessen de la ciudad, con pregon, que el que de alli adelante topassen, fuesse punido con açotes. Y assi essecutando la ley, desde a quatro dias que el pregon se dio, vi lleuar vna procession de pobres açotando por las quatro calles. Lo qual me puso tan gran espánto, que nunca osê desmandarme a demandar.
```

**`lz-hilanderas`**, f. 408r, imagen 853

```
A mi dieronme la vida vnas mugercillas hilanderas de algodon que hazian bonetes, y biuian par de nosotros, con las quales yo tuue vezindad y conocimiento, que de la lazeria que les trayan me dauan alguna cosilla, con la qual muy passado me passaua,
```

**`lz-inocente`**, f. 414r, imagen 865

```
Las vezinas q(ue) estauan presentes, dixeron. Señores éste es vn niño inocente, y ha pocos dias q(ue) estâ co(n) esse escudero, y no sabe del mas q(ue) vuessas mercedes, sino quanto el pecadorcico se lléga aqui a nuestra casa, y le damos de comer lo q(ue) podemos por amor de Dios, y a las noches se yua a dormir co(n) el. Vista mi inoce(n)cia, dexaro(n)me, da(n)dome por libre
```

**`lz-pregonero`**, f. 415v-416r, imagen 868

```
y es q(ue) te(n)go cargo d(e) pregonar los vinos q(ue) en ésta ciudad se venden, y en almonedas y cosas perdidas, aco(m)pañar los q(ue) padecen persecuciones por justicia, y declarar a bozes sus delitos, pregonero habla(n)do en bue(n) romance.
```

**`lz-rumor`**, f. 416v-417r, imagen 870

```
verdad es, que algunos de mis amigos me han dicho algo desso, y aun por mas de tres vezes me han certificado, que antes que comigo casasse hauia parido tres vezes, hablando con reuerencia de vuessa merced, porque está ella delante,
```

### 1884, `laz-1884`

**`lz-esclavo`**, p. 12-13, imagen 22

```
No nos maravillemos de un clérigo, ni de un fraile, porque el uno hurta de los pobres, y el otro de casa para sus devotas, y para ayuda de otro tanto, cuando á un pobre esclavo el amor le animaba á esto;
```

La parte de abajo de la imagen 868 y la de arriba de la 869 están manchadas. Lo que no se ve en `lz-pregonero` («den, y en almonedas») se completó con la edición de 1922.

## Pistas

- **Las tres impresiones de 1554 (Burgos, Amberes y Alcalá).** Son las más antiguas que se conocen según la edición de 1922, y llevan la frase sobre el «pobre esclavo». Hay que buscar sus imágenes para poner esa frase con la letra de 1554. Visto en: Introducción de H. J. Chaytor, 1922, https://archive.org/details/30081001736937.
- **Segunda parte de Lazarillo de Tormes, de Juan de Luna.** Tiene un episodio con gitanos que dicen que entre ellos hay clérigos, frailes, monjas y ladrones. Visto en: El mismo tomo de 1884, texto por máquina, hacia la p. 113.
- **El donado hablador (Alonso, mozo de muchos amos).** Según el texto por máquina lleva un mulato esclavo y la carta de un esclavo huido a Argel. Visto en: El mismo tomo de 1884.
- **Acuerdos del ayuntamiento de Toledo contra los pobres de fuera, antes de 1554.** La novela cuenta uno con pregón y azotes. Si se conserva alguno, se podría poner al lado. Visto en: Lazarillo, f. 408r.
