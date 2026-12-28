# Poema del Cid, leído entero

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **De dónde salen las palabras:** de las imágenes de la edición de Ramón Menéndez Pidal, Madrid, 1898, que reproduce letra por letra el único manuscrito. Del manuscrito no se ha visto ninguna imagen.
- **Qué hay:** las fichas de la obra en `works.json`, y cada pasaje desmontado en `sayings.json`: quién habla dentro de quién, qué dice, y si lo afirma, lo niega, lo pregunta o lo prohíbe ([docs/SAYINGS.es.md](../../docs/SAYINGS.es.md))
- **Confianza:** 96 en las palabras; 95 en quién habla y de quién; 80 en los resúmenes y en las lecturas

El poema se leyó entero, los 3.735 versos, y se desmontó en la misma lectura. **Nadie de aquí es una persona de la base** ([docs/WORKS.es.md](../../docs/WORKS.es.md)), aunque el poema cuente lo suyo como cosa que pasó. Solo se anota lo que cada uno hace en el poema.

## Lo que cuenta

El rey echa de Castilla al Cid y prohíbe darle casa. Para mantener a los suyos, él saca dinero a Rachel y Vidas con dos arcas de arena, y después vive de la guerra contra los moros. Gana Valencia cuando la ciudad se muere de hambre. Un moro de Molina, Abengalvón, es su mejor amigo fuera de casa. Los nobles de Carrión, en cambio, traman matar a ese moro por su dinero, y azotan y abandonan a las hijas del Cid.

## Avisos

- **El poema no llama judíos a Rachel y Vidas.** Ni en los versos 78-200 ni en los 1431-1438. Se suele leer así por los nombres y por el oficio, y ninguna de las dos cosas basta en esta base. Por eso no llevan grupo, y se deja como pregunta abierta.
- **Rachel lleva «don»** («Ya don Rachel z Vidas», vv. 155 y 189), y por eso va como hombre. De Vidas el poema no dice nada que lo aclare.
- **A Rachel y Vidas no les pagan, que se sepa.** Minaya promete verlo con el Cid (v. 1435) y no se vuelve a hablar de ello.
- **«Moros y cristianos» quiere decir todo el mundo** (vv. 107, 145, 2498, 3286). Los judíos no entran en la frase.
- **La palabra «iudios» sale una sola vez** (v. 347), en una oración sobre la muerte de Cristo.
- **«Morisca» y «moriscos» no son personas seguras.** La piel morisca (v. 178) es una prenda. En el verso 796 no se sabe si «moriscos» son los caballos o los hombres.
- **«Barragán» y «varraganas» no tienen que ver.** El moro es «buen barragan», valiente (v. 2671). Las hijas del Cid no valían ni para «varraganas», mujeres sin matrimonio (v. 2759).
- **Falta una hoja del manuscrito** en el episodio de Búcar, después del verso 2337 (p. 72). Lo que dijera de él no se sabe.

## Cómo define a cada grupo

- **A los moros enemigos, por la fe y por el lugar.** «Yentes descreydas» (v. 1631), los que llaman a Mafomat (v. 731), los de «alent partes del mar» (v. 1620), donde están las mezquitas (v. 2499). Para la fe, los dos bandos van en el mismo verso y con el mismo verbo.
- **Al moro amigo, por lo que hace.** Abengalvón da más de lo que le piden, paga de lo suyo, es valiente, no engaña y tiene buen seso. Se le llama «el moro» una y otra vez, y nunca descreído.
- **A los moros vencidos, por lo que rinden.** «Los moros z las moras vender non los podremos, que los descabeçemos nada non ganaremos» (vv. 619-620). Viven porque matarlos no da nada, y sirven en sus propias casas.
- **A los moros de Valencia, por su derecho y por su hambre.** El Cid dice que vienen contra él con razón (v. 1105). El narrador se duele de los niños y las mujeres que mueren de hambre (vv. 1178-1179). Ninguna de las dos cosas detiene la guerra.
- **Al desterrado, por una carta.** Nadie puede darle casa ni hablarle, con pena de perder los ojos (vv. 25-28). El pueblo llora por él y se esconde.
- **A Rachel y Vidas, por el dinero.** Están contando lo ganado cuando llega el engaño (v. 101) y dicen que en todo tienen que ganar algo (v. 123).
- **Al ciego, por la fe.** Longinos ve en el momento en que cree (vv. 352-357).
- **A las hijas del Cid, por la sangre.** Los infantes y su pariente dicen que no eran sus iguales ni para barraganas (vv. 2759-2761, 3275-3279). El poema les quita la razón.

## Matar moros por gusto

El obispo don Jerónimo dejó su tierra «por sabor que auia de algun moro matar» (v. 2372). Lo dice después de decir misa, y nadie se extraña. Pero cuando Minaya explica por qué luchan, no habla de la fe: «Si con moros non lidiaremos, no nos daran del pan» (v. 673).

## Lo que juzgaron dos lectores

El segundo lector, en el hilo del análisis del discurso, leyó las mismas fichas sin ver las respuestas del primero. Los dos son el mismo modelo de IA, así que coincidir prueba poco.

| Qué se juzga | Coinciden | De |
| --- | --- | --- |
| Sexo | 25 | 26 |
| Rango | 21 | 26 |
| De qué vive | 22 | 26 |
| Si cambia a lo largo de la obra | 26 | 26 |
| Cómo lo trata la obra | 15 | 23 |
| Qué poder tiene quien habla sobre aquellos de quienes habla | 95 | 98 |
| Si las palabras hablan a favor o en contra | 92 | 98 |

Las diferencias se resolvieron con las reglas y no por quién leyó primero. En `sayings.json` quedan las dos lecturas de los juicios y la razón.

- **Rachel y Vidas, el rango.** El primero lo dejó sin decir. Se siguió al segundo: viven de prestar dinero, y en las reglas eso es gente del común.
- **Rachel y Vidas, cómo los trata el poema.** El segundo puso que mal. Se dejó mezclado: se ríe de ellos, y también los enseña engañados y pidiendo de rodillas lo prestado.
- **El sexo de Vidas.** Los dos lo dejan sin saber, con palabras distintas.
- **El Cid y Martín Antolínez.** El primero puso mezclado por el engaño de las arcas. Se siguió al segundo: el poema no los culpa.
- **Los moros de Valencia.** El segundo no vio juicio. Se dejó mezclado: son enemigos a los que hay que escarmentar, y el narrador se duele de su hambre.
- **Abengalvón.** El segundo lo puso como noble. Se dejó sin decir: el poema dice que tiene Molina y no le da título.
- **«Alos iudios te dexeste prender».** El segundo lo leyó como un hecho. Se dejó en contra: decirlo trae la acusación.
- **«Demos le buen don, ca el no lo ha buscado».** El segundo no vio alabanza. Se dejó a favor: dicen que se lo ha ganado.
- **El moro que entiende la lengua.** El primero lo leyó como alabanza. Se siguió al segundo: el poema solo cuenta que entendió.
- **Tamín.** El primero puso que manda en los otros reyes. Se siguió al segundo: habla de los reyes moros, y él es uno.

Además, el segundo lector desmontó desde cero ocho textos de cuarenta y uno, sacados a suerte. De ahí se añadieron cosas que faltaban: los tres mil moros con armas y la ayuda de los de la frontera, el miedo de las hijas, la alegría del Cid, los doscientos hombres de Abengalvón y su despedida de las dos hermanas, y la pregunta del conde sobre quién las daría como mujeres veladas.


## Rango y modo de vida

| Quién | Rango | De qué vive | Al final |
| --- | --- | --- | --- |
| El Cid | caballero, desterrado | de la guerra | señor de Valencia, perdonado |
| Rachel y Vidas | no se dice | prestan dinero | no se sabe si cobran |
| Abengalvón | manda en Molina | de su señorío | |
| El moro ladino | no se dice | sirve a Abengalvón | |
| Tamín, Yúcef y Búcar | reyes moros | de su reino | Yúcef huye herido y Búcar muere |
| Los moros de Castejón | no se dice | | cien moros y cien moras quedan libres |
| Los moros de Alcocer | no se dice | sirven en sus casas a los del Cid | el Cid se va y lloran |
| Los de Valencia | no se dice | | entregan la ciudad |
| Don Jerónimo | obispo | de la Iglesia | |
| Los infantes de Carrión | condes de nacimiento | de sus tierras | vencidos y deshonrados |
| Doña Elvira y doña Sol | hijas de caballero | en casa de su padre | se casan de nuevo |

## La ficha de la biblioteca digital, copiada (abierta el 28 de diciembre de 2026)

- identifier: poemadelcid00menn
- title: Poema del Cid
- creator: Menéndez Pidal, Ramón, 1869-1968
- date: 1898
- publisher: Madrid, Impr. de los Hijos de José Ducazcal
- description: 26
- language: spa
- contributor: Robarts - University of Toronto
- sponsor: University of Toronto
- call_number: AEM-5961
- collection: robarts; toronto; university_of_toronto
- imagecount: 138
- ppi: 400
- identifier-ark: ark:/13960/t5p85878b
- publicdate: 2011-09-23 18:47:50

Son 138 imágenes, y la imagen lleva el número de la página más doce. El poema ocupa las pp. 1-113. La página anterior al texto dice que el manuscrito era de Alejandro Pidal y Mon, que el editor usó reactivos para leerlo, que lo ayudó Antonio Paz y Melia, y que se escribió «en el siglo xiv, probablemente en 1307».

**Los últimos versos, sobre la copia (vv. 3731-3735), leídos en el texto por máquina:** quien escribió este libro pide el paraíso; «Per abbat le escriuio enel mes de mayo, En era de mill .C.C xL.v. años»; y quien lo ha leído pide vino, y si no hay dinero, prendas. Tras las dos ces hay un espacio donde cabría otra, raspado, y el reactivo no sacó tinta.

## Cómo se copia

La ese larga se escribe «s». El signo de «y» se escribe «z». Se quitan las rayas que la edición deja sobre algunas letras y las llamadas a sus notas. Las palabras se parten y se juntan como en la edición: «Que non me descubrades a moros nin a christianos», «alCampeador», «con tado». Lo que está entre corchetes lo pone el editor.

## El texto, por escenas

1. **Echado de su tierra (pp. 1-3).** El rey manda por carta sellada que nadie dé casa al Cid, con pena de perder los bienes y los ojos. En Burgos lloran por él y se esconden. Se lo dice una niña de nueve años.
2. **Las arcas de arena (pp. 3-4).** El Cid llena de arena dos arcas y manda a Martín Antolínez a empeñarlas a Rachel y Vidas, de noche. Dice que lo hace obligado.
3. **El trato con Rachel y Vidas (pp. 5-7).** Rachel y Vidas piden juramento, ganancia y las arcas antes que el dinero. Entregan seiscientos marcos. Rachel pide al Cid una piel morisca, y Martín Antolínez les saca otros treinta marcos.
4. **La oración de Ximena (pp. 11-13).** Ximena cuenta en su oración la vida de Cristo: los judíos lo prenden, y un ciego le clava la lanza, ve y cree.
5. **Castejón (pp. 15-18).** El Cid toma Castejón y vende su parte del botín a los moros de Hita y Guadalajara. No quiere llevar cautivos. Deja allí a cien moros y cien moras libres, y ellos lo bendicen.
6. **Alcocer (pp. 19-21).** El Cid gana Alcocer con una trampa. No puede vender a los moros y no gana nada con matarlos, así que vivirá en sus casas y se servirá de ellos.
7. **El cerco de Alcocer (pp. 21-26).** Tamín manda contra el Cid a los reyes Fáriz y Galve. Antes de salir a luchar, el Cid echa del castillo a los moros y las moras para que no lo cuenten. Gana, y después los deja volver y les manda dar algo.
8. **La despedida de Alcocer (pp. 27-28).** El Cid vende el castillo a los moros de cerca por tres mil marcos. Los de Alcocer rezan por él y lloran al verlo irse.
9. **En tierra de otros (pp. 35-36).** Los de Valencia van a cercar al Cid. Él reconoce que están en su tierra, que se les comen el pan y que vienen con razón. Aun así, dice que hay que escarmentarlos.
10. **El hambre de Valencia (pp. 37-39).** El Cid corta el pan y las huertas a Valencia tres años seguidos y luego la cerca. Los de dentro ven morir de hambre a sus hijos y mujeres.
11. **El obispo que quiere matar moros (pp. 41, 56, 73-74).** Don Jerónimo viene de oriente por el deseo de verse con moros. Pide ser el primero en la batalla y mata a tantos que no lleva la cuenta.
12. **Rachel y Vidas piden lo suyo (p. 45).** Rachel y Vidas se echan a los pies de Minaya: el Cid los ha arruinado. Perdonan la ganancia si les da lo prestado. Minaya promete hablarle, y no se vuelve a saber de ellos.
13. **Abengalvón acompaña a las mujeres (pp. 46-49).** El Cid pide a su amigo Abengalvón que acompañe a su mujer y a sus hijas. Le piden cien caballeros y lleva doscientos. Las hospeda y lo paga todo de lo suyo.
14. **Yúcef cruza el mar (pp. 51-56).** El rey de Marruecos viene a recobrar lo que llama sus heredades. Los tambores espantan a las mujeres del Cid. Él se alegra: con esa ganancia las casará. Gana la batalla y se reparten los bienes.
15. **Búcar (pp. 72-78).** Búcar cerca Valencia y pierde. El Cid lo sigue hasta el mar y le ofrece amistad. Búcar ve la espada y no se fía. Muere a tres brazas del agua, y el Cid lo llama traidor.
16. **La traición a Abengalvón (pp. 81-83).** Los infantes de Carrión, a los que Abengalvón regala caballos, traman matarlo para quedarse con su riqueza. Un moro que entiende su lengua los oye. Abengalvón se lo dice a la cara y los deja ir por amor al Cid.
17. **Ni para barraganas (pp. 83-85, 99-100).** Los infantes azotan a sus mujeres en el robledo de Corpes y las dejan. Dicen que no debieron tomarlas ni por barraganas. En las cortes, el conde don García y ellos lo repiten como razón.
18. **La cena de vuelta (p. 88).** Cuando las hijas del Cid vuelven heridas, Abengalvón sale a recibirlas y les da una buena cena.
19. **La barba del Cid (pp. 99-100).** Un conde se burla de la barba del Cid. Él contesta que nadie se la tocó nunca, ni hijo de moro ni de cristiana.

## Lo que no tiene campo todavía

- **Los precios:** seiscientos marcos por las arcas y treinta de regalo (vv. 135, 196), tres mil marcos por Alcocer (v. 845), mil marcos la espada Tizón (v. 2426), quinientos diez caballos (v. 796).
- **La ropa y las cosas:** el guadamecí rojo con clavos dorados de las arcas (vv. 87-88), la piel morisca (v. 178), las calzas (v. 190), los cascabeles y cendales de los caballos (vv. 1508-1509), el yelmo con piedras de Búcar (v. 2422), los tambores (vv. 696, 1658, 2345).
- **El saludo:** Abengalvón saluda «enel ombro, ca tal es su husaie» (v. 1519). Rachel, Vidas y otros besan la mano.
- **La piedad con el enemigo:** el narrador la siente, y el Cid reconoce su razón, sin que cambie nada.
- **El paso de una lengua a otra:** el moro «latinado» (v. 2667).
- **Los tributos:** las parias que pagan Alcocer, Teca, Teruel y Zaragoza (vv. 570-571, 941).
- **El desterrado y su precio:** la pena de los ojos a quien le dé casa.

## Lo que se vio y no se copió

La entrada en Burgos por entero (vv. 1-64); la despedida de Cardeña (vv. 235-410); el sueño con el ángel (v. 406); la toma de Castejón (vv. 435-475) y la de Alcocer (vv. 553-610); las batallas; la guerra con el conde de Barcelona (vv. 957-1084); la toma de Murviedro y de Cebolla; los regalos al rey; las bodas; el león (vv. 2278-2310); el robledo de Corpes (vv. 2697-2790); las cortes de Toledo y los duelos. El insulto de Asur González, que manda al Cid a los molinos a cobrar maquilas (vv. 3377-3381), rebaja a un caballero llamándolo molinero. No se le ha puesto grupo.

## Lo que no se ha visto

- El manuscrito, ni en imagen.
- En imagen, solo unas cuarenta y cuatro páginas de las 113. El resto se leyó en el texto por máquina, que confunde la ese larga con la efe.
- Ningún estudio sobre Rachel y Vidas ni sobre Abengalvón.
- El texto entero no se copia. Es libre y está en el enlace.

## Las palabras copiadas

**`ci-echados`**, p. 1, imagen 13

```
«Albricia, Albarffanez, ca echados somos de tierra!»
Myo Çid Ruy Diaz por Burgos en traua,
En su conpaña .Lx. pendones leuaua; exien lo uer mugieres z uarones
Burgeses z burgesas por las finiestras son,
Plorando delos oios, tanto auyen el dolor.
Delas sus bocas todos dizian una Razon:
«Dios, que buen vassalo, si ouiesse buen Señor!»
```

**`ci-carta`**, p. 2, imagen 14

```
Que a myo Çid Ruy Diaz, que nadi nol diessen posada,
E aquel que gela diesse sopiesse uera palabra,
Que perderie los aueres z mas los oios dela cara,
E aun demas los cuerpos z las almas.
Grande duelo auien las yentes christianas;
Asconden se de myo Çid, ca nol osan dezir nada.
```

**`ci-nina`**, p. 2, imagen 14

```
Vna nina de nuef años a oio se paraua:
«Ya Campeador, en buen ora çinxiestes espada!
El Rey lo ha uedado, anoch del etro su carta,
Con grant recabdo z fuerte mientre sellada.
Non uos osariemos abrir nin coger por nada,
Si non perderiemos los aueres z las casas,
E demas los oios delas caras.
Çid, enel nuestro mal uos non ganades nada;
Mas el Criador uos uala con todas sus uertudes santas.»
```

**`ci-arcas`**, p. 4, imagen 16

```
Con uuestro consego bastir quiero dos archas;
Yncamos las darena, ca bien seran pesadas,
Cubiertas de guadalmeçi e bien en claueadas.
Los guadameçis uermeios z los clauos bien dorados.
Por Rachel z Vidas uayades me priuado:
Quando en Burgos me vedaron conpra z el Rey me a ayrado,
Non puedo traer el auer, ca mucho es pesado,
En peñar gelo he por lo que fuere guisado;
De noche lo lieuen, que non lo vean christianos.
Vealo el Criador con todos los sos santos,
Yo mas non puedo z amydos lo fago.»
```

**`ci-aueres`**, p. 4, imagen 16

```
Rachel z Vidas en vno estauan amos,
En cuenta de sus aueres, delos que auien ganados.
Lego Martin Atolinez aguisa demenbrado:
«O sodes, Rachel z Vidas, los myos amigos caros?
En poridad flablar querria con amos.»
Non lo de tardan, todos tres se apartaron.
«Rachel z Vidas, amos me dat las manos,
Que non me descubrades a moros nin a christianos;
Por siempre uos fare Ricos, que non seades menguados.
```

**`ci-parias`**, p. 4, imagen 16

```
El Campeador por las parias fue entrado,
Grandes aueres priso z mucho sobeianos,
Retouo dellos quanto que fue algo;
Por en vino aaquesto por que fue acusado.
Tiene dos arcas lennas de oro esmerado.
```

**`ci-algo`**, p. 5, imagen 17

```
Rachel z Vidas seyen se conseiando:
«Nos huebos auemos en todo de ganar algo.
Bien lo sabemos que el algo gaño,
Quando atierra de moros entro, que grant auer saco;
Non duerme sin sospecha qui auer trae monedado.
Estas archas prendamos las amas,
En logar las metamos que non sean ventadas.
Mas dezid nos del Çid, ¿de que sera pagado,
O que ganançia nos dara por todo aqueste año?»
```

**`ci-mercado`**, p. 5, imagen 17

```
Dixo Rachel z Vidas: «dar gelos de grado.»
«Ya vedes que entra la noch, el Çid es presurado,
Huebos auemos que nos dedes los marchos.»
Dixo Rachel z Vidas: «non se faze assi el mercado,
Si non primero prendiendo z despues dando.»
Dixo Martin Antolinez: «yo desso me pago.
Amos tred alCampeador con tado,
E nos uos aiudaremos, que assi es aguisado.
Por aduzir las archas z meter las en uuestro saluo,
Que non lo sepan moros nin christianos.»
Dixo Rachel z Vidas: «nos desto nos pagamos.
Las archas aduchas, prendet seyes çientos marcos.»
```

**`ci-pleyto`**, p. 6, imagen 18

```
Assi como entraron, al Çid besaron le las manos.
Sonrrisos myo Çid, estaualos fablando:
«Ya don Rachel z Vidas, auedes me olbidado!
Ya me exco de tierra, ca del Rey so ayrado.
Alo quem semeia, de lo mio auredes algo;
Mientra que vivades non seredes menguados.»
Don Rachel z Vidas a myo Çid besaron le las manos.
Martin Antolinez el pleyto a parado,
Que sobre aquelas archas dar le yen .v.j. çientos marcos,
E bien gelas guardarien fasta cabo del año;
Ca assil dieran la fe z gelo auien iurado,
Que si antes las catassen que fuessen periurados,
Non les diesse myo Çid dela ganançia un dinero malo.
```

**`ci-piel`**, p. 6, imagen 18

```
Gradan se Rachel z Vidas con aueres monedados,
Ca mientra que visquiessen refechos eran amos.
Rachel amyo Çid la manol ba besar:
«Ya Canpeador, en buen ora çinxiestes espada!
De Castiella uos ydes pora las yentes estranas.
Assi es uuestra uentura, grandes son uuestras ganançias,
Vna piel vermeia morisca z ondrada,
Çid, beso uuestra mano, endon que la yo aya.»
«Plazme», dixo el Çid, «da qui sea mandada.
Siuos la aduxier dalla; si non, contalda sobre las arcas».....
```

**`ci-calcas`**, p. 7, imagen 19

```
«Ya don Rrachel z Vidas, en uuestras manos son las arcas;
Yo, que esto uos gane, bien mereçia calças.»
Entre Rachel z Vidas aparte yxieron amos:
«Demos le buen don, ca el no lo ha buscado.
Martin Antolinez, un Burgales contado,
Vos lo mereçedes, daruos queremos buen dado,
De que fagades calças z Rica piel z buen manto.
Damos uos endon auos .xxx. marchos;
```

**`ci-judios`**, p. 12, imagen 24

```
Alos iudios te dexeste prender; do dizen monte Caluarie
Pusieron te en cruz por nombre en Golgota;
Dos ladrones contigo, estos de señas partes,
```

**`ci-longinos`**, p. 12, imagen 24

```
Longinos era çiego, que nunquas vio alguandre,
Diot con la lança enel costado dont yxio la sangre,
Corrio la sangre por el astil ayuso, las manos se ouo de vntar,
Alçolas arriba, legolas ala faz,
Abrio sos oios, cato atodas partes,
En ti crouo al ora, por end es saluo de mal;
```

**`ci-catiuos`**, p. 17, imagen 29

```
Aqui non lo pueden vender nin dar en presentaia;
Nin catiuos nin catiuas non quiso traer en su conpana.
Fablo con los de Casteion, z en vio aFita z aGuadalfagara,
Esta quinta por quanto serie conprada,
```

**`ci-casteion`**, p. 18, imagen 30

```
«Moros en paz, ca escripta es la carta,
Buscar nos ye el Rey Alfonsso con toda su mesnada.
Quitar quiero Casteion, oyd, escuellas z Minyaya!
Lo que yo dixier non lo tengades amal:
En Casteion non podriemos fincar;
Çerca es el Rey Alfonsso z buscar nos verna.
Mas el castielo non lo quiero hermar.
Çiento moros z çiento moras quiero las quitar,
Por que lo pris dellos que de mi non digan mal.
```

**`ci-bendizen`**, p. 18, imagen 30

```
Del castiello que prisieron todos ricos se parten;
Los moros z las moras bendiziendol estan.
```

**`ci-vender`**, p. 21, imagen 33

```
En este castiello grand auer auemos preso,
Los moros yazen muertos, de biuos pocos veo.
Los moros z la[s] moras vender non los podremos,
Que los descabeçemos nada non ganaremos;
Coiamos los de dentro, ca el senorio tenemos,
Posaremos en sus casas z dellos nos seruiremos.»
```

**`ci-tamin`**, p. 21, imagen 33

```
«Tres Reyes veo de moros derredor de mi estar,
Non lo detardedes, los dos yd pora alla,
Tres mill moros leuedes con armas de lidiar,
Con los dela frontera que uos aiudaran.
Prendet melo auida, aduzid melo deland,
Por que seme entro en mi tierra derecho me aura adar.»
```

**`ci-pan`**, p. 22, imagen 34

```
Primero fablo Minaya, vn cauallero de prestar:
«De Castiella la gentil exidos somos aca,
Si con moros non lidiaremos, no nos daran del pan.
```

**`ci-fuera`**, p. 22, imagen 34

```
Todos los moros z las moras de fuera los manda echar,
Que non sopiesse ninguno esta su poridad.
```

**`ci-mafomat`**, p. 24, imagen 36

```
Los moros laman Mafomat z los christianos santi Yagu[e].
Cayen en vn poco de logar moros muertos mill z [ccc ya].
```

**`ci-moriscos`**, p. 26, imagen 38

```
Esta albergada los de myo Çid luego la an robada
De escudos z de armas z de otros aueres largos.
Delos moriscos, quando son legados, ffallaron .D.x cauallos
Grand alegreya va en tre essos christianos;
Mas de quinze de los sos menos non fallaron.
Traen oro z plata que non saben recabdo;
Refechos son todos esos christianos con aquesta ganançia.
Asos castiellos alos moros dentro los an tornados,
Mando myo Çid aun queles diessen algo.
```

**`ci-oraciones`**, p. 28, imagen 40

```
Quando myo Çid el castiello quiso quitar,
Moros z moras tomaron se a quexar:
«Vaste, myo Çid; nuestras oraçiones uayante delante!
Nos pagados fincados, señor, dela tu part.»
Quando quito a Alcoçer myo Çid el de Biuar,
Moros z moras compeçaron de lorar.
```

**`ci-en-sus-tierras`**, p. 35, imagen 47

```
En sus tierras somos z femos les todomal,
Beuemos so vino z comemos el so pan;
Si nos çercar vienen, conderecho lo fazen.
```

**`ci-linpia`**, p. 35, imagen 47

```
«Oyd, mesnadas, si el Criador uos salue!
Despues que nos partiemos dela linpia christiandad,
```

**`ci-escarmentar`**, p. 36, imagen 48

```
Non fue a nuestro grado ni nos non pudiemos mas,
Grado a Dios, lo nuestro fue a delant.
Los de Valençia çercados nos han;
Si en estas tierras quisieremos durar,
Firme mientre son estos a escarmentar.
```

**`ci-fanbre`**, p. 37, imagen 49

```
Alos de Valençia escarmentados los han,
Non osan fueras exir nin con el se aiuntar;
Taiaua les las huertas z fazia les grand mal,
En cada vno destos años myo Çid les tolio el pan.
Mal se aquexan los de Valençia que non sabent ques far,
De ninguna part que sea non les vinie pan;
Nin da cosseio padre a fijo, nin fijo a padre,
Nin amigo a amigo nos pueden con solar.
Mala cueta es, señores, aver mingua de pan,
Fijos z mugieres ver lo murir de fanbre.
```

**`ci-pregon`**, p. 38, imagen 50

```
«Quien quiere perder cueta z venir a rritad,
Viniesse a myo Çid que a sabor de caualgar;
Çercar quiere a Valençia pora christianos la dar.
```

**`ci-coronado`**, p. 41, imagen 53

```
El obispo don Ieronimo so nombre es lamado.
Bien en tendido es de letras z mucho acordado,
De pie z de cauallo mucho era areziado.
Las prouezas de myo Çid andaualas demandando,
Sospirando el obispo ques viesse con moros enel campo:
Que sis fartas lidiando z firiendo con sus manos,
Alos dias del sieglo non le lorassen christianos.
```

**`ci-desfechos`**, p. 45, imagen 57

```
Afeuos Rachel z Vidas alos pies le caen:
«Merçed, Minaya, cauallero de prestar!
Des fechos nos ha el Çid, sabet, si no nos val;
Soltariemos la ganançia, que nos diesse el cabdal.»
«Hyo lo vere con el Çid, si Dios me lieua ala.
Por lo que auedes fecho buen cosiment y aura.»
Dixo Rachel z Vidas: «el Criador lo mande!
Si non, dexaremos Burgos, yr lo hemos buscar.»
```

**`ci-de-paz`**, p. 46, imagen 58

```
Vayades a Molina, que iaze mas adelant,
Tienela Auegaluon, myo amigo es de paz,
Con otros çiento caualleros bien uos conssigra;
```

**`ci-gozo`**, p. 46, imagen 58

```
El moro Auegaluon, quando sopo el menssaie,
Saliolos Reçebir con grant gozo que faze:
«Venides, los vassallos de myo amigo natural,
Amy non me pesa, sabet, mucho me plaze!»
```

**`ci-abraco`**, p. 48, imagen 60

```
Quando lego Auegaluon, donta oio ha,
Sonrrisando se dela boca, hyualo abraçar,
Enel ombro lo saluda, ca tal es su husaie:
«Tan buen dia con uusco, Minaya Albarfanez!
Traedes estas duenas poro valdremos mas,
Mugier del Çid lidiador essus ffijas naturales;
Ondrar uos hemos todos, ca tales la su auze,
Mager que mal le queramos, non gelo podremos fer,
En paz o en gerra delo nuestro abra;
Muchol tengo por torpe qui non conosçe la verdad.»
Sorrisos dela boca Minaya Albarfanez:
Hy Auegaluon, a migol sodes sin falla!
```

**`ci-sin-falla`**, p. 49, imagen 61

```
En trados son a Molina, buena z Rica casa;
El moro Auegaluon bien los siruie sin falla,
De quanto que quisieron non ouieron falla,
Avn las ferraduras quitar gelas mandaua;
AMynaya z alas dueñas, Dios como las ondraua!
Otro dia manana luego caualgauan,
Fata en Valençia siruialos sin falla;
Los sos despendie el moro, que delo so non tomaua nada.
```

**`ci-descreydas`**, p. 51, imagen 63

```
Dezir uos quiero nueuas de alent partes del mar,
De aquel Rey Yucef que en Marruecos esta.
Pesol al Rey de Marruecos de myo Çid don Rodrigo:
«Que en mis heredades fuerte mietre es metido,
E el non gelo gradeçe si non a Ihesu Christo.»
Aquel Rey de Marruecos aiuntaua sus virtos,
Con .L. vezes mill de armas todos fueron conplidos;
En traron sobre mar, en las barcas son metidos,
Van buscar a Valençia a myo Çid don Rodrigo.
Arribado an las naues, fuera eran exidos,
Legaron a Valençia, la que myo Çid a conquista,
Fincaron las tiendas, z posan las yentes descreydas.
```

**`ci-atamores`**, p. 52, imagen 64

```
Fincadas son las tiendas z pareçen los aluores,
A vna grand priessa tanien los atamores;
Alegrauas mio Çid z dixo: «tan buen dia es oy!»
Miedo a su mugier z quierel quebrar el coraçon,
Assi ffazie alas dueñas z a sus fijas amas ados:
Del dia que nasquieran non vieran tal tremor.
Prisos ala barba el buen Çid Campeador:
«Non ayades miedo, catodo es uuestra pro;
Antes destos .xv. dias, si plogiere a Criador,
Aquelos atamores auos los pondran delant z veredes quanles son,
```

**`ci-matados`**, p. 56, imagen 68

```
El obispo don Iheronimo, caboso coronado,
Quando es farto de lidiar con amas las sus manos,
Non tiene en cuenta los moros que ha matados;
```

**`ci-moros-de-las-tierras`**, p. 55, imagen 67

```
Mynaya Albarfanez fuera era enel campo,
Contodas estas yentes escriuiendo z contando;
En tre tiendas z armas z vestidos preçiados
Tanto fallan desto que es cosa sobeiano.
Quiero uos dezir lo que es mas granado:
Non pudieron ellos saber la cuenta de todos los cauallos,
Que andan arriados z non ha qui tomalos,
Los moros delas tierras ganado sean y algo;
```

**`ci-sabidor`**, p. 72, imagen 84

```
En Valençia folgad a todo uuestro sabor,
Ca daquelos moros yo so sabidor;
Arrancar melos treuo con la merçed del Criador.»
```

**`ci-sabor`**, p. 73, imagen 85

```
«Oy uos dix la missa de santa Trinidade.
Por esso sali de mi tierra z vin uos buscar,
Por sabor que auia de algun moro matar;
Mi orden z mis manos querria las ondrar,
```

**`ci-amistad`**, p. 75, imagen 87

```
«Aca torna, Bucar! venist da lent mar,
Verte as con el Çid, el de la barba grant,
Saludar nos hemos amos, z taiaremos amistas.»
Respuso Bucar al Çid: «cofonda Dios tal amistad!
El espada tienes desnuda en la mano z veot aguijar;
Asi como semeia, en mi la quieres en sayar.
Mas si el cauallo non estropieça o comigo non caye,
Non te iuntaras comigo fata dentro en la mar.»
Aqui Respuso myo Çid: «esto non sera verdad.»
```

**`ci-muerte-de-bucar`**, p. 75, imagen 87

```
Alcançolo el Çid aBucar a tres bracas del mar,
Arriba alço Colada, vn grant colpe dadol ha,
Las carbonclas del yelmo tollidas gela ha,
Cortol el yelmo z librado todo lo hal
Fata la çintura el espada legado ha.
Mato a Bucar, al Rey de alen mar,
E gano aTizon que mill marcos doro val.
```

**`ci-mezquitas`**, p. 77, imagen 89

```
Moros z christianos de mi han grant pauor;
Ala dentro en Marruecos, olas mezquitas son,
Que abram de mi salto quiçab alguna noch,
Ellos lo temen, ca non lo piesso yo:
No los yre buscar, en Valençia sere yo,
Ellos me daran parias con aiuda del Criador,
Que paguen ami o a qui yo ouier sabor.»
```

**`ci-prouado`**, p. 78, imagen 90

```
Vençiemos moros en campo z matamos
Aa quel Rey Bucar, traydor prouado.
```

**`ci-saludad`**, p. 81, imagen 93

```
Por Molina yredes, vna noch y iazredes;
Saludad a myo amigo el moro Avengaluon:
Reçiba a myos yernos como el pudier meior;
Dil que en bio mis fijas a tierras de Carrion,
Delo que ouieren huebos siruan las aso sabor,
Desi escurra las fasta Medina por la mi amor;
De quanto el fiziere yol dar por ello buen galardon.»
```

**`ci-tracion`**, p. 82, imagen 94

```
Tod esto les fizo el moro por el amor del Çid Campead[or].
Ellos veyen la Riqueza que el moro saco,
Entramos hermanos consseiaron traçion:
«Hya pues que adexar auemos fijas del Campeador,
Si pudiessemos matar el moro Avengaluon,
Quanta Riquiza tiene auer la yemos nos.
Tan en saluo lo abremos como lo de Carrion;
Nunqua aurie derecho de nos el Çid Campeador.»
```

**`ci-latinado`**, p. 82, imagen 94

```
Quando esta falssedad dizien los de Carrion,
Vn moro latinado bien gelo entendio;
Non tiene poridad, dixolo Avengaluon:
«Acayaz, curiate destos, ca eres myo señor:
Tu muert oy cosseiar alos yfantes de Carrion.»
```

**`ci-barragan`**, p. 82, imagen 94

```
El moro Avengaluon, mucho era buen barragan,
Co dozientos que tiene yua caualgar;
Armas yua teniendo, paros ante los yfantes;
Delo que el moro dixo alos yfantes non plaze:
«¿Dezid me, que uos fiz, yfantes de Carrion!
Hyo siruiendo uos sin art, z uos consseiastes pora mi muert.
Si nolo dexas por myo Çid el de Biuar,
Tal cosa uos faria que por el mundo sonas,
Eluego leuaria sus fijas al Campeador leal;
Vos nuqua en Carrion entrariedes iamas.
Aquim parto de uos como de malos z de traydores.
Hyre con uuestra graçia, don Eluira z doña Sol;
Poco preçio las nueuas delos de Carrion.
```

**`ci-seso`**, p. 83, imagen 95

```
Teniendo yuan armas altroçir de Salon;
Cuemo de buen seso a Molina se torno.
```

**`ci-varraganas`**, p. 85, imagen 97

```
Non las deuiemos tomar por varraganas,
Si non fuessemos Rogados,
Pues nuestras pareias non eran pora en braços.
La desondra del Leon assis yra vengando.»
```

**`ci-cena`**, p. 88, imagen 100

```
Al moro Auengaluon de coraçon le plaz,
Saliolos a Reçebir de buena voluntad,
Por amor de myo Çid Rica cena les da.
```

**`ci-natura`**, p. 99, imagen 111

```
Los de Carrion son de natura tal,
Non gelas deuien querer sus fijas por varraganas,
```

**`ci-veladas`**, p. 100, imagen 112

```
O quien gelas diera por pareias opor veladas?
Derecho fizieron por que las han dexadas.
```

**`ci-fijo-de-moro`**, p. 100, imagen 112

```
Ca non me priso aella fijo de mugier nada,
Nimbla messo fijo de moro nin de christiana,
```

**`ci-condes`**, p. 100, imagen 112

```
De natura somos de condes de Carrion:
Deuiemos casar con fijas de Reyes o de enperadores,
Ca non perteneçien fijas de yfançones.
```

## Pistas

- **El manuscrito del Poema.** Aquí se leyó una edición de 1898 que lo reproduce letra por letra. Convendría ver la hoja del verso 347 y las de Rachel y Vidas. Visto en: la página 2 de esta edición, que dice quién lo tenía en 1898.
- **Qué se ha dicho de Rachel y Vidas y de si son judíos.** El poema no los llama judíos en ningún verso. Los estudios que lo afirman dirán en qué se apoyan, y si algún documento de Burgos nombra a prestamistas así. Visto en: la lectura de los versos 78-200 y 1431-1438.
- **Documentos sobre un señor moro de Molina llamado Abengalvón.** El poema lo presenta como alguien que existió. Visto en: pp. 46-49 y 81-88 de esta edición.
