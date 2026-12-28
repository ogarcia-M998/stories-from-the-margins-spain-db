# Guarachas cubanas (1882), leídas enteras

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **De dónde salen las palabras:** de las imágenes del libro impreso en 1882. El texto por máquina no sirve desde la p. 17, porque las motas de la imagen lo estropean.
- **Qué hay:** las fichas de la obra en `works.json`, y cada canción desmontada en `sayings.json`: quién habla dentro de quién, qué dice, y si lo afirma, lo niega, lo pregunta o lo prohíbe ([docs/SAYINGS.es.md](../../docs/SAYINGS.es.md))
- **Confianza:** 94 en las palabras; 90 en quién habla y de quién; 75 en los resúmenes y en las lecturas

El libro tiene 96 canciones. Entran las 38 que nombran o muestran a alguien de un grupo señalado, y se desmontaron en la misma lectura. **Nadie de aquí es una persona de la base** ([docs/WORKS.es.md](../../docs/WORKS.es.md)).

## Por qué este libro

Casi todas las obras del siglo XIX que tiene la base sobre personas negras hablan de la esclavitud. Aquí no se la nombra ni una vez en las canciones leídas. Se eligió por la fecha y el asunto, y no por si habla bien o mal.

## Avisos

- **Las palabras de color no separan a las personas.** A la misma Rosa se le dice «mulata» y «mi negra» en un solo estribillo (p. 65). En «¡Tú no va á queré!» pasa algo parecido (p. 90), pero podrían ser dos mujeres.
- **«China», «chinita» y «chinitica» se dicen con cariño a mujeres a las que también se llama prieta, mulata o negrita** (pp. 6, 30, 50, 58). No se ha puesto a ninguna en el grupo de la gente de China. En «Los chinos» (p. 7) sí se habla de quienes vienen de Cantón.
- **«Prieta» y «morena» van con el grupo de los dichos negros**, como en otras obras de la base, aunque la palabra «negra» no salga en esos versos. Es una lectura.
- **«Trigueña»** es una palabra de color que no tiene grupo propio. Va en «otro origen o color dicho», y solo en una canción. También la dicen «Los músicos viejos» (p. 16), «¡Candela!» (p. 22), «¡Caca, nené!» (p. 53), «El eco y la rumba» (p. 97) y «Tú eres la flor» (p. 103).
- **«Congo»** no se explica. Se ha puesto como origen dicho, y no como negro.
- **«Negrito»** puede ser solo cariño en «¿Caigo ó no caigo?» (p. 56). Queda anotada la duda.
- **El «fambá»** sale en tres canciones, con altar, insignias y palabras en cursiva. El libro no dice qué es ni cómo se llaman los suyos, y no se les ha puesto grupo.
- **De quien canta casi nunca se sabe el sexo.** Solo se pone cuando los versos lo dicen («Marinero fuí», «muerto de amor», «medio ciego», «errante trovador»).

## Cómo define a cada grupo

- **A la mulata, por cómo la desean.** Es azúcar, fuego, pan caliente, jalea, canela y «un potosí». Se la alaba en casi todas, y casi siempre como cosa que se come, se compra o se tiene. Cuando canta ella misma dice lo mismo de sí, y añade que no se rían de ella (p. 5).
- **A la negra, por el baile, el barrio y la ropa.** El Manglar, la manta terciada, las argollas de plata, las medias de colores. A María Belén, que fue la reina, la canción le dice que «ya no vale nada» (p. 80).
- **Al negro valiente, por la navaja.** Candela y José Caliente se presentan solos y presumen. La canción está con ellos contra quienes los quieren prender (pp. 58, 78).
- **Al negro que quiere a una mujer, por los labios.** «Tú eres un negro bembón, y yo soy mejor que tú» (p. 13). Es ella quien lo dice, y el libro no dice de qué color es ella.
- **Al que trabaja, por su pregón.** El cochero, el jardinero, el vendedor de maní. El jardinero dice «negro» de sí tres veces, siempre con orgullo (p. 93).
- **A los chinos, por la comida, el opio y vivir juntos.** Dan dinero y se dejan engañar. Quien se casa con uno se vuelve amarilla y no tiene amor propio. «¿Casita pa el chino no hay...?» (p. 7).
- **A la pareja de blanco y negra, por la mezcla.** Son arroz con frijoles, y casarse así es «barbarie» (p. 81).
- **Al pobre, por la borrachera.** Del rico que bebe dicen que está alegre, y del pobre, que va borracho (p. 82).

## Lo que juzgaron dos lectores

El segundo lector, en el hilo del análisis del discurso, leyó las mismas fichas sin ver las respuestas del primero. Los dos son el mismo modelo de IA, así que coincidir prueba poco.

| Qué se juzga | Coinciden | De |
| --- | --- | --- |
| Sexo | 75 | 80 |
| Rango | 76 | 80 |
| De qué vive | 75 | 80 |
| Si cambia a lo largo de la canción | 80 | 80 |
| Cómo lo trata la canción | 25 | 33 |
| Qué poder tiene quien habla sobre aquellos de quienes habla | 95 | 102 |
| Si las palabras hablan a favor o en contra | 86 | 102 |
| El poder, en las frases sueltas con una idea | 31 | 34 |
| A favor o en contra, en las frases sueltas con una idea | 31 | 34 |

Las diferencias se resolvieron con las reglas y no por quién leyó primero. En `sayings.json` quedan las dos lecturas de los juicios y la razón.

- **Los requiebros sin alabanza.** «Dame tu sonrisa», «Zapatos de punta dura, mulata, te compraré», «Siempre á mi lado yo te tendré», «Ven, ven, mulatica mía», «Dame un beso, mulata» y otros. El primero los puso a favor. Se siguió al segundo: piden u ofrecen algo y no la alaban.
- **Quien solo canta su parte de un galanteo** (Lucía, la negrita y el negrito de «La Belén», el mulato de «¡Wamba!»). Se siguió al segundo: la canción no los alaba ni los culpa.
- **«La mulata es como el pan; se debe comer caliente».** El primero puso mezclado y el segundo en contra, con la duda de que se dice como alabanza. Se siguió al segundo: es comida que fría no vale nada. Las alabanzas de la misma canción están en otros versos, y los dos las leyeron a favor.
- **Tomasa y Rosa.** El primero puso mezclado, porque también son un peligro. Se siguió al segundo: la canción las admira, y el peligro es lo que siente quien canta.
- **Candela y José Caliente.** El segundo puso mezclado, con la duda de que las bravatas sean una broma. Se dejó bien: la canción llama bueno a Candela y se pone de su lado, y contra José no sale nadie.
- **José, el de «¿Caigo ó no caigo?».** Se siguió al segundo: la canción se ríe de él.
- **«¿CASITA PA EL CHINO NO HAY...?»** El primero lo leyó como burla del habla. Se siguió al segundo: es una pregunta, y la burla es posible, pero no segura.
- **«Tú serás mi bien amado, yo tu mulato seré».** El segundo no vio alabanza. Se dejó a favor: toma el nombre para sí y lo ofrece con gusto.
- **«Es la reina del fambá».** Se dejó que quien lo dice está al lado de ella: son palabras de los hombres del Manglar.
- **«¡BORRACHO VÁ!»** Se dejó sin decir el poder: es lo que dice la gente, sin nombrarla.
- **Los estribillos y la voz que cuenta «El agiaco».** El primero los puso como personas sin datos. Se siguió al segundo: son la voz de la canción.
- **Quien canta «Los rumberos».** El segundo vio un cantor de oficio en «errante trovador». Se dejó sin decir: puede ser solo una manera de hablar.
- **El coro de «La Belén».** Se dejó sin decir de qué vive: los cantadores pueden cantar por gusto.

Además, el segundo lector desmontó desde cero ocho canciones de treinta y ocho, sacadas a suerte. De ahí se añadieron cosas que faltaban: los viajes y la plata que pide el calesero, y que llama a la mujer «negrita santa»; el tropezón y el baile con Juan de Dios; que nadie se planta delante de Tomasa y Rosa; que todas se rinden a Candela y el rival se va; la sal, la cintura y el corazón de la negrita del Manglar; que quien masca vidrio se cuenta entre ricos y pobres; lo que María guarda para quien canta; y que el hombre baila y muere gozando.
## La ficha de la biblioteca digital, copiada (abierta el 28 de diciembre de 2026)

- identifier: guarachascubana00unkngoog
- title: Guarachas cubanas, curiosa recopilación desde las más antiguas hasta las más ...
- date: 1882
- publisher: La Principal
- description: Book digitized by Google from the library of the University of Wisconsin - Madison and uploaded to the Internet Archive by user tpb.
- language: Spanish
- contributor: University of Wisconsin - Madison
- sponsor: Google
- collection: americana
- imagecount: 170
- ppi: 600
- identifier-ark: ark:/13960/t9w09jh22
- publicdate: 2009-07-25 06:41:38
- source: http://books.google.com/books?id=aC1HAAAAMAAJ&oe=UTF-8

Son 170 imágenes, y la imagen lleva el número de la página más siete. Las canciones ocupan las pp. 5-105, y el índice va detrás (imágenes 114-116). La última hoja anuncia la librería La Principal, de José Gutiérrez, en la Plaza del Vapor de La Habana. Las imágenes 117 y 119-140 están en blanco o son la cubierta. De la 141 a la 170 no se han abierto.

## Quién firma cada canción de las que entran

| Página | Canción | Firma |
| --- | --- | --- |
| p. 5 | La mulata | A. O. Hallorans |
| p. 6 | Tus lunares | sin firma o con asteriscos |
| p. 7 | Los chinos | R. L. |
| p. 10 | La danza | G. R., según el índice |
| p. 13 | El agiaco | R. C. |
| p. 30 | Chambicú | C. V. |
| p. 31 | El fambá | sin firma o con asteriscos |
| p. 38 | Los caleseros | Manuel García |
| p. 41 | La villa de las lomas | sin firma o con asteriscos |
| p. 44 | El infanzón | J. M. P. |
| p. 45 | Las calabazas | A. D. |
| p. 48 | ¡Caliente el maní totá! | U. |
| p. 50 | ¡Que te vaya bien, chinita! | Francisco Fernández |
| p. 54 | Las negras Tomasa y Rosa | A. O-Hallorans |
| p. 55 | ¡Suelta el peso, que es del rancho! | sin firma o con asteriscos |
| p. 56 | ¿Caigo ó no caigo? | F. V. |
| p. 58 | El negro bueno | F. V. Ramírez |
| p. 60 | El negro Rafael | sin firma o con asteriscos |
| p. 64 | La mulata (p. 64) | sin firma o con asteriscos |
| p. 65 | La mulata Rosa | Santiago Zamora |
| p. 78 | El negro José Caliente | sin firma o con asteriscos |
| p. 79 | La negrita del Manglar | J. P. |
| p. 80 | María Belén | L. S. |
| p. 81 | Arroz con frijoles | E. G. |
| p. 82 | El masca-vidrio | R. C. |
| p. 86 | El tabaquero | E. B. |
| p. 89 | Los ojos de mi trigueña | O. D. G. |
| p. 90 | ¡Tú no va á queré! | F. V. |
| p. 92 | Los rumberos | sin firma o con asteriscos |
| p. 93 | Los jardineros | sin firma o con asteriscos |
| p. 94 | La figurina | sin firma o con asteriscos |
| p. 95 | La María | sin firma o con asteriscos |
| p. 96 | Los ayes del alma | sin firma o con asteriscos |
| p. 98 | La Belén | sin firma o con asteriscos |
| p. 100 | ¡Wamba! | F. V. R. |
| p. 101 | La mulata bailadora | J. T. |
| p. 102 | Las plumas de tu sombrero | sin firma o con asteriscos |
| p. 104 | La Belencita | I. G. |

## Cómo se copia

Se guarda la ortografía del libro. No se copian la palabra ESTRIBILLO, la cursiva ni los adornos. Donde se saltan versos va [...]. Los puntos suspensivos llevan los que pone el libro. En la segunda parte de «El fambá» hay dos palabras en cursiva que las motas no dejan leer bien: una parece «ñán» y otra «betangó». No se han copiado como pasaje.

## Lo que se cuenta, por escenas

1. **La mulata y los blanquitos (p. 5).** Una mulata cuenta que los blancos la requiebran, que da media vuelta y quedan presos, y que por ella no quieren a las blancas.
2. **No hay casa para el chino (p. 7).** Los chinos llegan de Cantón y viven juntos. La guaracha pregunta si no hay casita para el chino, y el pobre chino se va.
3. **El agiaco (p. 13).** Un hombre ofrece a una mujer un agiaco. Ella lo llama «negro bembón», lo amenaza con pegarle y lo echa.
4. **El cuarto del fambá (p. 31).** Alguien enseña lo que hay en un cuarto con altar y amenaza de muerte a quien no respete.
5. **El viaje en simona (p. 38).** Un calesero lleva a una mujer a su puerta por una peseta y se va cantando.
6. **El congo Quiñones vende maní (p. 48).** Alguien llama al vendedor para que cene su Prieta, le compra dos reales de chicharrones y lo deja seguir.
7. **Tomasa y Rosa pasean (p. 54).** Dos mujeres del manglar salen a paseo y nadie se les planta delante.
8. **El peso del rancho (p. 55).** Un soldado exige a Canuta un peso. Ella dice que no lo da, y al final que lo coja. Quien lo cuenta no entiende por qué riñen.
9. **Quieren prender a Candela (pp. 58-59).** Al «negro bueno» lo quieren prender, pero nadie se acerca, porque pueden salir heridos.
10. **El negro Rafael vende (p. 60).** Un vendedor ofrece un repollo, tasajo, un malayo y plátano asado. El estribillo se burla de él.
11. **José Caliente se ofrece a pelear (p. 78).** Reta a cualquiera. No se presenta nadie, y se va a enamorar.
12. **La vejez de María Belén (p. 80).** Antes los hombres del Manglar se rendían a ella. Hoy vive desesperada.
13. **Una boda entre blanco y negra (p. 81).** Se casaron hace un mes. La canción los llama arroz con frijoles y dice que es una barbarie.
14. **El dúo de la Belén (pp. 98-99).** Un tenor pide a una tiple que viva con él. A ella le gusta su canto, y le echa en falta en el fambá. Él dice que no entra allí.
15. **La mulata bailadora llama a su pareja (p. 101).** El que baila con Rosa se descuida y pierde el compás. Ella le dice que entre, y él vuelve a bailar.

## Lo que no tiene campo todavía

- **Lugares de los cantos:** el Manglar (pp. 58, 79, 80, 104), el manglar con minúscula (p. 54), Monserrate, la Punta y Belén (p. 58), la Punta y el Arsenal (p. 103), la Chorrera (pp. 23, 64), el Horcón (p. 95), la calle de Escobar (p. 67), la Trocha (p. 62), Cayo-Hueso (p. 68), el Yumurí (p. 76), el placer (p. 55).
- **La ropa:** el malacó (p. 5), la bata (pp. 41, 54, 80), el pañuelo en la cabeza y las medias de color (p. 79), las argollas de plata y la manta terciada (p. 54), los zapatos de punta dura (p. 41).
- **La comida:** el agiaco con tortas de cusubé y plátano (p. 13), chicharrones y maní (p. 48), tasajo frito y plátano asado (pp. 60, 86), arroz con frijoles (p. 81).
- **Los precios:** una peseta por el viaje en coche (p. 38) y otra para la cena (p. 48), dos reales de chicharrones (p. 48), un peso del rancho (p. 55), trescientos tabacos de nueve a tres (p. 86).
- **Las palabras del fambá:** encorocos, cuero (p. 31), moruá (p. 98).
- **Otra manera de hablar, escrita como suena:** «¡Quién llama mí!» (p. 48), «Por qué probá la función» (p. 55), «tú no va á queré» (p. 90), «¿Casita pa el chino no hay...?» (p. 7).
- **Los tambores**, el danzón, la danza, el minué y la rumba.
- **«Cimarrona»:** en «La guajira» (p. 18) se le dice a una muchacha del campo que huye de quien la quiere: «¡Tan cimarrona / Mujer no vi!». No se le ha puesto grupo.

## Lo que se vio y no se copió

- **«Los carniceros» (p. 91)** lleva una nota del libro: a pesar de ser tan malos los versos, la música es deliciosa, y ese defecto lo tienen la mayoría.
- **«¡Aguanta, Perico, aguanta!» (p. 32):** a Perico su mujer lo llama borrico y cara de mico. No se dice de qué grupo es.
- **«¡Huye, Filomena!» (p. 46):** el celador va a coger a una mujer, y quien canta le pide que se deje de brujerías.
- **«El vividor» (p. 57), «Los ingleses» (p. 51) y «Los usureros» (p. 49)** hablan de deudas y prestamistas, sin grupo.
- **«La ciguatera» (p. 77)** cuenta de un jorobado que comió pescado malo. **«Tus ojos» (p. 61)** compara al amante con un mendigo errante. En las dos es una mención de paso.
- **«Las viejas» (p. 43), «Las beatas» (p. 63) y «La viuda» (p. 15)** se burlan de mujeres mayores, devotas o viudas.
- **«El zapateo» (p. 11) y «El plátano del Perú» (p. 17)** hablan de guajiros y de una jíbara, que no son un grupo de la base.
- El resto son canciones de amor, de comida o de fiestas, sin nadie de un grupo señalado.

## Lo que no se ha visto

- «El alacrán» (p. 33), de C. V. según el índice: la imagen 40 salió movida y solo se ven los primeros signos de algunas líneas.
- La mayor parte de «La danza» (p. 10) y algún verso de «El gato» (p. 9), tapados por trozos de otras hojas.
- La primera edición, y la música.
- Ningún estudio sobre la guaracha.

## Las palabras copiadas

**`gc-la-mulata`**, p. 5, imagen 12

```
Yo soy la Reina de las mujeres
En esta tierra de promisión;
Yo soy de azúcar, yo soy de fuego,
Yo soy la llave del corazón.
No sé lo que tengo aquí,
Ni lo que me da;
¡Ay! ¡Ay! ¡Ay! ¡Ay!
No tiene cura mi enfermedad.
Si algún blanquito me dice:
«Mulata santa, te quiero yo,»
Doy media vuelta y me queda preso
En las varillas del malacó.
Yo soy la causa de que los hombres
Á las blanquitas no den amor,
Porque se mueren por mis pedazos,
Y los derrito con mi calor.
Yo soy de azúcar, yo soy de fuego,
Si corresponden á mi pasión;
Pero si quieren de mí burlarse,
Furiosa rujo como un león.
```

**`gc-tus-lunares`**, p. 6, imagen 13

```
Ese lunar que tienes
Junto á la ceja, bella Lucía,
No se lo des á nadie,
Prieta querida, que es cosa mía.
Cada vez que considero
Y vuelvo á considerar....
¡Ay, sí! ¡Ay, no!
¡Já, já! ¡Qué risa me da!
El otro lunar que brilla,
Chinita mía, junto á tu boca,
No se lo des á nadie,
Paloma mía, que á mí me toca
```

**`gc-los-chinos`**, p. 7, imagen 14

```
Verás á todos los chinos,
Cuando vienen de Cantón,
Comer arroz con palitos,
Y vivir en reunión.
Aquí canto esta guaracha,
Mi vida, por divertirte:
Contesta con LA MULATA,
Que me consuela al oirte
¿CASITA PA EL CHINO NO HAY...?
¡Capitán, capitán, capitán!
El pobre chino se va.
Si te casas con un chino
Has de comer cundiamor,
Y tu rostro peregrino
Amarillo se pondrá.
Muchas quieren á los chinos,
Y se dejan camelar,
Porque dan mucho dinero
Y se dejan engañar.
Pero no tiene amor propio
La que á un chino quiere amar,
Porque el chino fuma opio
Y molesta á los demás.
```

**`gc-la-danza`**, p. 10, imagen 17

```
En la escuelita,
Para bailar,
Mi mulatica
Siempre es.... ¡la mar!
```

**`gc-el-agiaco`**, p. 13, imagen 20

```
Te he visto en la bodega
Tomando la mañana;
Te vi en una refriega
Saltar como una rana.
Caramelito de miel,
Panalito de mi amor,
Es tu boca dulce flor,
Perfumada cual clavel.
—Tú eres un negro bembón,
Y yo soy mejor que tú;
Si te pego un bofetón
Te hago bailar el Mambrú.
—Sazonado con primor
Un agiaco te daré,
Con tortas de cusubé
Y plátano del mejor.
—Váyase el negro bembón;
Yo no lo querré jamás;
No me mortifique más
Con su loca pretensión.
```

**`gc-chambicu`**, p. 30, imagen 37

```
Cuando chiquitico
Marinero fuí,
Y al subir á un palo
Un pié me rompí.
[...]
¡Oh, Juana Chambicú!
Mulata de mi vida
¡Quién fuera como tú!
Ven conmigo, china;
Yo te cuidaré,
Y un pájaro lindo
Te regalaré.
Dame tu sonrisa,
Mulata, por Dios,
Y verás qué gusto
Tendremos los dos.
```

**`gc-el-famba`**, p. 31, imagen 38

```
El que venga á inspeccionarlo,
Solamente encontrará
Los sacos, cañas y gallos
En el cuarto del fambá.
Y en el altar
Nuestras insignias
Podrá mirar.
Si quieren de mí burlarse,
Vengan cuatro, que son pocos,
Que ya pueden apretarse
Conmigo los encorocos.
El que se haga paluchero,
Al punto lo enterrarán,
Porque yo le doy el cuero
```

**`gc-el-famba-2`**, p. 31, imagen 38

```
Vamos, negros, no se metan;
Que de los sitios soy yo,
Y mueren si no respetan
```

**`gc-los-caleseros`**, p. 38, imagen 45

```
Del trote suave de mi jamelgo
Al cielo santo voy á implorar,
Desciendan viajes del firmamento;
Suene la plata, vuelva á sonar.
En mi simona, blandos cojines,
Negrita santa, ves, para ti,
Donde te llevo muy sentadita,
Si una peseta sueltas aquí.
Llego á tu puerta, te dejo en ella,
Sueno la cuarta, vuelvo á marchar,
Y canto al mundo, porque comprenda
Que goza el negro con manejar.
```

**`gc-la-villa-de-las-lomas`**, p. 41, imagen 48

```
Mulata santa,
Ponte una bata,
Y asómate á la ventana
A escuchar mi serenata.
¡Adiós, nené!
¡Qué lindo pié!
Zapatos de punta dura,
Mulata, te compraré.
```

**`gc-el-infanzon`**, p. 44, imagen 51

```
¡Qué bueno es
Bailar así,
Mulata! ¿Ves
Qué sabroso tropezón
Damos con el infanzón?
Ven, y alegres bailaremos
Con Juan de Dios,
Y allí nos divertiremos
Mucho los dos.
Tú que tienes la cintura
Flexible así,
La reina de la hermosura
Serás allí.
```

**`gc-las-calabazas`**, p. 45, imagen 52

```
Calabazas por millones
Todas las niñas me dan:
Que deje los pantalones
Al fin me conseguirán.
[...]
Si á una viuda me declaro,
Recibo unas cuantas más:
Tal vez sea mi figura
La estampa de Satanás.
Blancas, negras y mulatas,
Todas lo mismo me dan;
Si siguen de esta manera,
En el parque no cabrán.
```

**`gc-congo-quinones`**, p. 48, imagen 55

```
Ya viene el congo Quiñones,
Pronto se va,
Vendiendo con chicharrones
¡Maní totá!
Y en su pregón
Diciendo va:
¡Calientes los chicharrones!
¡Caliente el maní totá!
Si tú quieres cenar, Prieta,
Lo llamaré;
Aquí tengo una peseta
Que gastaré.
—¡Ven acá, congo Quiñones!
—¡Quién llama mí!
—Dos reales de chicharrones,
Echame aquí.
Déjalo que siga andando;
¡Qué alegre va!
Escúchalo pregonando:
—¡Maní totá!
```

**`gc-que-te-vaya-bien`**, p. 50, imagen 57

```
Adiós, negrita de fuego,
Que armando vas tanto embrollo:
Me has dejado medio ciego
Con ese sígueme pollo.
Si no me miras, ni se necesita,
Aprisita.
¡Que te vaya bien, chinita!
Ve con Dios, ve con Dios;
Eso lo esperaba yo.
Siga el tren, siga el tren;
China, que te vaya bien.
Si porque te crees candela
Piensas ¡ay! que me sofocas,
Ya yo salí de la escuela;
Por lo tanto, te equivocas.
```

**`gc-tomasa-y-rosa`**, p. 54, imagen 61

```
Las negras Tomasa y Rosa
Nacieron en el manglar;
Cuando se tercian la manta,
Nadie las puede tachar.
¡Vayan dos negritas!
De la pipa son:
Cuidado, mi hermano,
Con un resbalón.
Para el que las mire
No haya piedad;
Y si se descuida....
¡No hay novedad!
Cuando arrastran la chancleta
Y á un lado tercian la manta,
Nadie delante se planta,
Porque pierde la chabeta.
Cuando salen á paseo,
Cautivan los corazones;
Si yo alguna vez las veo,
Me dan malas tentaciones.
Con sus argollas de plata
Y sus medias de colores,
Si se ponen una bata....
¡Ay, Dios mío, qué sudores!
```

**`gc-suelta-el-peso`**, p. 55, imagen 62

```
Al cruzar por el placer
Me encontré con la disputa
De la morena Canuta,
Un soldado y un furriel.
Ella le dijo al soldado:
—¡No doy el peso, don Pancho!
Y él le contestó enfadado:
—¡Ea, morena!
Suelta el peso, que es del rancho.
Yo no supe cuál sería
La causa de la cuestión;
Sólo sé que ella decía:
«Por qué probá la función.»
—Morena, si no das eso....
—Cójaselo usted, don Pancho.—
Cogiendo el soldado el peso,
Se largó á comprar el rancho.
```

**`gc-caigo-o-no-caigo`**, p. 56, imagen 63

```
Hay una niña en mi casa,
Que cada vez que me ve
Me deja tan confundido,
Que no sé lo que me haré.
[...]
Cuando la niña va á misa,
Siempre me dice: «José,
Negrito, no te hagas bobo;
Algún día has de caer.»
Ayer, cuando ella salía,
La seguí; pero taimada
Me dijo: «Voy mejor sola
Que no mal acompañada.»
```

**`gc-el-negro-bueno`**, p. 58, imagen 65

```
Aquí ha llegado Candela,
Negrito de rompe y raja,
Que con el cuchillo vuela,
Y corta con la navaja.
¡Ay! ¡Ay! ¡Ay! ¡Ay!
Vamos á ver
¡Ay! chinitica,
¿Qué vamos á hacer?
Si al negro bueno
Lo quieren prender;
Al negro bueno
Quieren desgraciar;
Pero ninguno
Se quiere atracar,
Porque si tira
Se puede clavar.
Del Manglar al Monserrate,
Y de la Punta á Belén,
Todas doblan el petate
Si toco yo á somatén.
Donde se planta Candela
No hay negra que se resista;
Y si algún rival la cela,
Al momento vende lista.
```

**`gc-el-negro-bueno-2`**, p. 59, imagen 66

```
Candela no se rebaja
A ningún negro valiente;
En sacando la navaja,
No hay nadie que se presente.
```

**`gc-el-negro-rafael`**, p. 60, imagen 67

```
No hay quien me quiera coger
Este repollo,
Que es muy bueno para hacer
Arroz con pollo.
Mentira que no tiene nada
Este negro Rafael;
Con tantos hijos que tiene,
Pero que ninguno es de él.
Mentira que no tiene nada
Este negro cabezón;
Por donde quiera que va,
Es una revolución.
Señores, ¿quieren comprar
Este tasajo,
Que es muy bueno para estar
Frito con ajo?
```

**`gc-como-el-pan`**, p. 64, imagen 71

```
Quiéreme, china,
Tan sandunguera,
Y yo te llevo
A la Chorrera.
La mulata es como el pan;
Se debe comer caliente;
Que en dejándola enfriar,
Ni el diablo le mete el diente.
Es más dulce que el azúcar
Cuando quiere una mulata;
Entre todas las mujeres,
Sin duda es la flor y nata.
Es un sabroso bocado
De jalea y panetela:
El que no la haya probado
No sabe lo que es.... candela.
```

**`gc-la-mulata-rosa`**, p. 65, imagen 72

```
No hay mulata más hermosa,
Más pilla y más sandunguera,
Ni que tenga en la cadera
Más azúcar que mi Rosa.
Esto es candela,
Esto es primor:
No hay en la escuela
Otra mejor:
Pero ¡ay, mulata!
¡Válgame Dios!
Todos te buscan,
Incluso yo;
Porque mi negra
Es el terror.
Si revuelve la cintura
Y baila poquito á poco,
Deja al compañero loco,
Y pierde hasta la figura.
Hay una aquí que pregona
(Que en el comercio campea)
Que se vuelve su persona
Una pasta de jalea.
Hasta á los muertos da vida
Tan sólo con su calor.
¡Ay, Rosa, Rosa querida,
Dame, por piedad, tu amor!
```

**`gc-jose-caliente`**, p. 78, imagen 85

```
Al negro José Caliente
Nadie lo puede tachar;
Quien quiera que se presente,
Lo rajo por la mitad.
Mi nombre asusta á la gente
Si lo llego á pronunciar:
Donde se planta Caliente
No hay quien se atreva á chistar.
Los hombres me tienen miedo,
Y las mujeres amor;
Probar al momento puedo
A cualquiera mi valor.
Si algún negro parejero
Quiere conmigo pelear,
Al punto le doy el cuero
Y me voy á refrescar.
Aquí está José Caliente.
Dispuesto para luchar:
¿No hay nadie que se presente?
Pues me voy á enamorar.
```

**`gc-negrita-del-manglar`**, p. 79, imagen 86

```
Á mí me llaman los hombres
Por mi sandunguera sal,
Además de muchos nombres,
«La negrita del Manglar.»
Yo soy de azúcar
Para querer,
Y soy de fuego
Para el placer.
Vengan, vengan á mirar
La negrita del Manglar.
Un pañuelo en la cabeza
Y unas medias de color,
No hay otra de más belleza
Lo lleve con más primor.
Es flexible mi cintura,
Mi corazón un volcán;
Por mi preciosa figura
Cuántos ¡ay! suspirarán.
Son las negras parejeras
Si me quieren imitar,
Porque no pueden ligeras,
Como yo, revolotear.
```

**`gc-maria-belen`**, p. 80, imagen 87

```
La negra María Belén
Dice que fué seductora,
Y sin rival bailadora
De danzas y de minué.
Y hoy vive desesperada
Porque ya no vale nada.
Al ponerse ella una bata
Y un pañolito en la sien,
Era la negra más sata
La negra María Belén.
Á su antojo se rendían
Los chéveres del Manglar,
Y entusiastas repetían
«Es la reina del fambá.»
Su cintura era chiquita,
De azuquítar su mirar;
Era, en fin, una negrita
De candelita no más.
```

**`gc-arroz-con-frijoles`**, p. 81, imagen 88

```
Un blanco con una negra
Se casaron hace un mes:
El marido tiene suegra,
Y creo que bruja es.
Tiene tres bemoles
Pareja tal,
Que arroz con frijoles
Suelen llamar.
El arroz es el marido,
Los frijoles la mujer;
Pronto será convertido
En chocolate el pastel.
Chocolate colorado,
No hay duda que así será.
¡Matrimonio afortunado!
¡Cuánta mescolanza habrá!
Cómo los dos se casaron
Yo no puedo comprender....
Sin duda que se avidriaron
Para tal barbarie hacer.
```

**`gc-el-masca-vidrio`**, p. 82, imagen 89

```
Ricos y pobres,
Como yo soy,
Todos, señores,
Lo mascan hoy.
Del rico dicen:
¡QUÉ ALEGRE ESTÁ!
Y del que es pobre:
¡BORRACHO VÁ!
Pero que diga cualquiera
Si todo no es borrachera.
```

**`gc-el-tabaquero`**, p. 86, imagen 93

```
Ya ves, mulata,
Que con agrado,
Siempre á mi lado
Yo te tendré.
Tasajo frito,
Plátano asado,
Es el bocado
Que te daré.
Al hacer una perilla
No hay quien me pueda igualar;
Para mí es cosa sencilla,
Y para otros.... ¡la mar!
Sepan esos malos tacos
Que me tienen interés,
Que hago trescientos tabacos
Desde las nueve á las tres.
Ven, pues, mulata querida,
De mi dicha á disfrutar,
Y pasaremos la vida
En delicioso gozar.
```

**`gc-mi-triguena`**, p. 89, imagen 96

```
Los ojos de mi trigueña
Me tienen muerto de amor;
Si ella mi pasión desdeña,
He de morir de dolor.
¡Oh! dame, cándida flor,
Una mirada de amor.
```

**`gc-tu-no-va-a-quere`**, p. 90, imagen 97

```
Al disipar mis enojos
Siente el alma gran placer,
Y cuando quiero endulzarme....
¡Negra, tú no va á queré!
Los ojos de mi mulata
Luceros del alma son;
Al fulgor de sus destellos
Se inspira mi corazón.
Cuando mueve la cintura
Se aumenta mi padecer,
Y es porque si quiero fuego....
¡Negra, tú no va á queré!
```

**`gc-los-rumberos`**, p. 92, imagen 99

```
Para complacerte, negra,
Vengo á cantar con placer,
Despierta, prenda querida:
Oyeme, pues.
```

**`gc-los-rumberos-2`**, p. 92, imagen 99

```
Oye, prieta, los acentos
De este errante trovador
Que viene de tierra adentro
Abrasado por tu amor.
```

**`gc-los-jardineros`**, p. 93, imagen 100

```
Yo soy el jardinero
Que vengo á regar flores;
Escucha los amores
Del negro guarachero.
Todos mueren de placer
En oyéndome cantar;
Que siga la guaracha,
Que ya no hay novedad:
Aquí están los negritos
Cantando á la amistad.
Aquí traigo una flor
Que sabe á panetela;
Soy negro de candela
En cuanto siento amor.
Oye mi dulce acento,
Precioso serafín;
Amores por ti siento;
Ven para mi jardín.
```

**`gc-la-figurina`**, p. 94, imagen 101

```
Mulatica revolcona,
¿A quién esperando estás?
Vuelve hacia mí tu persona,
Y dame un beso no más.
Linda mulata
Miro en la esquina;
¡Qué sandunguera!
¡Qué figurina!
El color tiene
Cual la canela
Dicen sus ojos
Que es de candela.
Su rizado pelo
¡Qué retinto es,
Y qué chiquitico
Su bonito pié!
Su mano es pequeña,
Su cintura.... así:
Hermosa mulata;
Vale un potosí.
```

**`gc-la-maria`**, p. 95, imagen 102

```
Yo tengo una mulata
Que es la flor,
Que se llama María,
Y es mi ilusión.
Tiene para mí su boca,
Tiene para mí su faz,
Tiene para mí sus ojos....
Y todito lo demás.
Es la reina María
Del Horcón;
Por mí solo palpita
Su corazón.
```

**`gc-los-ayes-del-alma`**, p. 96, imagen 103

```
Ven, ven, mulatica mía;
Vente conmigo á gozar;
Ven, ven, á pasar un día
En una rumba sin par.
¡Ay! ¡Ay! Me dices que no,
¡Ay! ¡Ay! No puedo salir;
¡Ay! ¡Ay! Te respondo yo:
¡Ay! ¡Ay! Sí puedes venir.
```

**`gc-la-belen`**, p. 98, imagen 105

```
CORO.
Cantadores, á cantar;
Esta noche sí
Vamos á gozar.
Repiquen los tambores;
Cantemos con primor.
TENOR.
¿Qué tienes tú, mi negrita,
Que siempre te he de encontrar?
Ven, para que no me busques,
A vivir con tu moruá.
TIPLE.
Me entusiasma este negrito
Con su modo de cantar;
Y eso que yo no lo he visto
Revoloteando el fambá.
```

**`gc-la-belen-2`**, p. 99, imagen 106

```
TENOR.
Escúchame, mi negrita;
Yo no entro en tu fambá;
Si tú me quieres querer,
¡Ya verás!
```

**`gc-wamba`**, p. 100, imagen 107

```
¡Ay! Dame un beso, mulata,
Con tus labios de coral,
Que suspirando á tu lado
Puedes el bien disfrutar.
La pelota ¡qué pelota!
Que dentro mi pecho está....
Vámonos juntos al cielo,
Y sabrás lo que es ¡la mar!
Ven á vivir á mi lado;
Gozaremos del placer;
Tú serás mi bien amado,
Yo tu mulato seré.
```

**`gc-la-mulata-bailadora`**, p. 101, imagen 108

```
¡Ay! ¡Qué mulata, la bella Rosa!
¡Ay! ¡Cómo baila, válgame Dios!
¡Ay! ¡Caballero, si usted la viera,
Con qué sandunga y con qué primor!
```

**`gc-la-mulata-bailadora-2`**, p. 101, imagen 108

```
Si el compañero no es hombre listo,
Y se descuida, y pierde el compás,
Ella lo llama, y le dice: «¡Entra!»
Y él, poco á poco, bailando va.
Ella lo llama y lo vuelve loco;
Ella lo mata con su bailar;
El que no es bobo deja matarse,
Porque al morirse gozando va.
```

**`gc-las-plumas`**, p. 102, imagen 109

```
Tú no ves, mi Prieta, no.
¡Sufro tanto por tu amor!
```

**`gc-las-plumas-2`**, p. 102, imagen 109

```
Esas plumas, dulce bien,
Son negras como tus ojos;
Calma, Prieta, tus enojos;
Gozaremos de un edén.
```

**`gc-la-belencita`**, p. 104, imagen 111

```
Aquí está la mulatica
Más sabrosa y sandunguera
Que tiene la Habana entera,
Y que mata con mirar.
Dame, sí, de tu amor
Una prueba, un millón,
Que mitigue la pena
A mi fiel corazón.
Es la mulata más bella
Que ha nacido en el Manglar;
Siempre seguiré su huella,
Siempre la tengo que amar.
Al verla tan sandunguera,
No sé lo que siento aquí;
Por ella mi vida diera....
Mulata, dime que sí.
```

## Pistas

- **La primera edición de «Guarachas cubanas».** Diría cuáles son las veinte canciones añadidas en 1882. Visto en: la portada de la segunda edición.
- **Quiénes eran los que se reunían en el «fambá».** Tres canciones lo nombran («El fambá», «María Belén» y «La Belén») con un altar, insignias y palabras que el libro pone en cursiva, y ninguna lo explica. Visto en: pp. 31, 80 y 98-99 de esta edición.
- **Papeles sobre chinos en La Habana hacia 1882 y las casas que se les negaban.** «Los chinos» pregunta si no hay casita para el chino. Un documento diría si pasaba. Visto en: p. 7 de esta edición.
