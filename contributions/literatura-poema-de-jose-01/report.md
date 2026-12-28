# Poema de José, leído entero

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **De dónde salen las palabras:** de las imágenes de la edición de Florencio Janer, Madrid, Rivadeneyra, 1864, pp. 413-423. No se ha visto ningún manuscrito.
- **Qué hay:** las fichas de la obra en `works.json`, y cada pasaje desmontado en `sayings.json`: quién habla, qué dice, y si lo afirma, lo niega, lo pide o lo prohíbe ([docs/SAYINGS.es.md](../../docs/SAYINGS.es.md))
- **Confianza:** 95 en las palabras tal como están impresas; 95 en quién habla; 80 en los resúmenes y en las lecturas

Se leyeron las 312 coplas en imagen, y se desmontó en la misma lectura lo que toca a los grupos de la base. **Nadie de aquí es todavía una persona de la base** ([docs/WORKS.es.md](../../docs/WORKS.es.md)).

## Lo que cuenta

Es la historia de José, hijo de Jacob, contada por un musulmán en castellano y con letras árabes. Empieza alabando a Alláh. A Yusuf lo venden sus hermanos, lo compra un rey, lo encierran por una acusación falsa y acaba gobernando el reino. El editor de 1864 lo llama «poema morisco aljamiado» y dice que sigue el Corán más que la Biblia. El final se ha perdido: acaba cuando Yacop manda buscar a Yusuf.

## Cómo habla de cada grupo

- **De los cautivos, como gente a la que otro nombra.** Yusuf es cautivo porque sus hermanos dicen que lo es: «su cativo lo fiçieron» (copla 38). Hay carta escrita (40). El insulto de ladrón va con la venta, y el guardián lo repite sin conocerlo (42 y 50).
- **De ser cautivo, dicho por el cautivo.** «Captivo, con sennor» (47): cautivo es quien tiene amo. A su dueña le parece que basta con eso para mandar en él: «Tú eres mi cativo, e yo tu sennora sertera» (82).
- **De quien se vende por hambre.** Al séptimo año seco la gente vende el cuerpo y «fueron todos cativos» (169). Yusuf los deja libres (172).
- **Del cautiverio como castigo.** «Cativo quede el ladron, / Al uso de la tierra» (256).
- **Del negro.** Es un hombre de la caravana, sin nombre, que guarda al cautivo. Lo golpea y le cree lo que otros dijeron de él. Luego es el único que confiesa, y queda perdonado (46-57). El poema no dice nada de su color fuera de llamarlo así. No dice si es esclavo.
- **De los presos.** «La prision es fuesa de los hombres vivos» (143), escrito en la puerta por quien acaba de salir.

## El linaje, como prueba

Cuatro veces alguien da su linaje como razón. Yusuf es «de tal rais» que perdona (56). No viene «de tal morgon» que traicione (88). Los hermanos echan el robo a la otra madre: «Ellos eran de una madre, e nosotros noú de aquella» (263). Y niegan la venta porque «de tal parte no venimos» (297). El rey les contesta: «Sois de muy mala casta» (300). Son hijos del mismo padre que él.

## Palabras que engañan

- **«Pellelha», «pelelha»** (42 y 263) es piel. Aquí es la condición de la persona, y no el color.
- **«Negro» se dice también de cosas:** «el su corazon negro por miedo de pecado», dicho de Yusuf (85), y «cárçel negra» (135 y 142). «Tierra prieta» y «blanca» (2) son tierras. No se han hecho fichas de eso.
- **«Blanqueaba»** (59) se dice del día nublado.
- **«Castigaba»** (104) es aconsejaba o enseñaba.
- **«Morgon»** (88, 183 y 309) no lo explica el editor. Por las tres veces parece linaje.
- **«Caesido»** (87) no se entiende bien.
- **«Pecado»** (53 y 83) parece a veces el diablo.

## Lo que cambia de un manuscrito a otro

El editor llama A al manuscrito estropeado por la humedad y B al de la Biblioteca Nacional. Dice que B «es muy inferior bajo todos conceptos». Lo que toca a los pasajes copiados:

| Copla | Lo impreso | B |
| --- | --- | --- |
| 19 | la burla de los hermanos cuando cae | no está |
| 56 | Que yo non so de aquesos que se quieren vengar, / Mas soy de tal rais, que quiero perdonar | Yo no vengo de aquellos que se quieren vengar, / Antes vengo de aquellos que quieren perdonar |
| 57 | Si no por la composiçion, ya habriate soltado | Sino por lo compuesto, soltariate de grado |
| 58 | agastonaron | afeitaron |

## Lo que dice el editor

- En la p. 413: «Este poema morisco aljamiado de José el Patriarca se conserva en la Biblioteca Nacional de Madrid (Gg., núm. 101)». Lo publicó antes Ticknor en los apéndices de su *Historia de la literatura española*, por la copia de Pascual de Gayangos.
- En la p. XLI, que se leyó en el texto por máquina, dice que el autor sería uno de los moriscos que quedaron escondidos en el norte de España tras la expulsión y olvidaron su lengua, «conservando, empero, su creencia y culto mahometano». Es lo que él supone. En el mismo libro lo pone entre los poetas anteriores al siglo XV.

## Lo que juzgaron dos lectores

El segundo lector, en el hilo del análisis del discurso, leyó las mismas fichas sin ver las respuestas del primero. Los dos son el mismo modelo de IA, así que coincidir prueba poco.

| Qué se juzga | Coinciden | De |
| --- | --- | --- |
| Sexo | 15 | 15 |
| Rango | 15 | 15 |
| De qué vive | 8 | 15 |
| Si cambia a lo largo de la obra | 15 | 15 |
| Cómo lo trata la obra | 10 | 12 |
| Qué poder tiene quien habla sobre aquellos de quienes habla | 48 | 57 |
| Si las palabras hablan a favor o en contra | 51 | 57 |
| El poder, en las frases sueltas con una idea | 18 | 21 |
| A favor o en contra, en las frases sueltas con una idea | 18 | 21 |

Las diferencias se resolvieron con las reglas y no por quién leyó primero. En `sayings.json` quedan las dos lecturas de los juicios y la razón de cada una.

- **De qué viven.** El segundo no lo vio dicho para Yusuf, Yacop, los hermanos y el pequeño, porque sus fichas no copian esas coplas. El poema habla de las ovejas y el ganado del padre (11 y 22) y de que el pequeño vive con él (197 y 211). Se dejó. A Zalija se la pasó a no dicho, y al pregonero a oficio, como leyó el segundo.
- **El negro.** El segundo lo leyó como mal tratado por el poema. Se dejó en las dos cosas: golpea a un inocente, y también es quien confiesa y queda perdonado.
- **El hermano pequeño.** Se dejó como bien tratado: lo toman por ladrón y no lo es.
- **El mercader, al ofrecer veinte dineros,** todavía no es el amo. Se siguió al segundo.
- **«Aquel vuestro cativo que fuia a la alborada».** Se siguió al segundo: lo dice ante su amo, y da la huida como razón del golpe.
- **Zalija, cuando acusa ante el rey,** sigue siendo la dueña. Se siguió al segundo.
- **Los hermanos, cuando acusan a otro ante el rey,** se dejaron como quien acusa ante el que decide.
- **Yusuf, cuando deja libres a los vendidos,** es su dueño, porque el poema dice que podía venderlos. Se siguió al segundo.
- **La maldición al guardián** la dice quien está en sus manos. Se siguió al segundo.
- **«Por mal presio me vendieron».** Se siguió al segundo: se queja de un daño que le han hecho, y habla a su favor.
- **«Húbolo mal ferido», «Tomáronlo por filho legitimo» y «La prision es fuesa de los hombres vivos»** se dejaron sin juicio: las dos primeras cuentan un hecho, y la tercera habla de la cárcel.
- **El rey que llama ladrón al pequeño** hace un papel. Se dejó sin juicio.

El segundo lector desmontó además desde cero cuatro textos de veinticuatro, sacados a suerte. De ahí salieron tres cosas que faltaban: que el pregonero pregonó «a sabor», que Zalija buscó con arte a las dueñas, y que el reproche es también voz de ellas y no solo del poema. También se cambió «si has furtado», que es una condición y no una afirmación.


## Avisos

- **No se pone fecha.** El poema no la da y el editor se contradice. Una enciclopedia dice que Menéndez Pidal lo fechó hacia la segunda mitad del siglo XIV. Ese libro no se ha abierto, y queda como pista.
- **No se le pone el grupo de los moriscos ni el de los musulmanes** a ninguna ficha. El poema no los nombra. Quien los nombra es el editor.
- **A los hermanos no se les pone grupo de judíos.** El poema no los llama así, aunque la carta de venta esté en hebreo.
- **Yusuf lleva los códigos de cautivo y de esclavo.** La palabra del texto es «cativo», y es un hombre comprado y vendido al que nadie puede rescatar.
- **«El rey» es dos personas.** Hasta la copla 173 es el que compra a Yusuf. Desde la 176 es Yusuf.
- **Yahuda y Yudas** se tratan como el mismo. El poema usa los dos nombres, y en las coplas 291 y 293 parecen el mismo hermano.
- **El tiempo de cárcel** son diez años en la copla 102 y doce en la 113 y la 135.
- **Los renglones partidos** por falta de sitio en la columna se han unido: «maravella- [ban» es «maravellaban». Los puntos de la copla 51 son un verso que falta.

## Rango y modo de vida

| Quién | Rango | De qué vive |
| --- | --- | --- |
| Yusuf | hijo de profeta; cautivo vendido; preso; al final, rey | de la casa de su padre; al final, de gobernar |
| Yacop | profeta; no se dice otro rango | de sus ganados |
| Los hermanos y Yahuda | no se dice | de los ganados del padre |
| El mercader | mercader | de comprar y vender |
| El negro | gente común; no se dice si es esclavo | guarda al cautivo para el mercader |
| Zalija | mujer del rey | de la casa del rey |
| El rey | rey | de reinar |
| Las dueñas | no se dice | no se dice |
| El pregonero | gente común | de pregonar |
| El hermano pequeño | no se dice | de la casa de su padre |
| Los que se vendieron | cautivos, y después libres | no se dice |

## La ficha de la biblioteca digital, copiada (abierta el 28 de diciembre de 2026)

- identifier: bub_gb_AWpdAAAAMAAJ
- title: Poetas castellanos anteriores al siglo XV
- creator: Sánchez, Tomás Antonio, 1725-1802; Pidal Carniado Fernández Tuero, Pedro José, 1799-1865; Janer, Florencio, 1831-1877; Berceo, Gonzalo de, 13th cent; Ruiz, Juan, fl. 1343; Santob, rabbi. [from old catalog]; Verague, Pedro de. [from old catalog]; González, Fernán, conde de Castilla, d. 970
- date: 1864
- publisher: Madrid, M. Rivadeneyra
- language: spa
- contributor: University of Michigan
- sponsor: Google
- collection: americana
- imagecount: 656
- identifier-ark: ark:/13960/t6836t27f
- publicdate: 2014-11-24 13:15:56
- source: http://books.google.com/books?id=AWpdAAAAMAAJ&hl=&source=gbs_api
- oclc-id: 1916408
- lccn: 18009948

La imagen lleva el número de la página más cincuenta y uno: la p. 413 es la 464 y la 423 es la 474.

## Cómo se copia

Con la ortografía de la edición. No se copian los números de las coplas ni las llamadas a las notas. Una comilla de cierre al empezar una copla es de la edición: quiere decir que sigue hablando el mismo.

## El texto, por escenas

1. **Yusuf pide agua (p. 413).** Los hermanos se llevan al niño al campo. Él se queda atrás y pide agua. Uno la tira al suelo y lo golpea hasta que cae.
2. **La venta junto al pozo (p. 414).** Un mercader saca a Yusuf del pozo. Los hermanos dicen que es su cautivo y lo venden por veinte dineros, con carta escrita. Piden que no lo suelten hasta la Tierra Santa.
3. **La tumba de la madre (pp. 414-415).** El camino pasa por la tumba de su madre. Yusuf salta del camello con la cadena y le cuenta llorando que lo han vendido. El negro que lo guarda lo encuentra, lo golpea y lo llama ladrón.
4. **La tormenta y el perdón (p. 415).** El sol se apaga a mediodía. El mercader pregunta quién ha pecado, y el negro confiesa el golpe. El mercader le ofrece a Yusuf la venganza, y él perdona. Vuelve la luz.
5. **Yusuf en el mercado (p. 415).** El mercader lo lava, lo viste de seda y lo pone en venta. Yusuf le dicta al pregonero lo que tiene que decir. Dan por él su peso en plata y en oro, y lo compra el rey.
6. **Zalija y su cautivo (p. 416).** Zalija le recuerda a Yusuf que es su señora. Él huye. Ella lo acusa ante el rey de haberla forzado. Las dueñas la critican por querer a su cautivo.
7. **Doce años en la cárcel (pp. 416-417).** Yusuf va preso por no ceder. En la cárcel aconseja a los demás y cura a los enfermos. Cuando el rey lo llama, no quiere salir hasta que se sepa la verdad. Al irse deja un letrero en la puerta.
8. **El hambre y los cuerpos vendidos (p. 418).** El rey le deja el reino a Yusuf. Llegan los siete años secos. La gente paga el pan con todo lo que tiene, y al final con el cuerpo. Yusuf los deja libres a todos.
9. **La medida en el saco (p. 421).** Los hermanos vienen por trigo. Yusuf hace esconder su medida en el saco del pequeño. Ellos mismos han dicho que el ladrón quede cautivo. Cuentan al rey que otro hermano también robaba.
10. **La carta de venta (p. 422).** El rey les dice lo que hicieron con su hermano. Ellos lo niegan. Él saca la carta de la venta, escrita en hebreo, y Yahuda la lee llorando. El rey manda que les corten las manos, y luego los perdona.

## Lo que no tiene campo todavía

- **El sueño que lo empieza todo:** once estrellas, el sol y la luna se humillan ante Yusuf (5-7).
- **El lobo que habla.** Los hermanos dicen que un lobo mató a Yusuf y llevan la camisa ensangrentada. Yacop ruega, y el lobo dice que no mataría a un profeta (22-31).
- **El precio de una persona:** veinte dineros al salir del pozo; su peso en plata, en oro esmaltado, en piedras, en aljófar y en joyas en el mercado (39 y 63-64).
- **El precio que sube.** Cuando el mercader sabe de quién es hijo, quiere deshacer la venta y ofrece el doble. El comprador no acepta, y el mercader solo cobra lo que le costó (68-69).
- **El ruego del mercader.** Tenía doce mujeres. Yusuf ruega por él, y todas paren de dos en dos (70-72).
- **La ropa:** púrpura, seda y piedras para venderlo; las mismas para enseñarlo a las dueñas (58 y 91).
- **Las toronjas y los cuchillos** con que las dueñas se cortan las manos (90-94).
- **Setenta lenguas.** El rey le habla a Yusuf en setenta lenguas, y él contesta en todas (146).
- **El pan del hambre:** se vende por separado a los de la tierra y a los de fuera, y a cada uno le preguntan de dónde es (166 y 180-181).
- **La medida de oro** que suena y dice si alguien miente (191-196).
- **La amenaza de cortarles las manos,** con herreros, cuchillos y mazos (304). Los perdona (306).

## Lo que se leyó y no se copió

La alabanza (1-2), el sueño y la envidia (3-15), la burla, el pozo y el lobo (19-37), la despedida (41 y 43-45), la tormenta (52-54), la compra deshecha (68-72), el palacio pintado de Zalija (73-81), la huida (83-85), las dueñas y las toronjas (90-96), el arrepentimiento de Zalija (100-101), los dos criados presos y sus sueños (102-113), el sueño del rey (114-134), la confesión de las dueñas (136-141), la honra de Yusuf (144-152 y 154-156), los graneros (157-167), el viaje de los hermanos y la carta de Yacop (174-255), el hallazgo de la medida (257-262 y 265-275), la pelea de Yahuda con el rey (277-295) y la vuelta a casa (301-312). En la copla 198 el rey dice a los hermanos que los tendría «presos en cadena con dolor» si no fuera por su padre.

## Lo que no se ha visto

- Los dos manuscritos y la edición de Ticknor.
- Las pp. preliminares del libro, en imagen.
- El texto entero no se copia. Es libre y está en el enlace.

## Las palabras copiadas

**`pj-j1`**, p. 413, imagen 464

```
Dejábanlo zaguero, malandante e colpado;
Era el aun tierno, e fincó muy querebantado;
Dijoles: «Atendedme, hermanos, que voy muy cansado;
Non querais que finque aqui desmamparado.
»Non querais que finque de sin padre e sin madre,
E non querais que muera de sete ni de fambre;
Dadme agua de fuente, de rio o de mare;
Miémbreos lo que os dijo el cano de mi padre.»
Uno de los hermanos cuando esto oyó,
Dió de mano al agua, en tierra la vació,
Y de punnos e de calçes atan mal lo firió,
El ninno con las sobras en tierra cayó.
```

**`pj-j2`**, p. 414, imagen 465

```
A poco de rato sus hermanos vinieron
E demandar a Yusuf, su cativo lo fiçieron;
Él se lo otorgó, pues ellos lo quisieron,
Yahuda los consejó alli por do vinieron.
Dijo el mercader: «Amigos, si los queredes,
Veinte dineros daré por él, si lo vendedes.
Placenos, dijieron ellos, con que lo empresionedes
Fasta la Tierra Santa, que non lo soltarédes.»
Fiçieronle sus cartas de como lo vendieron,
E todo por sus manos por escripto lo pusieron,
Ad aquel mercader su carta le rindieron,
E levanlo encadenado asi como pusieron.
```

**`pj-j3`**, p. 414, imagen 465

```
Dijo el mercader: «Esta hi es maravella,
Ellos te vendieron como si fueses ovelha,
Disiendo que eras ladron e de falsa pellelha.
Yo por tales como aquesos non daria una arbella.
```

**`pj-j4`**, p. 414, imagen 465

```
Dió salto del camello do iba cabalgando,
No lo sintió el negro que lo iba guardando,
Cayó Yusuf en tierra, la cadena rastrando,
Fuese para la fuesa de su madre lorando.
Dijo: «Madre, sennora, perdónete el Criador,
Madre, si me veyeses, de mi hobieses dolor;
Liévanme con cadena captivo, con sennor,
Vendido de mis hermanos, como si fuera taraidor.
»Ellos me han vendido non teniéndoles tuerto,
Partiéronme de mi padre ante que fuese muerto,
Con arte e con falsia ellos me hobieron vuelto,
Por mal presio me vendieron, e voy ajado e cueyto.»
```

**`pj-j5`**, pp. 414-415, imagen 465

```
Desi volvió el negro que iba en la camella,
Requirió a Yusuf, e non lo falló en ella;
Tornóse por el camino, aguda su orella;
Fallólo en el fosal llorando, ques maravella.
Cuando el negro lo vido, húbolo mal ferido,
E luego en aquella hora cayó amortesido;
Dijo: «Tu eres malo e ladron complido;
Ansí nos lo dijeron los que te hobieron vendido.»
Dijole Yusuf: «Yo... no soy malo ni ladron,
Mas aqui yas la mi madre, e véngola pedir perdon.
. . . . . . . . . .
Ruego ad Alláh del cielo e lo fago oraçion
Que si culpa non te tengo, él te dé su maldiçion.»
```

**`pj-j6`**, p. 415, imagen 466

```
Dijo el negro: «Sennor, yo di una punnada
Ad aquel vuestro cativo que fuia a la alborada.»
Llamó el mercader a Yusuf una vegada,
Que se vengase del negro e de la su yerrada.
Dijo Yusuf: «Amigo, eso no es de mi afar;
Que yo non so de aquesos que se quieren vengar,
Mas soy de tal rais, que quiero perdonar.
Gran yerra que seia, yo asi lo quiero far.»
De que aquesto fue fecho, e el negro perdonado,
Aclareçió el dia e el mercader fue pagado,
Dijo a Yusuf: «Ah hermano, ay amigo granado,
Si no por la composiçion, ya habriate soltado.»
```

**`pj-j7`**, p. 415, imagen 466

```
A pocos de dias a la su tierra llegaron.
Yusuf luego fue suelto, en el rio lo vaçiaron,
De púlpura e de seda muy bien lo aguisaron,
De piedras preciosas muy bien lo agastonaron.
Cuando por la villa entró, las gentes se maravellaban,
El dia era nublo e él bien lo aclaraba,
Maguer que era oscuro, el bien lo blanqueaba,
Por do quier que pasaba él todo lo alombraba.
Deçian las gentes ad aquel mercadero
Se era aquel ángel u hombre santurero,
Dijo: «Anda mi es cativo leal e verdadero,
Querrialo vender, sil fallase mercadero.
```

**`pj-j8`**, p. 415, imagen 466

```
Por él daban su peso de plata bien pesado,
Asimismo facian otro de oro esmaltado,
De piedras preçiosas, como diçe el deitado,
Asimismo su peso de aljóhar granado.
Complólo el rey por su peso de alchohor,
Llevólo a su mujer Zalija, con amor,
Tomáronlo por filho legitimo e mayor,
Amáronlo entrambos de muy buen amor.
```

**`pj-j9`**, p. 415, imagen 466

```
Levantóse el pergonero e pergonó a sabor,
Dijo: «¿Quién compra profeta cuerdo e sabidor,
Leal e verdadero, firme en el Criador,
Ansí como paresçe por su fecho e valor?»
Dijo Yusuf: «Non pergones, amado,
Di, quien comprará cativo torpe e aviltado.»
Dijo el pergonero: «Eso non faré, amado;
Que si aqueso dijiese non te mercarian de grado.»
Dijo Yusuf: «Si eso non quieres pergonar,
Pergona la verdad, e non quieras falsar;
Di: ¿Quién compra profeta e de alto lugar?
Filho es de Yacop, si le oistes nombrar.»
```

**`pj-j10`**, p. 416, imagen 467

```
Do quiera que cataba veia fegura artera,
Diçiéndole Zalija: «Esta es fiera... manera;
Tú eres mi cativo, e yo tu sennora sertera,
E no puedo faser te guies a mi carrera.»
```

**`pj-j11`**, p. 416, imagen 467

```
Zalija tenia tendidos sus cabellos,
En manera de forzada, los sus olhos bermelhos,
Diçiendo al buen rey: «Ya, sennor, de tus parelhos
Aqui son menester todos los tus conselhos.
»Cata aqui tu cativo que tenias en fieldad,
Hame caesido por sin ninguna piedad,
Habiéndolo criado con tan grand poridad
Como façe madre a filho, ansi yo lo quise far.»
Dijo el rey a Yusuf aquesta razon:
«¿Cómo me has pensado en tan grande traiçion,
Toviendote aqui puesto en mi corazon?
La hora, dijo Yusuf, no vengo de tal morgon.»
```

**`pj-j12`**, p. 416, imagen 467

```
Reutaban a Zalija las duennas del lugar
Porque con su cativo queria voltariar;
Ella de que lo supo arte las fue a buscar
Convidólas a todas e llevólas a yantar.
```

**`pj-j13`**, p. 416, imagen 467

```
Yusuf, cuando aquesto vido, reclamóse al Criador,
Diçiendo: «Padre mio, de mi hayades dolor,
Son tornadas de una muchas en mi amor;
Pues mas quiero ser preso que non ser traidor.»
Cuando Zalija vido la cosa mal parada,
Que por ninguna via no pudo aver de entrada,
Dijo al buen rey: «Este me ha difamado,
No teniendo yo culpa, mas a falsia granada.»
Echólo en la prision aqui a que se volviese
E que por aquello a ella obedeçiese,
E entendiólo el rey ante que muriese,
E juró que non salria mientras que el viviese.
```

**`pj-j14`**, p. 416, imagen 467

```
Allí do estaban presos muy bien los castigaba,
E cualquiera que enfermaba muy bien lo curaba,
Todos lo guardaban por do quiera que el estaba,
Porque él lo mereçia, su figura se lo daba.
```

**`pj-j15`**, p. 417, imagen 468

```
»Mas vuélvete al rey, e dile de esta manera:
Yo, ¿que fiuza tendré en tu merçed çertera,
Que me tuviste preso doçe annos en cárçel negra
A tuerto e sin razon e a traiçion verdadera?
```

**`pj-j16`**, p. 417, imagen 468

```
E fizo saber el rey a Yusuf la manera
Como era quito, cosa verdadera,
De todas las duennas con prueba çertera;
E la hora salió Yusuf de la carçel negra.
E en el portal de la prision fizo façer un escripto:
«La prision es fuesa de los hombres vivos,
E sitio de maldiçion e banco del abismo;
Alláh nos cure de ella a todos los amigos.»
```

**`pj-j17`**, p. 418, imagen 469

```
»Porque tú perteneçes mandar el reinado,
E a toda la gente, ivierno e verano;
Todos te obedeçeremos, el joven e el cano,
Como las otras gentes quiero ser de grado.
```

**`pj-j18`**, p. 418, imagen 469

```
Los primeros annos con dinero e mobla mercaron,
Levaron plata e oro, e todo lo acabaron,
E luego, empues de aquello, la criazon gastaron,
E non les bastó aquello, que mucha res ya llevaron.
Que al seteno anno vendieron los cuerpos,
E fueron todos cativos, todos vivos e muertos,
E todo volvió al rey, las tierras e los pueblos,
E extendióse la fambre en reinos extranjeros.
Pues cuando lo vido Yusuf todo a su mandar,
E todos los cativos que podia vender o dar,
Volvióse al rey e fuele a fablar,
Dijo: «¿Qué te pareçe, rey, de lo que me has visto far?»
```

**`pj-j19`**, p. 418, imagen 469

```
Dijo Yusuf al rey aquesta razon:
«Ya fago franco a todos e quito con honor,
E a ti tu reismo con todo sennor.—
```

**`pj-j20`**, p. 421, imagen 472

```
E dijo un caballero aquesta razon:
«Amigos, si mentedes, ¿qué será en gualardon?»
E ellos les dijeron: «Cativo quede el ladron,
Al uso de la tierra con muy buena razon.»
```

**`pj-j21`**, p. 421, imagen 472

```
Dijieron: «Sennor, si has furtado, no lo hayas a maravella;
Que un hermano tenia de muy mala pelelha;
Cuando era chico, furtónos la çinta bella;
Ellos eran de una madre, e nosotros noú de aquella.»
E sourióse el rey dentro en su corazon,
De la palabra mala dicha a sin razon.
Dijoles el rey: «Yo vos digo la sazon,
Que todos a mi tenedes trazas de ladron.»
```

**`pj-j22`**, p. 421, imagen 472

```
Dijoles el rey. «Eso no seria razon,
Que yo tomase al cativo e dejase al ladron;
Id de aqui, no me enojeis, que me haçeis gran sermon,
E empezad de caminar; que no habreis mas razon.»
```

**`pj-j23`**, p. 422, imagen 473

```
Ellos estaban alegres, porque el rey los ha perdonado,
E dijoles el rey: «Amigos, la mesura me ha fablado;
E diçe que ad aquel vueso hermano en un pozo habeis echado;
Yo creo que lo fiçistes, e eso mal su grado.
»E cuando lo sacastes, por mal preçio fue vendido,
Disteslo por veinte dineros, como mozo abatido.—
Rogámoste, sennor, que seamos creidos,
No creyas tales malezas, de tal parte no venimos.»
```

**`pj-j24`**, p. 422, imagen 473

```
E sacó el rey una carta que tenia en alzado,
Escripta en hebráico del tiempo pasado;
De como lo vendieron e lo hubieron mercado,
Guardada la tuvo el valido fasta daquel estado.
Yudas tomó la carta e leyó los dictados,
Llorando de sus olhos, todos maravillados;
Diçiendo: «¿Quién dió esta carta al rey en sus manos?»
Dijoles el rey: «Non seyades dudados.»
Dijieron: «Sennor, aquesta es la carta
Del cativo que teniamos, e dimosla por falsa.»
Yudas leyóla toda de sin falta;
Dijoles el rey: «Sois de muy mala casta.»
```

## Pistas

- **El manuscrito de la Biblioteca Nacional de Madrid, Gg. 101 en 1864.** Es el que el editor llama B. Está en letras árabes. Diría si «negro», «cativo» y «casta» son las palabras del manuscrito, y daría su fecha. Visto en: Janer, 1864, p. 413, nota 1.
- **El manuscrito que el editor llama A, estropeado por la humedad.** De él salen las nueve primeras coplas, y tiene otras que faltan en B. El editor lo da por mejor. Un pie de foto de Wikipedia lo pone en la Real Academia de la Historia, sin signatura. Visto en: Janer, 1864, p. 413, notas 8 y 15; https://en.wikipedia.org/wiki/Poema_de_Yu%C3%A7uf.
- **Ramón Menéndez Pidal, Poema de Yuçuf. Materiales para su estudio, Granada, 1952.** Fecharía el poema hacia la segunda mitad del siglo XIV. No se ha abierto, y por eso la obra queda sin fecha. Visto en: https://en.wikipedia.org/wiki/Poema_de_Yu%C3%A7uf, sin abrir el libro.
- **Ticknor, Historia de la literatura española, apéndices.** Ahí se imprimió primero, por la copia de Gayangos. Serviría para comprobar las palabras. Visto en: Janer, 1864, p. 413, nota 1.
