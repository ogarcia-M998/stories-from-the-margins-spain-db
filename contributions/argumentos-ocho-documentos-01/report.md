# Los argumentos de ocho documentos, 1511-1655

Este lote guarda las razones que ocho documentos dan a favor o en contra de personas a las que llaman gitanos, egipcianos, moriscos, berberiscos, vaqueros, indios, moros, negras o esclavos. Dice quién dio cada razón, en nombre de quién, con qué palabras y a qué contesta. No añade personas, acontecimientos ni etiquetas.

**Aprobado el 25 de diciembre de 2026** por el dueño del proyecto (ogarcia-M998). Las cuatro tablas no existían en la base cuando se escribió este informe. Los campos y las reglas están en [docs/ARGUMENTS.es.md](../../docs/ARGUMENTS.es.md).

## Qué hay

76 textos (ocasiones en que alguien habla), 365 argumentos, 363 enlaces entre un argumento y el que contesta, y 15 lecturas propuestas de lo que un argumento hace. Estas cifras dicen cuánto se ha recogido. No miden lo que se pensaba de nadie.

| Documento | Signatura | Argumentos | Transcripción y página del archivo |
|---|---|---|---|
| Isabel de Salamanca, 1511 | AGS, RGS, 1511-12, 384 | 19 | [pleitos-libertad-segovia-1511-1632-01](../pleitos-libertad-segovia-1511-1632-01/report.md) |
| Los egipcianos presos en las galizabras, 1545 | AGS, CCA, CED, 112 | 12 | [cedulas-gitanos-moriscos-1545-1592-01](../cedulas-gitanos-moriscos-1545-1592-01/report.md) |
| Los vaqueros contra el conde de Luna, 1527-1557 | ARCHV, Registro de Ejecutorias, caja 890,73 | 168 | [vaqueros-conde-luna-1527-1557-01](../vaqueros-conde-luna-1527-1557-01/report.md) |
| Alonso García y Francisco de Luna, 1576 | AGS, CCA, CED, 257 | 27 | [cedulas-gitanos-moriscos-1545-1592-01](../cedulas-gitanos-moriscos-1545-1592-01/report.md) |
| Los hermanos Bustamante, 1592 | AGS, CCA, CED, 162 | 10 | [cedulas-gitanos-moriscos-1545-1592-01](../cedulas-gitanos-moriscos-1545-1592-01/report.md) |
| Jorge de Soto y Francisco Hernández, 1595 | ARCHV, Registro de Ejecutorias, caja 1794,35 | 33 | [gitanos-mombeltran-1595-01](../gitanos-mombeltran-1595-01/report.md) |
| Catalina González, 1632 | ARCHV, Registro de Ejecutorias, caja 2574,20 | 64 | [pleitos-libertad-segovia-1511-1632-01](../pleitos-libertad-segovia-1511-1632-01/report.md) |
| Pedro de Mendoza, 1655 | AGI, FILIPINAS, 4, N.40 | 32 | [pedro-mendoza-jolo-1655-01](../pedro-mendoza-jolo-1655-01/report.md) |

## Cómo se ha hecho

1. **Dos lectores a ciegas.** Dos lectores de inteligencia artificial leyeron por separado seis documentos enteros (1511, 1545, 1576, 1592, 1632 y 1655) y seis imágenes del pleito de los vaqueros (4, 8, 9, 15, 17 y 23). Sus respuestas completas, sin cambiar, están en [blind-readings.jsonl](blind-readings.jsonl), en inglés.
2. **Una revisión.** Claude juntó las dos lecturas, decidió donde no coincidían y escribió las paráfrasis en español. Donde los lectores dieron otra clase, otro lado u otro valor de ‹aunque fuera›, las dos respuestas están en `differences` (20 casos).
3. **Una sola lectura.** El documento de 1595 y las demás imágenes del pleito de los vaqueros los leyó solo Claude. Por eso `found_by` es 1 en 148 de los 365 argumentos: ahí puede faltar algo.
4. **Una comprobación.** `tools/check_arguments.py` encuentra cada cita, letra por letra, en la transcripción de su imagen.

La primera prueba usaba una clase, ‹standing›, que mezclaba la condición de alguien con su derecho. Se separó en `status` y `right`, y Claude la repartió caso por caso. Los lectores no han comprobado ese reparto.

El dueño del proyecto aceptó las 15 lecturas en conjunto el 25 de diciembre de 2026, sin comentarlas una por una. Ninguna persona ha revisado todavía las paráfrasis.

## Una lectura corregida

En la imagen 12 del pleito de los vaqueros, el lote [vaqueros-conde-luna-1527-1557-01](../vaqueros-conde-luna-1527-1557-01/report.md) tenía una lectura que cambiaba el sentido de la sentencia de 1527.

- **Antes:** ‹e visto que quando entran en los dichos puertos, los que ansi ovieren de entrar, [ha de ser] mas de sus propios ganados, y quel que dexare de ir un año [no] aya caido de su derecho; y guardelos [guardandolos] otros usos que solian guardar en el dicho conçejo; con tanto que usen de los que aya fecho arrendamiento por los dichos pastos›
- **Ahora:** ‹atanto [?] que no metan en los dichos puertos, los que ansi ovieren de entrar, mas de sus propios ganados, y quel que dexare de ir un año aya caido de su derecho; y guarde los otros usos que solian guardar en el dicho conçejo; con tanto que no sean [?] de los que aya[n] fecho arrendamientos por los dichos pastos›

La imagen ampliada no pone ningún ‹no› delante de ‹aya caido›: lo habíamos supuesto nosotros, entre corchetes. El juez mandó que quien dejara de ir un año perdiera su derecho. Lo confirman la queja de los vaqueros (imagen 14: ‹ponerles pena ni limite que pasado un año›) y la defensa del conde (imagen 17: ‹de aquellos que dentro del año faltaron›). También cambia el final: el juez deja fuera a los que hubieran hecho arrendamientos, como lo cita Fernán Buelta en la imagen 17. Quedan dudosas dos palabras, marcadas con [?].

## Lecturas propuestas de lo que hacen los argumentos

Las propuso Claude. El dueño del proyecto las aceptó en conjunto el 25 de diciembre de 2026.

**r01** (1595-a011, 1595-a012; lo muestran las palabras). Hace dos cosas. Primero niega que el nombre de gitano le corresponda a Francisco Hernández. Después niega que ese nombre baste para castigar a nadie.
- *En contra:* La segunda razón empieza por ‹en caso negado›: es una suposición, y no una confesión. Las palabras son del procurador, y no del preso.
- *La desmentiría:* Que en otra parte del pleito la defensa admitiera que era gitano.

**r02** (1595-a033, 1595-a021; lo muestran las palabras). Convierte en obligación lo que él había ido a pedir. Jorge de Soto pidió vecindad, y el tribunal lo absuelve pero le manda tenerla, con seis años de galeras si la deja.
- *En contra:* La sentencia no da razones. Quizá solo aplica la ley general.
- *La desmentiría:* Una nota de los jueces que dijera por qué lo mandaron.

**r03** (1545-a003, 1545-a007; lo muestran las palabras). El príncipe toma lo que ofrecieron las mujeres y lo pone como condición, con plazo y con castigo.
- *En contra:* La ley que cita la carta ya mandaba lo mismo. La condición pudo venir de la ley, y no de la oferta.
- *La desmentiría:* Otra orden igual, dada a presos que no hubieran ofrecido nada.

**r04** (1592-a003, 1592-a006; lo muestran las palabras). Los hermanos presentan el nombre de gitanos como un pretexto de las justicias. No dicen si lo son. El corregidor sí dice después que descienden de gitanos.
- *En contra:* Solo tenemos la petición contada por la carta del rey. El original pudo decirlo con claridad.
- *La desmentiría:* La petición original, si dijera que son gitanos o que no lo son.

**r05** (1576-a008; lo muestran las palabras). Propone cambiar el nombre: pone la crianza por delante del nacimiento.
- *En contra:* Dice ‹mas propiamente›: no niega del todo el nombre de berberisco.
- *La desmentiría:* Que en la petición original él mismo se llamara berberisco sin discutirlo.

**r06** (1576-a007, 1576-a017, 1576-a019; no se puede saber solo con el texto). El rey lo deja entrar a pesar de la ley sobre los moriscos de Granada, y después lo pone bajo las penas de esa ley. No sabemos si lo cuenta entre los moriscos o si solo evita un conflicto con la ley.
- *En contra:* El corregidor confirmó lo que había dicho Alonso García, y la carta nunca lo llama morisco.
- *La desmentiría:* Un papel de la cámara del rey que explicara la cláusula.

**r07** (1511-a007, 1511-a017; lo muestran las palabras). Los demandados presentan la libertad como un regalo del amo en su testamento. El tribunal dice que nunca fueron esclavos, y así la libertad deja de ser un regalo.
- *En contra:* ‹No aver seydo subjetos a ninguna servidunbre› puede ser una fórmula de estas sentencias.
- *La desmentiría:* Otras sentencias iguales, dadas a personas liberadas por testamento.

**r08** (1632-a027, 1632-a028, 1632-a032; lo muestran las palabras). El comprador defiende que Catalina es libre, y lo usa para que el vendedor le devuelva el dinero.
- *En contra:* El vendedor dice que Catalina pleitea persuadida por su amo. Si fuera cierto, el comprador buscaba también la libertad de ella.
- *La desmentiría:* Una declaración del comprador en la que pidiera la libertad sin pedir el dinero.

**r09** (1632-a039, 1632-a040, 1632-a041, 1632-a042, 1632-a043; lo muestran las palabras). El vendedor pone una negación detrás de otra. Si cae la primera, queda la siguiente: no estuvo en Francia, y si estuvo fue de paso, y si había privilegio no llega a España.
- *En contra:* Es la forma corriente de alegar de los procuradores. No muestra lo que él creía.
- *La desmentiría:* Nada en este papel puede decidirlo.

**r10** (1655-a007, 1655-a010; lo muestran las palabras). Presenta el buen trato y la promesa de libertad como razones para seguir teniéndolos por esclavos.
- *En contra:* También puede responder a la queja de Pedro de Mendoza de que le daban mala vida.
- *La desmentiría:* Que el memorial ofreciera la libertad enseguida, sin defender el título.

**r11** (1655-a026, 1655-a004; lo muestran las palabras). Pedro dice que todos los indios son libres. Don Sebastián llama moros a esos mismos indios, y así los saca de la regla.
- *En contra:* El documento no dice que las cédulas dejaran fuera a los indios musulmanes. Eso lo inferimos nosotros.
- *La desmentiría:* Una respuesta del Consejo que dijera qué pesaba más, ser indio o ser moro.

**r12** (1557-a048, 1557-a049, 1557-a051; no se puede saber solo con el texto). El abogado del conde compara a los vaqueros con los de Egipto y los describe sin casa ni asiento. Así rebaja su palabra y su crédito. No sabemos si eso pesó en el juez.
- *En contra:* El mismo escrito da a la descripción un fin más corto: preguntar si pueden asegurar el pago de las rentas.
- *La desmentiría:* Una sentencia que diera razones y hablara, o no, de su modo de vida.

**r13** (1557-a035, 1557-a091, 1557-a099, 1557-a165; lo muestran las palabras). El conde divide a los vaqueros en personas sueltas, para que nadie pueda tener un derecho de todos. Ellos responden primero que lo tienen como universidad, y al final que basta con ser vaquero.
- *En contra:* Entre la primera respuesta y la última pasan años y cambia el procurador. Puede ser otra manera de alegar, y no un cambio de idea.
- *La desmentiría:* Un poder de los vaqueros que dijera cómo se entendían ellos.

**r14** (1557-a158, 1557-a160; lo muestran las palabras). El procurador de los vaqueros los llama simples, pobres y de poco saber para defenderlos: así cualquier apremio del conde cuenta como fuerza.
- *En contra:* No sabemos si los vaqueros se veían así. Las palabras son del procurador.
- *La desmentiría:* Un escrito de los propios vaqueros que rechazara esas palabras.

**r15** (1557-a108, 1557-a109; lo cuenta el documento). Según la acusación, el juramento sirvió para que Pedro Rulio renunciara a la sentencia a cambio de sus vacas.
- *En contra:* Lo dice la parte que acusa, y Fernán Buelta lo negó todo en general.
- *La desmentiría:* Las pruebas de los testigos, que la ejecutoria no copia.

## Lo que no se ha recogido

- **Pleito de los vaqueros, imagen 10:** tiene el final del alegato del conde y la réplica de Juan del Otero. La letra es difícil y hay que releerla ampliada antes de citarla. Esos argumentos faltan.
- **Imágenes 6, 7 (primera mitad) y 13:** son comisiones, fórmulas y el recuento de ganados. No hay argumentos sobre los vaqueros.
- **Imágenes 19 y 20 (primera mitad):** copian otra vez la sentencia de Magallanes. Se cuenta una vez, en la imagen 18.
- **Imagen 12, segunda petición de Juan del Otero:** la mano es muy cursiva y solo se leyó en parte.
- **Memorial de Pedro de Mendoza:** hay dos versiones con las mismas razones (imágenes 4 y 5). Se cuentan una vez, con las palabras de la imagen 4.
- **1595, imágenes 11 y 12:** la frase ‹no por esso abia de ser castigado no cometiendo […] delito alguno› pasa de una imagen a otra. La cita lleva solo la primera parte.

## Lo que aún no tiene campo

- A quién se dirige cada argumento dentro de un texto con varios destinatarios.
- Si un argumento influyó en la sentencia. Las sentencias de 1555, 1556, 1595 (la de Valladolid) y las dos de Catalina González no dan razones, y así consta en `reasons`.
- Las partes de un argumento que valen solo si vale otra (‹y si lo hubiera, no pasaría la frontera›). Ahora solo consta `even_if`.

## Todos los argumentos

Cada línea lleva la clave, la paráfrasis, las palabras del documento, la imagen, la clase, el acto, el lado y a qué contesta.

### Isabel de Salamanca, 1511

**1511-t01. Isabel de Salamanca (hasta 1511-12-12).** No se dice quién eligió las palabras; lo cuenta otro.

- `a001` Ella es mujer libre de toda servidumbre. «seyendo como ella es muger libre de toda servidunbre» (img. 1; condición, afirma, a favor)
- `a002` Las tenían por esclavas siendo libres, y no se podía hacer según derecho. «tenia por esclavas, syendo libres, no lo podiendo ni deviendo fazer de derecho» (img. 1; derecho, afirma, a favor)
- `a003` Que dejen de llamarlos esclavos, a ella y a sus hijos, y los pongan en libertad. «se desystiesen de llamar a ella e a las dichas sus fijas e fijo esclavos» (img. 2; medida, pide, a favor)
- `a004` Que les paguen el tiempo que se sirvieron de ellos. «que les pagasen el tienpo que dellas se avian servido» (img. 2; medida, pide, a favor)

**1511-t02. Fernando de la [...]zuela [?], curador y procurador, por Francisco de Chaves, Cristóbal C[...]po [?] y Fernando Ma[...] (hasta 1511-12-12).** Habla un abogado o procurador; lo cuenta otro.

- `a005` No se probará que Isabel fuera libre cuando parió a sus hijos. «no se provaria en tienpo que la dicha Ysabel oviese parido a los dichos sus fijos fuese [?] libre» (img. 2; condición, afirma, en contra; contesta a a001, a002)
- `a007` Isabel y una hija solo son libres desde el testamento de Pero de Chaves. «en su testamento diz que dio libertad a la dicha Ysabel, que es su esclava, e a Catalina su fija» (img. 2; condición, afirma, en contra; contesta a a001)
- `a008` Pero de Chaves la tuvo sin interrupción por esclava y cosa suya. «tuvo e poseyo por esclava e por cosa suya, como suya, a la dicha Ysabel negra» (img. 3; derecho, afirma, en contra; contesta a a001)
- `a009` Los hijos son esclavos porque nacieron en poder de Pero de Chaves. «eran esclavos naçidos en su poder del dicho Pero de Chaves» (img. 3; origen, afirma, en contra; contesta a a001, a002)
- `a010` En público los tuvieron y los conocieron todos por esclavos. «por tales los tuvo en publico e eran avidos e tenidos» (img. 3; condición, afirma, en contra; una lectura)
- `a011` La tomaron por fuerza en la guerra, y todos los presos quedaron cautivos. «tomo por fuerça a sacomano, e que todos los presos [?] fueron cabtivos» (img. 3; derecho, afirma, en contra; contesta a a001)
- `a012` En el real de los sitiadores se hizo merced de ella a Pero de Chaves. «se hizo merçed della al dicho Pero de Chaves en el dicho real» (img. 3; derecho, afirma, en contra; contesta a a001)
- `a013` Veía que la usaban, la enviaban y la llamaban como esclava, y no lo contradecía. «viendo que se syrvia della e la enbiava como esclava e la llamava esclava, no lo contradezia» (img. 3; derecho, afirma, en contra; contesta a a001, a002)
- `a014` Que la demanda se dé por ninguna y se imponga silencio a Isabel. «dando por ninguna la dicha demanda e ynponiendo silençio a la dicha Ysabel» (img. 3; medida, pide, en contra; una lectura; contesta a a003)

**1511-t03. Pedro de Chaves (hasta 1511).** Habla la parte misma; lo cuenta otro. Lo cuentan los demandados.

- `a006` En su testamento da la libertad a Isabel, a quien llama su esclava, y a su hija Catalina. «en su testamento diz que dio libertad a la dicha Ysabel, que es su esclava, e a Catalina su fija» (img. 2; medida, manda, no está claro; una lectura)

**1511-t04. Los alcaldes de la corte y Chancillería (hasta 1511-12-12).** Habla una autoridad; el texto está copiado.

- `a015` Isabel probó bien su demanda, por ella y por sus hijos. «la dicha Ysabel de Salamanca provo bien e cunplidamente la demanda que de sy e de los dichos sus fijos puso» (img. 4; derecho, afirma, a favor; contesta a a001)
- `a016` Los demandados no probaron nada que les aprovechara. «no provaron sus exebçiones e defensiones ni cosa alguna que les aprovechar le pudiese» (img. 4; derecho, afirma, a favor; contesta a a008)
- `a017` Son libres y nunca estuvieron sujetos a servidumbre. «ser libres y no aver seydo subjetos a ninguna servidunbre» (img. 4; condición, afirma, a favor; contesta a a007)
- `a018` Quien los tenga en su poder ha de ponerlos luego en libertad y tratarlos como libres. «en cuyo poder estan los pongan luego en libertad e de aqui adelante los tengan por tales personas libres» (img. 4; medida, manda, a favor; contesta a a003)

**1511-t05. La reina Juana (1511-12-12).** Habla una autoridad; el texto está copiado.

- `a019` Si no los sueltan, las justicias han de sacarlos de su poder y ponerlos en libertad. «vos mando que las saquedes e fagades sacar de su poder e ponerlas en libertad» (img. 5; medida, manda, a favor)

### Los egipcianos presos en las galizabras, 1545

**1545-t01. Quienes prendieron a los tres hombres en Asturias (el documento no los nombra) (hasta 1545-05-06).** Habla una autoridad; lo cuenta otro.

- `a001` Según las leyes del reino, esta gente no puede andar por él. «fueron presos diziendo que conforme a las leyes y prematicas destos reynos no podian andar en ellos» (img. 183; derecho, afirma, en contra)

**1545-t02. Gracia de Estepa, María de Oliva y Elena de Ribera (hasta 1545-05-06).** No se dice quién eligió las palabras; lo cuenta otro.

- `a002` Las mujeres son pobres, no tienen amparo y corren peligro de perderse. «por ser como son mugeres pobres y sin refugio ninguno, y a peligro de perderse» (img. 183; daño, afirma, a favor)
- `a003` Dejarán el hábito de egipcianos y se avecindarán. «que ellos y ellas dexarian el abyto de egiçianos y se avezindarian en» (img. 183; medida, afirma, a favor; contesta a a001)
- `a004` Una vez avecindados, vivirán de su trabajo. «para sustentarse de su trabajo e yndustria, o como la nuestra merced fuesse» (img. 184; carácter, afirma, a favor; contesta a a001)

**1545-t03. El príncipe (1545-05-06).** Habla una autoridad; el texto está copiado.

- `a005` Se concede por clemencia y piedad, vista la petición de las mujeres. «usando con ellos de clemencia y piedad, tuvimoslo por bien» (img. 184; medida, manda, a favor; una lectura; contesta a a003)
- `a006` Si son los maridos de estas mujeres, hay que soltarlos y pueden ir libremente adonde quieran. «constandoos que los susodichos son maridos de las dichas tres mugeres, luego los solteis para que puedan yr libremente adonde quisyeren» (img. 184; medida, manda, a favor; una lectura; contesta a a003)
- `a007` En sesenta días han de dejar el hábito, avecindarse en un pueblo y probarlo. «dexen el dicho habito de egipçianos y se avezinden en algun pueblo destos reynos donde mejor les estuviere» (img. 184; medida, manda, en contra; contesta a a003)
- `a008` Si no se avecindan, ellos irán a galeras de por vida y ellas serán desterradas. «que sean llevados luego a las galeras los dichos tres hombres para que syrvan en ellas perpetuamente, y a las mugeres las destierren» (img. 185; medida, manda, en contra)

**1545-t04. El capitán de las galizabras (no se dice su nombre) (entre 1545-05-06 y 1545-06-12).** Habla una autoridad; lo cuenta otro. Lo cuentan las mujeres en su segunda petición.

- `a009` Primero han de probar que los presos son sus maridos. «ynformaçion de como heran sus maridos y [tachado: mugeres] que hariades justiçia» (img. 186; medida, pide, en contra; una lectura; contesta a a006)

**1545-t05. Gracia de Estepa, María de Oliva y Elena de Ribera (entre 1545-05-06 y 1545-06-12).** No se dice quién eligió las palabras; lo cuenta otro.

- `a010` Debe bastar que ellos y ellas juren que están casados. «jurando ellos y ellas como son sus maridos y mugeres, los soltasedes, o como la nuestra merced fuesse» (img. 186; medida, pide, a favor; una lectura; contesta a a009)

**1545-t06. El príncipe (1545-06-12).** Habla una autoridad; el texto está copiado.

- `a011` Se admite el juramento en lugar de la prueba, y con él se los ha de soltar. «en lugar desta nuestra voluntad es que hagan el dicho juramento, y haziendo aquel, solteis» (img. 186; medida, manda, a favor; una lectura; contesta a a010)
- `a012` Han de cumplir las condiciones de la primera orden o sufrir sus penas. «con que tambyen ellos guarden lo contenydo en la dicha nuestra cedula en lo que les toca, y no lo haziendo yncurran en las penas» (img. 187; medida, manda, en contra)

### Los vaqueros contra el conde de Luna, 1527-1557

**1557-t01. Juan del Otero, vaquero (hasta 1527-04-05).** No se dice quién eligió las palabras; lo cuenta otro.

- `a001` Desde tiempo inmemorial pacen en paz con sus ganados en los puertos. «de tienpo ynmemorial aca los dichos vaqueros y sus antepasados avian estado y estavan en paçifica posiçion, uso y costunbre de paçer con sus vacas e ganados» (img. 2; derecho, afirma, a favor; una lectura)
- `a002` El acuerdo de cinco maravedís por cabeza mayor y uno por menor se guardó más de sesenta años. «lo qual diz que se avia guardado de mas de sesenta años a esta parte» (img. 3; derecho, afirma, a favor; una lectura)
- `a003` El conde y otros señores les ponen cada día cargas nuevas. «les avian ynpuesto y les ponian cada dia nuevas ynposiçiones sobre ello» (img. 3; daño, afirma, a favor; una lectura)
- `a004` La justicia de Laciana la pone el conde, y por eso no la alcanzan. «por ser la justiçia de la Çiana puesta por mano del dicho conde de Luna, no podian alcançar conplimiento de justiçia» (img. 3; daño, afirma, a favor; una lectura)
- `a005` Que no se les cobre más de cinco maravedís y uno, y se les devuelva lo demás. «que de aqui adelante no se llevasen mas de los çinco maravedis por cada cabeça mayor e un maravedi por la menor» (img. 3; medida, pide, a favor; una lectura)

**1557-t02. Pedro Garrido y otros vaqueros (1527-02-13).** Habla la parte misma; el texto está copiado. Los vaqueros dicen que no saben escribir y firman los testigos.

- `a006` Desde tiempo inmemorial suben en paz cada verano a estos puertos con sus ganados. «soliamos estar en posiçion paçifica de ynmemorial tienpo a esta parte de ir cada verano de cada un año con nuestros ganados mayores y menores a los dichos puertos» (img. 4; derecho, afirma, a favor)
- `a007` Por ello pagan al conde, a sus arrendadores y a los otros señores cierta cantidad. «por ello pagamos de çiertos años a esta parte al dicho señor conde y a los sus arrendadores» (img. 4; derecho, afirma, a favor; una lectura)
- `a008` Pagan además en los concejos, como los otros vecinos. «mas desto pagavan e contribuyen [en] los dichos conçejos e cotos y lugares dellos con los vezinos dellos en las otras pagas» (img. 4; condición, afirma, a favor)
- `a009` También pagan las alcabalas y los servicios del rey. «ansimismo pagan de los maravedis de las alcavalas e serviçios de su magestad» (img. 4; condición, afirma, a favor; una lectura)
- `a010` De pocos años acá, los señores meten en los puertos ovejas merinas y ganados de fuera. «han traido y metido en los dichos puertos, en el tienpo del verano, muchas ovejas merinas y ganados de fuera parte» (img. 4; daño, afirma, a favor; una lectura)
- `a011` Los señores, por su poder, les han subido los precios que solían pagar. «como señores poderosos, en sus tierras o de poder asoluto, nos han acreçentado los preçios que por apaçentar los ganados en los dichos puertos soliamos pagar» (img. 4; daño, afirma, a favor)
- `a012` Los despiden y arriendan a otros pastores porque les dan más dinero. «arrendandolos y dandolos a los otros pastores y ovegeros porque les dan mas yntereses» (img. 4; motivo, afirma, a favor)
- `a013` Los echaron de los puertos por la fuerza, contra su costumbre inmemorial. «por fuerça nos han hechado fuera de los dichos puertos, desapoderandonos asolutamente dellos y de la ynmemorial costunbre» (img. 4; daño, afirma, a favor)
- `a014` Que los señores les devuelvan la posesión. «que nos buelvan y restituyan en la dicha nuestra posiçion» (img. 4; medida, pide, a favor)

**1557-t03. Marcos Bano y otros vaqueros de Tineo (1527-02-17).** Habla la parte misma; el texto está copiado.

- `a015` Los señores quieren echarlos y meter pastores de fuera con ovejas merinas. «nos quieren alançar dellos e meter pastores de fuera parte con ovejas merinas y otros ganados, en perjuizio nuestro» (img. 5; daño, afirma, a favor; una lectura)

**1557-t04. Pedro Malo y otros vaqueros de Soto de los Infantes (1527-02-24).** Habla la parte misma; el texto está copiado.

- `a016` El conde les quita la posesión que tenían antiguamente. «quitandonos de la posiçion que antiguamente teniamos» (img. 5; derecho, afirma, a favor; una lectura)
- `a017` De ello viene daño al rey, a ellos y a otras personas. «el daño que dello se sigue a su magestad y a nosotros y a otras personas» (img. 5; daño, afirma, a favor; una lectura)

**1557-t05. Juan del Otero, vaquero (1527-04-15).** No se dice quién eligió las palabras; lo cuenta otro.

- `a018` Desde tiempo inmemorial tienen la costumbre de pacer allí en verano. «avian stado y estavan en posiçion, uso, costunbre de paçer con sus vacas e ganados en el tienpo del verano» (img. 7; derecho, afirma, a favor; una lectura)
- `a019` Tienen derecho a entrar sin pedir licencia al conde ni a nadie. «entrar libremente con los dichos ganados en los dichos terminos sin pedir liçençia al dicho conde ni a otra persona alguna» (img. 7; derecho, afirma, a favor; una lectura)
- `a020` Los del conde les pusieron cargas nuevas, contra la costumbre y la prescripción inmemorial. «avian puesto ynposiçiones de nuevo en sus ganados contra la dicha costunbre y prescriçion ynmemorial» (img. 8; derecho, afirma, a favor)
- `a021` No están obligados a pagar más de cinco maravedís por cabeza mayor y uno por cabeza menor. «no lo podiendo llevar ni ser obligados a pagar mas de los çinco maravedis por cada cabeça mayor e un maravedi por cada cabeça menor» (img. 8; derecho, afirma, a favor)
- `a022` Admiten ganados de Extremadura, en perjuicio de los suyos. «acogian ganados stremeños en los dichos puertos e terminos en perjuizio de sus ganados» (img. 8; daño, afirma, a favor)
- `a023` Esas cargas van contra la ley de Toledo. «las quales ynposiçiones heran contra la ley de Toledo que lo suso dicho hablava» (img. 8; derecho, afirma, a favor)
- `a024` Que nadie cobre más que el precio antiguo a los vaqueros de ahora ni a los que vengan. «ni les llevasen mas de los çinco maravedis por cabeça mayor ni mas de un maravedi por cada cabeça menor» (img. 8; medida, pide, a favor)
- `a025` Que los dejen gozar de los pastos sin pedir licencia. «los dexasen gozar de los dichos pastos sin pedir liçençia alguna para ello» (img. 8; medida, pide, a favor)
- `a026` Que no se admitan ganados de Extremadura en su perjuicio. «en perjuizio de los dichos vaqueros y de sus ganados no acogiesen ganados stremeños» (img. 8; medida, pide, a favor)
- `a027` Que el conde les devuelva lo que les llevó injustamente. «condenase al dicho conde a que restituyese a los dichos sus partes lo que oviese llevado ynjustamente» (img. 8; medida, pide, a favor)

**1557-t06. Francisco Fernández de Quiñones, conde de Luna (1527-05-10).** Habla la parte misma; el texto está copiado.

- `a028` Los que se llaman vaqueros quieren entrar en puertos que son suyos. «en razon de querer entrar a paçer con sus ganados en los mis puertos de la Çiana y otros qualesquier mis puertos» (img. 8; derecho, afirma, en contra; una lectura; contesta a a006)

**1557-t07. Fernando [?] de Castro, alcalde mayor del conde, por Francisco Fernández de Quiñones, conde de Luna (entre 1527-05-10 y 1527-06-02).** Habla un abogado o procurador; lo cuenta otro. El final está en la imagen 10, de lectura difícil, y no se han recogido sus razones.

- `a029` Los puertos están en el reino de León y son propios del conde. «heran [termino?] en el reyno de Leon e su tierra y señorio del dicho conde, heran suyos propios» (img. 8; derecho, afirma, en contra; contesta a a020, a025)
- `a030` Nunca tuvieron derecho a entrar a pacer por cinco maravedís. «nunca avian tenido derecho de entrar en los dichos terminos de la manera que dizian a paçer con sus ganados al preçio de los çinco maravedis» (img. 8; derecho, afirma, en contra; contesta a a020, a021, a025)
- `a031` Si alguien pagó cinco maravedís hace tiempo, ese era entonces el precio justo del pasto. «podia aver tanto tienpo que, segun las cosas [valian] menos que al presente, seria justo preçio del dicho pasto» (img. 8; derecho, afirma, solo como suposición, en contra; contesta a a021)
- `a032` Si hubo un acuerdo, fue personal y no pasa a los sucesores ni a otras personas. «seria personal e no pasaria a los açesores [sucesores], ni a mas personas se estenderia de aquellas con quien se contratase» (img. 8; derecho, afirma, solo como suposición, en contra; contesta a a021, a024)
- `a033` Alegar a la vez un acuerdo y una prescripción es contradictorio. «la convençion hera de voluntad e consentimiento de partes fecha, e la prescriçion hera al contrario» (img. 8; derecho, afirma, en contra; contesta a a020, a021)
- `a034` La costumbre nace del consentimiento de un pueblo, de su mayor parte y de muchos actos. «por consentimiento de pueblo y de la mayor parte del e por muchos actos» (img. 8; derecho, afirma, en contra; una lectura; contesta a a020)
- `a035` Los que se llaman vaqueros no son universidad ni colegio aprobado, ni tienen prior ni rector. «no hera universidad ni colegio aprovado, ni que toviesen prior ni retor para lo poder ser» (img. 8; condición, afirma, en contra; contesta a a020, a024)
- `a036` Tampoco pueden valerse como particulares, porque ninguno tuvo la posesión el tiempo necesario. «tanpoco se podian ayudar como de personas particulares, porque ninguno dellos tenia posiçion vel casi por el tienpo requerido» (img. 8; derecho, afirma, en contra; contesta a a020)
- `a037` Donde hubo acuerdo no hubo contradicción, y sin contradicción no se gana una servidumbre. «de que resultava que no avia contradiçion donde dizian que avia yntervenido yguala» (img. 9; derecho, afirma, en contra; contesta a a020)
- `a038` Quien quiere ganar un derecho así debe obrar con ánimo de ganarlo. «lo hiziesen con animo y entençion de ganar el tal derecho» (img. 9; derecho, afirma, en contra; una lectura; contesta a a020)
- `a039` Si entraron, fue por voluntad de los condes, y así no ganaron derecho ni posesión. «seria con voluntad del dicho conde su parte y de los otros condes sus proçesores en sus tienpos, y sin ganar a sus tierras derecho y posiçion» (img. 9; derecho, afirma, solo como suposición, en contra; contesta a a006, a020, a025)
- `a040` Los vaqueros no eran bastantes para pacer allí contra la voluntad de los condes. «los dichos vaqueros no fueran partes para [que] contra voluntad de los dichos condes pudiesen paçer los dichos puertos con sus ganados» (img. 9; carácter, afirma, en contra; una lectura; contesta a a020)
- `a041` Aunque hubieran tenido la posesión, la perdieron por no usarla. «aquella avrian perdido por no uso e contrario fecho, que bastaria segun derecho para la poder perder» (img. 9; derecho, afirma, solo como suposición, en contra; contesta a a020)
- `a042` Algunos vaqueros arrendaron los puertos a los arrendadores del conde por el precio convenido. «algunos de los dichos vaqueros en los mismos años los avian arrendado de los arrendadores del dicho conde por el preçio que se ygualavan» (img. 9; derecho, afirma, en contra; contesta a a020, a021)
- `a043` El conde nunca puso una carga nueva a los vaqueros más que a otra persona. «nunca avia puesto, ni se podia dizir aver puesto, nueva ynposiçion» (img. 9; derecho, afirma, en contra; contesta a a020)
- `a044` En lo suyo cada uno puede poner la condición que quiera. «en la cosa propia cada uno podia poner la condiçion que queria, e se llamava señor della» (img. 9; derecho, afirma, en contra; contesta a a020, a021)
- `a045` Las leyes prohíben las cargas injustas de los señores a sus súbditos, y este caso es muy distinto. «las que los señores pusiesen ynjustamente a sus suditos, haziendoles pagar contra su voluntad lo que no les devian» (img. 9; derecho, afirma, en contra; una lectura; contesta a a023)
- `a046` Arrienda sus pastos a quien más le da, sea vaquero u ovejero. «arrendava sus pastos a las personas que mas le querian dar, ansi vaqueros como ovejeros, por el preçio que se convenian» (img. 9; derecho, afirma, en contra; contesta a a013, a020, a023)
- `a047` Los vaqueros podían irse a otros puertos, y sería injusto obligar solo al conde. «cosa muy ynjusta seria que en contrato de buena fee la una parte estoviese obligada y la otra libre» (img. 9; derecho, afirma, en contra; contesta a a020, a021, a024, a026)
- `a048` No tienen casa, salvo los campos y los montes, donde viven todo el año en cabañas con sus mujeres e hijos. «no tenian casa ni morada, salvo los canpos y montes, donde en ynvierno y verano abitavan en sus cavañas con sus mugeres e hijos, sin entrar en poblado» (img. 9; carácter, afirma, en contra; contesta a a008)
- `a049` Viven a manera de los de Egipto, y ni sus vecinos sacan provecho de ellos. «a manera de los de Hegipto, de que yo ni aun sus vezinos se aprovechavan» (img. 9; comparación, afirma, en contra; contesta a a008)
- `a050` Hacen fraude en las alcabalas y buscan modos de no pagarlas. «tales maneras por donde fazian fraude en sus alcavalas e buscavan modos para no las pagar, yendo a ferias francas y otros lugares» (img. 9; daño, afirma, en contra; contesta a a008)
- `a051` Van a su voluntad de puerto en puerto, sin asiento alguno. «se andavan a su voluntad de puerto en puerto sin tener asiento alguno» (img. 9; carácter, afirma, en contra; contesta a a024)
- `a052` Aunque tuvieran más asiento y mostraran el acuerdo, no podrían impedir que el conde meta otros ganados. «aunque ellos stoviesen mas de asiento, no heran partes, aunque la yguala que dizian mostrasen y toviesen, para ynpedir al dicho conde» (img. 9; derecho, afirma, solo como suposición, en contra; contesta a a022, a026)
- `a053` El arrendatario no puede hacer nada en perjuicio del señor. «el colono o arrendatario no podia hazer cosa en perjuizio del señor della» (img. 9; derecho, afirma, en contra; contesta a a021)
- `a054` La ley no llama poseedor al arrendador. «el que se llamava arrendador la ley no le llamava poseedor» (img. 9; derecho, afirma, en contra; contesta a a006, a020, a025)

**1557-t08. Francisco Fernández de Quiñones, conde de Luna (hasta 1527-06-08).** No se dice quién eligió las palabras; lo cuenta otro.

- `a055` Él y sus antepasados arriendan los puertos desde hace más de cuarenta años. «quel y sus antepasados acostunbravan arrendar los puertos de la Çiana e Ribas de Sil a las personas» (img. 11; derecho, afirma, en contra; una lectura; contesta a a020)
- `a056` Que el juez no sentencie el pleito y envíe las pruebas al Consejo. «nos suplico vos mandasemos que no sentençieis el dicho pleito» (img. 11; medida, pide, en contra; una lectura)

**1557-t09. El rey y su Consejo (1527-06-08).** Habla una autoridad; el texto está copiado.

- `a057` Que no se suspendan las cargas que se cobran por privilegio, desde tiempo inmemorial o desde hace cuarenta años. «o por espaçio de quarenta años han stado en posiçion de se coger, estas tales no las suspendais» (img. 11; medida, manda, en contra; una lectura; contesta a a056)

**1557-t10. Pedro de Corita, juez de comisión (1527-06-21).** Habla una autoridad; el texto está copiado.

- `a058` El conde está en posesión de arrendar los puertos como suyos a quien quiera, desde tiempo inmemorial. «estar en posiçion de los poder arrendar como suyos a las personas que quisiesen e por bien toviesen, de tienpo ynmemorial aca» (img. 11; derecho, afirma, en contra; una lectura; contesta a a018, a020)
- `a059` El conde puede meter libremente las ovejas y los ganados que quiera. «en quanto al meter ovejas y ganados que quisiere, ansimismo declarava poderlo hazer libremente» (img. 11; derecho, afirma, en contra; una lectura; contesta a a022, a026)
- `a060` Algunos vaqueros tienen desde tiempo inmemorial la costumbre de pacer en Laciana por cinco maravedís y uno. «algunos vaqueros de Asturias, de tienpo ynmemorial aca, avian stado en costunbre de ir a paçer a los puertos del conçejo de la Çiana» (img. 11; derecho, afirma, a favor; una lectura; contesta a a030)
- `a061` Los echaron de los puertos por la fuerza, reclamaron y no los oyeron. «pareçe aver sido forçiblemente hechados de los dichos puertos e averse reclamado y no aver sido oydos» (img. 11; daño, afirma, a favor; una lectura; contesta a a013)
- `a062` Los que fueron echados pueden entrar y pacer conforme a la costumbre, sin impedimento. «paçer con sus ganados en los dichos puertos conforme a la dicha costunbre, e sobre ello no les poder ser puesto ningun ynpedimiento alguno» (img. 12; medida, manda, a favor; una lectura; contesta a a014, a025)
- `a063` Los que entren solo pueden meter ganados propios. «no metan en los dichos puertos, los que ansi ovieren de entrar, mas de sus propios ganados» (img. 12; medida, manda, en contra; una lectura; contesta a a025)
- `a064` Quien deje de ir un año pierde su derecho. «quel que dexare de ir un año aya caido de su derecho» (img. 12; medida, manda, en contra; una lectura)
- `a065` Quedan fuera los que hayan hecho arrendamientos de esos pastos. «con tanto que no sean [?] de los que aya[n] fecho arrendamientos por los dichos pastos» (img. 12; condición, manda, en contra; una lectura; contesta a a018, a042)
- `a066` Lo que toca a los demás vaqueros se remite al rey, sin perjuicio de su derecho. «en quanto a todo lo otro de los otros vaqueros, ansi declarados en los dichos poderes como no declarados, sin perjuizio de su derecho, lo remitia y remitio a sus magestades» (img. 12; medida, manda, ninguno; una lectura; contesta a a024)

**1557-t11. Pedro de Corita, juez de comisión (1527-07-02).** Habla una autoridad; el texto está copiado.

- `a067` Solo tienen derecho a entrar los que él nombre, después de informarse. «aquellos que tenian derecho de entrar [heran] aquellos que yo declarase avido sobre ello mi ynformaçion» (img. 14; condición, manda, no está claro; una lectura; contesta a a024)
- `a068` Ampara a los vaqueros nombrados, para que nadie les estorbe el pasto. «anparo y defiendo a los dichos vaqueros, y a cada uno dellos, que de aqui adelante no les sea perturbado el pasto» (img. 14; medida, manda, a favor; una lectura; contesta a a014, a036, a054)

**1557-t12. Suero de Canero [?], procurador, por Alonso Boto, Pedro Boto y los demás vaqueros (entre 1527-07 y 1531-09).** Habla un abogado o procurador; lo cuenta otro.

- `a069` En lo que favorece a los vaqueros, la sentencia es justa y no cabe apelación. «que en quanto heran en favor de los dichos sus partes heran justas y dellas no avia lugar apelaçion» (img. 14; derecho, afirma, a favor; una lectura; contesta a a062)
- `a070` Como vaqueros, tienen derecho inmemorial a pacer libremente y sin licencia. «los dichos sus partes tenian derecho, [e] uso, costunbre ynmemorial, como vaqueros, de paçer con sus ganados mayores y menores libremente» (img. 14; derecho, afirma, a favor; una lectura; contesta a a058)
- `a071` Tienen el derecho por ser señores de ganados. «la qual costunbre y derecho tenia[n] por ser señores de ganados» (img. 14; condición, afirma, a favor; una lectura; contesta a a035)
- `a072` El derecho es de todos los vaqueros, y el juez no podía separar personas ni ponerles límite. «no haziendo diferençia de personas ni de terminos, e sin les poner pena ni limite» (img. 14; derecho, afirma, a favor; una lectura; contesta a a064, a066, a067)
- `a073` Si algunos arrendaron, fue por fuerza del conde y por temor. «por fuerça que el dicho conde y sus fatores avian fecho a los dichos vaqueros sobre ello, e contra voluntad de los vaqueros e por temor» (img. 14; daño, afirma, a favor; una lectura; contesta a a042)
- `a074` Los del conde pelaron las barbas a su procurador, los amenazaron y los prendieron. «le avian pelado las barbas al procurador de los dichos vaqueros, e les avian amenazado y les avian prendido e maltratado» (img. 14; daño, afirma, a favor; una lectura; contesta a a046)
- `a075` Entre señor y vasallos siempre se presumen fuerza y miedo. «por ser entre señor y vasallos, sienpre se presumia fuerça y miedo en los tales casos» (img. 15; derecho, afirma, a favor; contesta a a042, a046)
- `a076` Diez o doce años de arrendamientos no quitan un derecho ganado por tiempo inmemorial. «no se perdio el derecho que tenia[n] adquirido por el tienpo ynmemorial» (img. 15; derecho, afirma, solo como suposición, a favor; contesta a a041, a042)
- `a077` Por la costumbre, el conde no puede meter ganados de fuera en perjuicio de los vaqueros. «no podia meter en los dichos terminos ovejas de stremo ni otras ganados de fuera, conforme a la dicha costunbre, en perjuizio de los dichos vaqueros» (img. 15; derecho, afirma, a favor; contesta a a044, a052)
- `a078` Los pastos son pequeños y no bastan ni para los ganados de los vaqueros. «los dichos terminos heran pequeños [e] no abastavan para se apaçentar en ellos los ganados de los dichos sus partes» (img. 15; daño, afirma, a favor; contesta a a052)
- `a079` Los arrendamientos antiguos solo eran para cobrar el precio de costumbre, y por eso la confirman. «lo suso dicho hera en confirmaçion de la posiçion e costunbre memorial» (img. 15; derecho, afirma, a favor; contesta a a042, a053)
- `a080` Los arrendamientos nuevos los perjudican, y de eso se quejan. «avian fecho otros arrendamientos de otra calidad, arrendando los dichos pastos en daño de los dichos vaqueros, aquello hera de lo que sus partes se quexavan» (img. 15; daño, afirma, a favor; contesta a a042)
- `a081` Que todos los vaqueros, los de ahora y los que vengan, puedan pacer libremente. «todos los dichos vaqueros que al presente heran o fuesen de alli adelante pudiesen libremente paçer con sus ganados» (img. 15; medida, pide, a favor; contesta a a030, a032, a063, a065)
- `a082` Que se prohíba al conde, con penas graves, meter ganados de fuera en su perjuicio. «ni metiese ganados de fuera parte en perjuizio de los dichos sus partes, so graves penas» (img. 15; medida, pide, a favor; contesta a a052)

**1557-t13. Francisco Pérez [?], procurador, por Claudio Fernández de Quiñones, conde de Luna (entre 1527-07 y 1537-04).** Habla un abogado o procurador; lo cuenta otro.

- `a083` No tienen derecho a pacer en los puertos del conde contra su voluntad. «no tenian derecho de paçer en los puertos del dicho conde contra su voluntad» (img. 15; derecho, afirma, en contra; una lectura; contesta a a076, a081)
- `a084` Si alguna vez pacieron allí, fue por arrendamiento y por un precio. «si algunas vezes en ellos avia[n] paçido, fue por arrendamiento e por preçio señalado» (img. 15; derecho, afirma, en contra; contesta a a076, a079, a081)
- `a085` Cinco maravedís era entonces el precio justo. «entonçes hera su preçio justo los çinco maravedis que por cada cabeça mayor» (img. 15; derecho, afirma, en contra; contesta a a079, a081)
- `a086` El conde no está obligado a arrendar a ese precio, ni tampoco a los vaqueros. «no hera obligado de darlos por arrendamiento por aquel preçio ni a los vaqueros» (img. 15; derecho, afirma, en contra; una lectura; contesta a a081)
- `a087` Nunca quisieron ganar el derecho por prescripción, y se tuvieron por simples arrendadores. «nunca tovieron yntento de el quirillo [adquirirlo] por prescriçion; sinple se tovieron por arrendadores» (img. 15; derecho, afirma, en contra; contesta a a068, a076, a079)
- `a088` Otras veces pagaron más. «otras vezes pagavan mas, segun pareçia por la provança» (img. 15; derecho, afirma, en contra; una lectura; contesta a a079)
- `a089` Dejaban de ir a pacer cuando querían. «dexavan de ir a paçer quando querian» (img. 15; derecho, afirma, en contra; una lectura; contesta a a076)
- `a090` No eran tantos como declaró el juez Corita. «no heran tantos como el dicho liçençiado Corita avia declarado» (img. 15; condición, afirma, en contra; una lectura; contesta a a081)
- `a091` Son personas distintas y no forman universidad, y cada uno arrendaba por sí. «porque heran personas diversas y no representavan universidad; cada uno arrendara por si como tal estava» (img. 15; condición, afirma, en contra; contesta a a081)
- `a092` No hubo tal fuerza, porque los condes podían impedirles entrar con justicia. «no avian fecho las fuerças que en contrario se dizian, porque justamente pudiera[n] ynpedir que contra su voluntad entrasen en los puertos» (img. 15; derecho, afirma, en contra; contesta a a013, a075, a080)
- `a093` El conde puede meter en los puertos el ganado que quiera, porque son suyos. «podia meter en ellos el ganado que quisiese, porque heran suyos» (img. 15; derecho, afirma, en contra; contesta a a077, a078, a082)
- `a094` Que no se obligue al conde a arrendar a esos precios a las personas declaradas. «sin que fuese obligado a [ar]rendar las dichas hiervas de los dichos puertos por los dichos preçios a las personas declaradas» (img. 15; medida, pide, en contra; contesta a a068, a081)
- `a095` Siempre reconocieron al conde por señor de los puertos. «sienpre reconoçieron al dicho conde por señor dello» (img. 15; derecho, afirma, en contra; una lectura; contesta a a068, a081)
- `a096` El precio bajo se les daba por hacerles honra. «por hazerles honrra los arrendavan el e sus fatores en poco preçio» (img. 15; motivo, afirma, en contra; contesta a a076, a079)
- `a097` Los vaqueros no se tenían por obligados a pacer en aquellos puertos y no en otros. «ni los tales vaqueros se tenia[n] por obligados de paçer en aquellos puertos, y no en otros» (img. 15; derecho, afirma, en contra; contesta a a068, a076, a081)

**1557-t14. Ruy Díaz de Trinas [?], procurador, por Alonso Boto y los demás vaqueros (entre 1527-07 y 1537-04).** Habla un abogado o procurador; lo cuenta otro.

- `a098` El conde no es señor de los puertos, que son del concejo de Laciana y de los vaqueros. «no hera señor de los dichos puertos, que heran del conçejo de la Çiana e de los vaqueros» (img. 15; derecho, afirma, a favor; contesta a a084, a086, a093, a095, a096)
- `a099` La costumbre es de todos los vaqueros y señores de ganado, pasados y futuros, por vía de universidad. «hera general para todos los vaqueros e señores de ganados que avia avido y oviese en el dicho conçejo e en el dicho prinçipado de Esturias, por via de universidad» (img. 15; condición, afirma, a favor; contesta a a090, a091)
- `a100` Todo lo que hizo el conde para estorbar su derecho fue por la fuerza. «perturbar a sus partes su derecho avia sido todo por fuerça, como estava provado» (img. 15; daño, afirma, a favor; contesta a a092)
- `a101` Los cinco maravedís y el maravedí no eran un arrendamiento. «no se entendia dezir que los çinco maravedis por la caveça mayor [e] un maravedi por la menor fuese por arrendamiento» (img. 15; derecho, afirma, a favor; contesta a a084, a085, a087)

**1557-t15. Alonso del Río, vaquero (hasta 1531).** No se dice quién eligió las palabras; lo cuenta otro.

- `a102` A Domenja, viuda, y a sus hijos no los dejan gozar de lo que la sentencia dio al padre. «no le quieren guardar lo contenido en la dicha sentençia, ni consienten quella ni los dichos sus hijos gozen de la preminençia del dicho su padre» (img. 16; daño, afirma, a favor; una lectura)
- `a103` El padre pagaba cinco maravedís por cabeza, y a ella le piden más de tres reales. «e agora le piden y llevan mas de tres reales» (img. 16; daño, afirma, a favor; una lectura)
- `a104` Que los hijos y las viudas gocen de la libertad que tenían los padres. «gozasen de la libertad de sus padres» (img. 16; medida, pide, a favor; una lectura)

**1557-t16. El rey y su Consejo (1531).** Habla una autoridad; el texto está copiado.

- `a105` Que se guarde la sentencia de Corita mientras se decide el pleito. «la guardeis y executeis como en ella se contiene» (img. 16; medida, manda, a favor; una lectura; contesta a a104)

**1557-t17. Pedro de Arduña, vaquero (hacia 1537-04-30).** No se dice quién eligió las palabras; lo cuenta otro.

- `a106` La sentencia de Corita les dio el derecho a pacer libremente en Laciana. «avia adjudicado que sus partes con sus ganados podiesen paçer libremente en los terminos de la Çiana» (img. 16; derecho, afirma, a favor; una lectura)
- `a107` Los del conde tomaron ocho vacas a la viuda Domenja y a sus hijos. «avian tomado ocho vacas» (img. 16; daño, afirma, a favor; una lectura)
- `a108` Fernán Buelta respondió que solo podía hacer lo que el conde le mandaba. «no podia hazer otra cosa mas de lo quel conde le mandava» (img. 16; motivo, afirma, a favor; una lectura)
- `a109` Para devolver las vacas a Pedro Rulio le hicieron jurar que nunca se valdría de la sentencia. «avian tomado del juramento que jamas gozaria de la dicha sentençia ni a ella se llamaria» (img. 16; daño, afirma, a favor; una lectura)
- `a110` Por costumbre, cada uno paga 250 maravedís de alcabalas y otros tributos. «de alcavalas y otros tributos pagase cada uno dellos dozientos e çinquenta maravedis» (img. 17; derecho, afirma, a favor)
- `a111` Los oficiales del conde les tomaron los pastos que Corita les había señalado. «les avia[n] tomado los dichos terminos que por el dicho liçençiado Corrita les avia sido señalado» (img. 17; daño, afirma, a favor)
- `a112` No les dejaban nada donde apacentar sus ganados. «ninguna cosa les dexava[n] en que apaçentasen sus ganados» (img. 17; daño, afirma, a favor; una lectura)
- `a113` Fernán Buelta era a la vez juez y arrendatario, y de ahí venían los abusos. «siendo juez, hera arrendatario, y por lo suso dicho hazian las storsiones y otras muchas» (img. 17; motivo, afirma, a favor; una lectura)
- `a114` No dejan gozar de los pastos a los hijos ni a las viudas de los que nombra la sentencia. «a los hijos de los contenidos en la dicha sentençia no les quirian dexar gozar, ni tanpoco a las mugeres que se les morian sus maridos y stavan biudas» (img. 17; daño, afirma, a favor)
- `a115` Que no los estorben en los pastos que les dio la sentencia. «no los perturbasen de gozar de los dichos terminos, conforme a la dicha sentençia» (img. 17; medida, pide, a favor)

**1557-t18. Fernán Buelta, Gonzalo de Lorca y Hernán García (entre 1537-04-30 y 1537-05-26).** Habla la parte misma; lo cuenta otro.

- `a116` Los más de los que se quejan fueron arrendatarios, y la sentencia los excluye. «los mas de las partes contrarias fueran arrendatarios, como protestavan que pareçia» (img. 17; condición, afirma, en contra; una lectura; contesta a a111, a115)
- `a117` La declaración posterior del juez no vale, porque la sentencia ya estaba apelada. «la declaraçion no avia avido lugar, porque de la dicha sentençia stava ya apelado» (img. 17; derecho, afirma, en contra; una lectura; contesta a a111, a115)
- `a118` Ni el conde ni ellos impiden los pastos a los que nombra la sentencia. «el dicho conde ni ellos no les enpidia[n] los dichos pastos» (img. 17; daño, afirma, en contra; contesta a a111, a112)
- `a119` Al derecho de pacer le faltan los requisitos para ser un derecho real. «le faltavan los requisitos que asi fueren requiria[n] para que el derecho de paçer se pudiese dizir real» (img. 17; derecho, afirma, en contra; una lectura; contesta a a114)
- `a120` La facultad acabó con la muerte de cada uno y no pasa a las viudas ni a los hijos. «no podia pasar a los dichos mugeres ni hijos de los difuntos» (img. 17; derecho, afirma, en contra; contesta a a114)
- `a121` La sentencia no se puede entender en favor de quienes no nombra. «no se podia entender en favor de otras personas no nonbradas» (img. 17; condición, afirma, en contra; una lectura; contesta a a114, a115)
- `a122` También perdieron el derecho los que faltaron un año, aunque estén vivos. «de aquellos que dentro del año faltaron, aunque fuera[n] bivos» (img. 17; derecho, afirma, en contra; contesta a a111, a115)
- `a123` Si las viudas y los hijos pretenden algún derecho, han de pedirlo en un juicio nuevo. «si las mugeres e hijos algun derecho pretendian, avia[n] ser pedido al dicho conde su parte por nuevo juizio» (img. 17; derecho, afirma, solo como suposición, en contra; contesta a a114)
- `a124` Como no tenían derecho, se les podían tomar prendas si los hallaban en los puertos. «pues por lo que dicho stava no tenia[n] derecho, podia[n] ser muy bien prendados hallandolos en los dichos puertos» (img. 17; derecho, afirma, en contra; contesta a a114)
- `a125` Domenja había hecho su propio contrato de arrendamiento. «la dicha Domenja se avia conçertado e avia fecho su contrato de arrendamiento» (img. 17; derecho, afirma, en contra; una lectura; contesta a a114)
- `a126` En las alcabalas no hubo novedad, y no habían pagado ni un tercio de lo que debían. «ningunas ynnovaçiones se les avia fecho, e si mas avia[n] depositado, aun conpelidos [?] no avian conplido el terçio de lo que devian» (img. 17; daño, afirma, en contra; contesta a a110)
- `a127` Los vaqueros cambiaron ese pasto por otro. «quellos la avian trocado por otra que tenian» (img. 17; derecho, afirma, en contra; contesta a a111)
- `a128` El conde puede meter tantos ganados como tenían los vaqueros muertos. «podian muy bien meter otros tantos ganados como tenian los vaqueros que se avian muerto» (img. 17; derecho, afirma, en contra; contesta a a111, a112, a114)
- `a129` El conde puede arrendar los puertos a quien quiera, porque es su señor. «los puertos se podia[n] arrendar a quien quisiese; el dicho conde, pues hera señor dellos» (img. 17; derecho, afirma, en contra; contesta a a111, a112, a113)

**1557-t19. Gaspar de Magallanes, alcalde mayor de Cangas y Tineo (1537-05-26).** Habla una autoridad; el texto está copiado.

- `a130` Los vaqueros probaron lo que decían, y los oficiales del conde no tan cumplidamente. «los dichos vaqueros, por si y por sus procuradores, provaron su yntençion» (img. 18; derecho, afirma, a favor; una lectura; contesta a a118)
- `a131` Que nadie, sea quien sea, estorbe a los vaqueros en esos pastos. «que ninguna persona, de qualquier stado que sea, perturbe la[s] posiçion[es] de las dichas lianas a los dichos vaqueros» (img. 18; medida, manda, a favor; una lectura; contesta a a115)
- `a132` Son nulos los arrendamientos que Buelta hizo a otros vaqueros contra la sentencia. «pronunçio por ningunos los arrendamientos, por quanto contra el tenor de la sentençia no se podian hazer» (img. 18; medida, manda, a favor; una lectura; contesta a a129)
- `a133` Las viudas y los hijos quedan en el uso de los pastos hasta que el rey decida. «quelos ganados e mugeres y hijos de los difuntos, e los que murieren, queden en el uso de pastar en las dichas lianas» (img. 18; medida, manda, a favor; una lectura; contesta a a120, a124, a128)
- `a134` No decide si el derecho es personal o real, y lo remite al tribunal superior. «en quanto al derecho que ansi los vaqueros tienen a ser personal o real, lo rremito al superior» (img. 18; derecho, duda, ninguno; una lectura; contesta a a119)
- `a135` Valen los arrendamientos que hagan sin apremio, y quien los haga pierde su derecho. «arrendamientos que spontaneamente, no siendo apremiados a ello, ser fechos, que sean validos» (img. 18; medida, manda, en contra; una lectura; contesta a a116)
- `a136` No vale el arrendamiento de Domenja ni los que hicieron después de tomarles prendas, porque se presume vejación. «no sean validos, porque se presume, [e] se recoligne [?], que por vexaçion los hazian e no de otra manera» (img. 18; daño, manda, a favor; una lectura; contesta a a125)
- `a137` Que Fernán Buelta no vuelva a ser a la vez arrendatario y juez de los puertos. «que mas no sea arrendatario e juez de los dichos puertos» (img. 18; medida, manda, a favor; una lectura; contesta a a113)
- `a138` Las viudas no podían disponer nada en perjuicio de los hijos huérfanos. «las biudas no podian disponer cosa alguna en perjuizio de los hijos huerfanos» (img. 18; derecho, afirma, a favor; una lectura; contesta a a125)

**1557-t20. Juan de Lezcano, procurador, por el conde de Luna y los suyos (entre 1537-05-26 y 1552).** Habla un abogado o procurador; lo cuenta otro.

- `a139` La sentencia de Corita dio una facultad personal, que acaba con la muerte de cada uno. «dava facultad personal de paçer a çiertos vaqueros en los puertos del dicho conde, y espirava el derecho, muertos aquellos» (img. 20; derecho, afirma, en contra; una lectura; contesta a a133, a134)
- `a140` Eso no quita al conde arrendar los puertos a otros pastores. «no quitava al dicho conde ni a sus arrendadores que no pudiesen usar de los dichos puertos y arrendarlo a otros pastores» (img. 20; derecho, afirma, en contra; una lectura; contesta a a132)
- `a141` Los vaqueros que arrendaron de nuevo pudieron renunciar a su derecho. «las partes contrarias pudieron renunçiar qualquier derecho que toviesen» (img. 20; derecho, afirma, en contra; una lectura; contesta a a136)
- `a142` El conde debe poder poner a otros en el lugar de los vaqueros muertos. «quel lugar de los vaqueros muertos pudiese el dicho conde meter otros en su lugar» (img. 20; derecho, afirma, en contra; una lectura; contesta a a133)
- `a143` Los oficiales no tienen culpa, porque usaban de sus arrendamientos según la costumbre del conde. «usavan de sus arrendamientos, [segund] la costunbre [que] del dicho conde de Luna sienpre avia tenido y tenia» (img. 21; derecho, afirma, en contra; una lectura; contesta a a132)
- `a144` Que se declare que pueden arrendar los puertos y meter vaqueros. «podian arrendar y meter vaqueros en los dichos puertos» (img. 21; medida, pide, en contra; una lectura; contesta a a132)

**1557-t21. Gaspar de Valcárcel [Valcaçar], procurador, por Alonso Boto y los demás vaqueros (entre 1537-05-26 y 1552).** Habla un abogado o procurador; lo cuenta otro.

- `a145` Lo ganado por la sentencia de Corita vale también para los sucesores de los vaqueros. «de la misma manera quelos avia» (img. 21; derecho, afirma, a favor; una lectura; contesta a a139)
- `a146` Sin fuerza nadie habría pagado por arrendar lo que ya se le debía de balde. «si no fueran forçados, que no dieran dineros ni tomaran por arrendamiento lo que graçiosamente les hera devido» (img. 21; daño, afirma, a favor; una lectura; contesta a a141)
- `a147` Un derecho ganado por sentencia no se renuncia por un arrendamiento. «el derecho queles avia sido adquirido por sentençia no avia[n] sido vistos renunçiar por un arrendamiento» (img. 21; derecho, afirma, a favor; una lectura; contesta a a141)
- `a148` Que la sentencia de Corita se guarde a ellos y a sus herederos, y se les devuelvan prendas y dineros. «se guardase a los dichos sus partes y a sus herederos la sentençia del liçençiado Corita» (img. 21; medida, pide, a favor; una lectura; contesta a a144)

**1557-t22. Juan Mallo y otros vaqueros (1553-01-04).** Habla la parte misma; lo cuenta otro.

- `a149` Ellos y sus antepasados solían pastar allí sus ganados. «e en ellos y sus antepasados solian pastar sus ganados» (img. 22; derecho, afirma, a favor; una lectura)

**1557-t23. El presidente y los oidores de la Chancillería de Valladolid (1555-03-08).** Habla una autoridad; el texto está copiado. No da razones.

- `a150` Se revocan las sentencias de Corita y de Magallanes. «devemos revocar y revocamos su juizio y sentençias de los dichos juezes» (img. 23; medida, manda, en contra; una lectura; contesta a a063, a068)
- `a151` Se absuelve al conde de todo lo que pedían los vaqueros. «asolvemos al dicho conde de Luna de todo lo contra el pedido y demandado por parte de los dichos vaqueros» (img. 23; medida, manda, en contra; contesta a a024, a025, a081, a115)
- `a152` Se pone perpetuo silencio a los vaqueros, para que no lo puedan pedir más. «ponemos perpetuo silençio para que no selo puedan mas pedir ni demandar» (img. 23; medida, manda, en contra; contesta a a024, a081, a115)

**1557-t24. Alvar Pérez de Espinaredo, procurador, por Juan Mallo, Pedro Arduña, Fernando Arduña, Domingo Feito y los demás vaqueros (entre 1555-03-08 y 1556-07-28).** Habla un abogado o procurador; lo cuenta otro.

- `a153` Los oidores debieron confirmar las sentencias de Corita y de Magallanes en lo que favorecen a los vaqueros. «diviendo los dichos mis oydores confirmar las sentençias de los dichos liçençiado Corita e liçençiado Magallanes en todo aquello que podian ser en favor de los dichos sus partes» (img. 23; medida, pide, a favor; una lectura; contesta a a150, a151)
- `a154` Desde tiempo inmemorial pacen allí por cinco maravedís y uno. «avian stado y estavan en posiçion, uso, costunbre de tienpo memorial [ynmemorial] a aquella parte de paçer con sus ganados» (img. 23; derecho, afirma, a favor; contesta a a083, a084, a151)
- `a155` La costumbre inmemorial tiene fuerza de privilegio. «la dicha [y]nmemorial tenia fuerça de privilegio» (img. 23; derecho, afirma, a favor; contesta a a150, a151)
- `a156` La costumbre se guardó siempre igual, sin variación. «sienpre se avia husado el dicho huso y costunbre uniformemente, sin varia[çi]on alguna» (img. 23; derecho, afirma, a favor; contesta a a042, a088, a089)
- `a157` Si hicieron arrendamientos, fue por fuerza y justo temor, por los apremios del conde. «serian fechos, otorgados por fuerça y justo temor, por las premias quel dicho conde hazia» (img. 23; daño, afirma, a favor; contesta a a042, a046, a084, a092)
- `a158` Los vaqueros son gente muy simple y de poco saber. «vaqueros y gentes tan sinple e de tan poco saber» (img. 23; carácter, afirma, a favor; contesta a a042, a084, a087)
- `a159` Solo arrendaron algunos particulares, y no pueden perjudicar a los demás. «no los otorgavan ni otorgaron todos los dichos sus partes, sino algunos particulares, de los quales no podian perjudicar a los demas» (img. 23; derecho, afirma, a favor; contesta a a042, a065, a084, a116)
- `a160` Son unos pobres vaqueros, y contra ellos cualquier apremio debe tenerse por bastante. «siendo los dichos sus partes unos pobres vaqueros, segund que heran, qualquier premia se divia juzgar por muy bastante» (img. 23; carácter, afirma, a favor; contesta a a084, a092)
- `a161` Aunque hubieran arrendado sin fuerza, no perdían el derecho que ya tenían. «por los tales arrendamientos no perdian ni seles quitava el derecho que ya de antes tenian formado, perfeto e adquirido» (img. 23; derecho, afirma, solo como suposición, a favor; contesta a a041, a042, a084)
- `a162` Siempre reclamaron contra los arrendamientos que les hacían firmar por fuerza. «sienpre reclamaron e se avian quexado de los tales arrendamientos que por fuerça seles hazia hazer» (img. 23; derecho, afirma, a favor; contesta a a084, a087, a095, a096)
- `a163` El derecho no es solo personal, porque se funda en costumbre inmemorial. «no hera solamente personal, pues se fundava en posiçion, uso, costunbre ynmemorial» (img. 23; derecho, afirma, a favor; contesta a a032, a119, a120, a121)
- `a164` El derecho pasa a sus hijos y herederos. «antes pasava a sus hijos heredores» (img. 23; derecho, afirma, a favor; una lectura; contesta a a032, a120, a123)
- `a165` No hace falta que sean concejo ni universidad: basta ser vaqueros del Principado. «no hera neçesario quelos dichos sus partes fuesen conçejo ni universidad, antes bastava ser vaqueros del dicho prinçipado» (img. 23; condición, afirma, a favor; contesta a a035, a091, a121)
- `a166` Antiguamente los puertos eran baldíos y no eran del conde. «antiguamente los dichos puertos heran unos valdios, que ni heran del dicho conde, ni tenia que ver en ellos» (img. 23; derecho, afirma, a favor; contesta a a029, a085, a093, a129)
- `a167` El conde se entrometió en los puertos para usurparlos. «se yntrometia en ello a lo usurpar» (img. 24; derecho, afirma, a favor; una lectura; contesta a a129)

**1557-t25. El presidente y los oidores de la Chancillería de Valladolid, sentencia de revista (1556-07-28).** Habla una autoridad; el texto está copiado. No da razones.

- `a168` Se confirma la sentencia contra los vaqueros, a pesar de las razones que dieron. «sin enbargo de las razones a manera de agravios contra ella dichas y alegados, la devemos confirmar e confirmamos en grado de revista» (img. 24; medida, manda, en contra; una lectura; contesta a a153, a164, a165)

### Alonso García y Francisco de Luna, 1576

**1576-t01. Alonso García, cerero (hasta 1576-02-20).** No se dice quién eligió las palabras; lo cuenta otro. La petición se cuenta en las dos cartas del rey.

- `a001` Aunque nació en Berbería, lo trajeron con un año, a los pechos de su madre, y se crio en la ciudad. «fue traydo a esa dicha ciudad de un año, a los pechos de su madre, donde se crio» (img. 165; origen, afirma, a favor)
- `a002` Es muy buen cristiano y hombre de bien, y sirvió bien. «por ser como fue y es muy buen cristiano y hombre de bien, y por su buen serviçio» (img. 165; mérito, afirma, a favor)
- `a003` Su amo le dio la libertad y también dinero para aprender un oficio. «su amo le dio no solamente livertad, pero le dio [sic: do] con caudal» (img. 165; condición, afirma, a favor; una lectura)
- `a004` Su mujer, aunque hija de padres berberiscos, nació en la ciudad y es natural de ella. «aunque hija de padres ververiscos, naçio y es natural desa» (img. 165; origen, afirma, a favor)
- `a005` Es muy buen oficial de cerero, y tiene posesiones y caudal. «ques muy buen offiçial de çerero y rico de posesiones y caudal» (img. 166; mérito, afirma, a favor)
- `a006` Por haber nacido en Berbería guarda los bandos de no entrar en el reino de Granada, y eso lo perjudica mucho. «guarda los vandos de no entrar en el reyno de Granada, en que reçive mucho daño» (img. 166; daño, afirma, a favor)
- `a007` Él no es de los moriscos del reino de Granada. «el no es de los moriscos del dicho reyno» (img. 166; condición, afirma, a favor)
- `a008` Vino tan pequeño que se le puede llamar natural de estos reinos con más propiedad que berberisco. «de tan tierna hedad que mas propiamente se puede llamar natural destos reynos que no ververisco» (img. 166; origen, afirma, a favor)
- `a009` Que se le permita entrar libremente en el reino de Granada a comprar y vender cera. «fuesemos servido de avilitarle para que pueda entrar libremente en el dicho reyno de Granada y comprar cera» (img. 166; medida, pide, a favor)

**1576-t02. El rey (1576-02-20).** Habla una autoridad; el texto está copiado.

- `a010` Hay que averiguar si es berberisco y si de verdad vino tan niño. «queremos saber si es assi quel dicho Alonso Garçia es ververisco, y vino tan niño a esa ciudad» (img. 166; origen, duda, ninguno; contesta a a001, a008)
- `a011` Hay que averiguar si su oficio necesita entrar en Granada o se puede excusar. «si para el trato de su offiçio es necessario y le conviene entrar en el dicho reyno de Granada o se podria escusar» (img. 166; medida, duda, ninguno; contesta a a006)
- `a012` Hay que averiguar si la licencia traería algún inconveniente o haría que otros pidieran lo mismo. «se siguiria algun ynconviniente o consequençia para que otros puedan pretender lo mismo» (img. 166; daño, duda, ninguno; contesta a a009)

**1576-t03. El corregidor de Alcalá la Real (entre 1576-02-20 y 1576-07-14).** Habla una autoridad; lo cuenta otro.

- `a013` Por la información parece ser cierto lo que él dijo. «por donde parece ser assi lo susodicho» (img. 245; origen, afirma, a favor; contesta a a010)
- `a014` De darle la licencia no se sigue ningún inconveniente. «de darle la dicha licencia para entrar en el dicho reyno no se sigue ningun ynconviniente» (img. 245; daño, afirma, a favor; contesta a a012)

**1576-t04. El rey (1576-07-14).** Habla una autoridad; el texto está copiado.

- `a015` Durante dos años puede entrar en Granada a comprar cera, sebo y otros materiales. «pueda entrar en el dicho reyno de Granada a comprar cera y sevo y los otros materiales» (img. 245; medida, manda, a favor; contesta a a009)
- `a016` Solo puede entrar con licencia del corregidor, y no de otra manera. «con tanto que quando entrare sea con licencia vuestra y no de otra manera» (img. 245; medida, manda, en contra; una lectura)
- `a017` La licencia vale a pesar de la nueva ley sobre dónde han de vivir los moriscos de Granada. «no embargante la nueva pregmatica que se hizo cerca de la vivienda de los moriscos naturales del reyno de Granada» (img. 245; derecho, manda, a favor; contesta a a007)
- `a018` Después de cada viaje ha de volver y presentarse ante el corregidor. «aya de bolver a esa dicha ciudad y presentarse ante vos, para que se entienda que ha buelto a donde fue» (img. 245; medida, manda, en contra; una lectura)
- `a019` Pasados los dos años no puede volver a entrar sin licencia del rey, bajo las penas de esa ley. «no pueda entrar ni entre mas en el dicho reyno sin espresa licencia nuestra, so las penas en la dicha pregmatica declaradas» (img. 245; medida, manda, en contra; contesta a a007, a009)

**1576-t05. Francisco de Luna, que curaba huesos rotos (hasta 1576-07-14).** No se dice quién eligió las palabras; lo cuenta otro.

- `a020` Sirvió al rey en la guerra de Granada curando a quebrados y dislocados. «en la guerra del nos sirvio, siendo official de curar quebrados y desconcertados y çirujia» (img. 245; mérito, afirma, a favor)
- `a021` La propia villa lo llevó allí para que viviera y curara en ella. «le llevo la dicha villa a ella para que viviese y residiese y curase en ella» (img. 245; condición, afirma, a favor)
- `a023` Ya tiene licencia para quedarse en la villa. «le dio licencia para quedar en ella y usar sus officios» (img. 245; derecho, afirma, a favor)
- `a024` En la villa no hay ninguna otra persona natural de aquel reino. «no ay alli ninguna persona de los naturales dese reyno mas que el» (img. 245; daño, afirma, a favor)
- `a025` La villa lo necesita. «a la necesidad que del ay en la dicha villa» (img. 245; mérito, afirma, a favor)
- `a026` Que se le dé licencia para quedarse con su mujer y sus hijos. «fuesemos servido de darle licencia para quedar en ella con su muger e hijos» (img. 245; medida, pide, a favor)

**1576-t06. El comendador mayor de Castilla (hasta 1576-07-14).** Habla una autoridad; lo cuenta otro. Lo cuenta Francisco de Luna.

- `a022` Se le dio licencia para quedarse en Quesada y usar sus oficios. «el comendador mayor de Castilla le dio licencia para quedar en ella y usar sus officios» (img. 245; medida, manda, a favor; una lectura)

**1576-t07. El rey (1576-07-14).** Habla una autoridad; el texto está copiado.

- `a027` Por ahora, y hasta que se mande otra cosa, no se saque de Quesada a él ni a su familia. «por agora y asta que otra cosa se provea, el dicho Francisco de Luna ni su muger e hijos no sean sacados» (img. 245; medida, manda, a favor; contesta a a026)

### Los hermanos Bustamante, 1592

**1592-t01. Juan, Gonzalo y Amador de Bustamante (hasta 1592-06-02).** No se dice quién eligió las palabras; lo cuenta otro.

- `a001` Ellos y sus padres han vivido allí en paz muchos años y son vecinos. «haviendo vivido y morado en el quieta y pacificamente de muchos años a esta parte, como lo hizieron sus padres, donde estan avezindados» (img. 1158; condición, afirma, a favor)
- `a002` Viven de su oficio de herreros. «sustentandose de su offiçio de herreros, se temen que» (img. 1158; carácter, afirma, a favor)
- `a003` Temen que las justicias los molesten so color de que son gitanos. «so color de que son gitanos vos las dichas justiçias les molestareis» (img. 1158; motivo, afirma, a favor)
- `a004` Son hombres honrados, de buena vida y fama. «siendo como son hombres honrados y de buena vida y fama» (img. 1158; mérito, afirma, a favor)
- `a005` Que los dejen vivir en el concejo como vecinos, sin molestarlos. «mandar les dexeis vivir en el dicho conçejo como a vezinos del, sin molestarles» (img. 1158; medida, pide, a favor)

**1592-t02. El corregidor del Principado de Asturias (hasta 1592-06-02).** Habla una autoridad; lo cuenta otro.

- `a006` Son hermanos y descendientes de gitanos. «offiçio y descendientes de gitanos, y se criaron desde niños en la dicha ciudad de Oviedo» (img. 1158; origen, afirma, no está claro; contesta a a003)
- `a007` Se criaron desde niños en Oviedo y en el Principado. «se criaron desde niños en la dicha ciudad de Oviedo y en el dicho prinçipado» (img. 1158; origen, afirma, a favor; contesta a a001)
- `a008` Se avecindaron en Quirós y allí residen. «se avezindaron en el dicho conçejo de Quiros, donde residen» (img. 1158; condición, afirma, a favor; una lectura; contesta a a001)
- `a009` Usan el oficio de herreros, son de buena vida y dos de ellos están casados. «son herreros y usan el dicho offiçio, y son de buena vida, y los dos dellos casados» (img. 1158; carácter, afirma, a favor; contesta a a002, a004)

**1592-t03. El rey (1592-06-02).** Habla una autoridad; el texto está copiado.

- `a010` Que los dejen vivir en Quirós como hasta ahora. «dexeis y consintais estar, vivir y residir en el dicho conçejo de Quiros a los dichos Juan y Gonçalo y Amador de Bustamante» (img. 1158; medida, manda, a favor; contesta a a005)

### Jorge de Soto y Francisco Hernández, 1595

**1595-t01. García Ruiz de Rojas, alcalde mayor de Mombeltrán (1595-05-30).** Habla una autoridad; lo cuenta otro.

- `a001` Unos gitanos andan vagando por la villa, contra las leyes del rey. «ziertos xitanos andaban bagando en la dicha villa contra el tenor de las prematicas nuestras» (img. 5; derecho, afirma, en contra; una lectura)
- `a002` Que los pongan en la cárcel y les embarguen los bienes, para castigarlos. «para que fuessen castigados mandosse pusiesen en la carzel e les secretasen sus bienes» (img. 5; medida, manda, en contra; una lectura)

**1595-t02. Juan Fernández Clavijo, fiscal (entre 1595-05-30 y 1595-06-22).** Habla una autoridad; lo cuenta otro.

- `a003` Desde hace un año andan juntos y vagando por el reino. «andaban e abian andado juntos e bagando juntos por estos rreynos» (img. 7; carácter, afirma, en contra; una lectura)
- `a004` No tienen oficio ni señor ni trato con que ganarse la comida. «sin tener ni exerzer ofizio alguno ni serbir a señor ni tener trato ni ministerio de donde poder ganar de comer» (img. 7; carácter, afirma, en contra; una lectura)
- `a005` Piden limosna y se la quitan a los que la necesitan. «antes lo abian pedido e pedian de limosna, quitandolo a los que tenian nezesidad dello» (img. 7; daño, afirma, en contra; una lectura)
- `a006` Del andar vagando resultan otros excesos y delitos. «haziendo otros exzessos e delitos que resultaban del andar bagando» (img. 7; daño, afirma, en contra; una lectura)
- `a007` Que se les den las penas mayores, para castigo de ellos y ejemplo de otros. «para que a ellos fuese castigo e a otros exenplo» (img. 8; medida, pide, en contra; una lectura)

**1595-t03. Juan Gómez de Oropesa, procurador y curador, por Jorge de Soto y Francisco Hernández (entre 1595-05-30 y 1595-06-22).** Habla un abogado o procurador; lo cuenta otro.

- `a008` Que los absuelvan y los suelten. «los debia ansolber e dar por libres a los dichos sus partes» (img. 10; medida, pide, a favor; una lectura; contesta a a007)
- `a009` No son vagabundos, sino oficiales de herrero y trabajadores. «sus partes no eran bagamundos, e antes eran ofiziales de herreros e trabaxadores» (img. 11; carácter, afirma, a favor; una lectura; contesta a a003, a004)
- `a010` Andan buscando dónde trabajar, en su oficio o en lo que sea. «andaban procurando e buscando a donde trabaxar, ansi a su ofizio como a otro qualquier trabaxo» (img. 11; carácter, afirma, a favor; una lectura; contesta a a003)
- `a011` Francisco Hernández no es gitano, sino castellano español, nacido en estos reinos. «el dicho Francisco Hernandes no era xitano, sino castellano español, nazido en estos reynos de España» (img. 11; origen, afirma, ninguno; una lectura; contesta a a001)
- `a012` Aunque fuera gitano, lo que niega, no se le puede castigar por eso sin un delito. «en caso negado que fuera xitano, no por esso abia de ser» (img. 11; derecho, afirma, solo como suposición, a favor; una lectura; contesta a a001)
- `a013` A cualquier persona le está permitido andar por el reino buscando trabajo y comida. «es permitido, e era, a qualquiera persona el andar por el rreyno procurando de trabaxar e ganar de comer» (img. 12; derecho, afirma, a favor; una lectura; contesta a a001, a003)
- `a014` Jorge de Soto iba a ver a una hermana suya que vivía en Los Mijares. «a ber a una [?] hermana suya, que bibia en el lugar de los Mixares» (img. 12; motivo, afirma, a favor; una lectura; contesta a a003)

**1595-t04. García Ruiz de Rojas, alcalde mayor de Mombeltrán (1595-06-22).** Habla una autoridad; el texto está copiado.

- `a015` El fiscal probó bien su acusación, y los gitanos no probaron sus defensas. «probo bien y sufizientemente su acusazion» (img. 15; derecho, afirma, en contra; una lectura; contesta a a009)
- `a016` Que saquen a Jorge de Soto a la vergüenza por las calles, por gitano y vagabundo. «sea traydo a la berguenza por las calles publicas acostunbradas por xitano e bagabun-» (img. 16; medida, manda, en contra; una lectura; contesta a a008, a012)
- `a017` Que reme seis años en las galeras, sin sueldo. «sea llebado a las galeras del rrey nuestro señor, donde sirba al rremo sin sueldo ni salario alguno por tienpo de seys años» (img. 17; medida, manda, en contra; una lectura; contesta a a008)
- `a018` Destierra para siempre a Francisco Hernández de la villa y su tierra. «condeno al dicho Francisco Hernandez en destierro perpetuo desta villa y su juridizion e terminos» (img. 17; medida, manda, en contra; una lectura; contesta a a008, a011)

**1595-t05. Lucas Jiménez, procurador, por Jorge de Soto (entre 1595-06-22 y 1595-09-05).** Habla un abogado o procurador; lo cuenta otro.

- `a019` Lo habían soltado de las galeras a fines del año anterior. «abia sido suelto de las galeras por fin» (img. 21; condición, afirma, a favor; una lectura; contesta a a003)
- `a020` Es viejo y estuvo enfermo, y fue a Los Mijares a reponerse junto a su hija casada. «por ser tan biejo como era, y [que] se abia ydo al lugar de los Mixares, a donde tenia una hija cassada, para poder conbalezer e rremediarse» (img. 22; motivo, afirma, a favor; una lectura; contesta a a003)
- `a021` Fue él quien acudió a la justicia a pedir vecindad, y entonces lo prendieron. «abia acudido a la dicha billa de Monbeltran a la justicia de la villa a pedir le diessen bezindad» (img. 22; condición, afirma, a favor; una lectura; contesta a a001)
- `a022` Siempre vivió de su trabajo, sin hacer daño a nadie. «abia bibido sienpre muy bien de su trabaxo, sin azer agrabio a nayde [?]» (img. 23; carácter, afirma, a favor; una lectura; contesta a a004, a006)
- `a023` No andaba vagando cuando lo prendieron. «no abia andado ni andaba bagando quando le abian prendido» (img. 23; carácter, afirma, a favor; una lectura; contesta a a003)
- `a024` Tiene más de sesenta años y el brazo izquierdo manco de un balazo recibido en galeras. «era un honbre muy biejo e de hedad de mas de sesenta años, y que tenia el brazo yzquierdo manco de un balazo» (img. 24; daño, afirma, a favor; una lectura; contesta a a017)
- `a025` Es buen cristiano, de buena vida y fama. «era buen cristiano e de buena bibienda e de opinion e fama» (img. 24; mérito, afirma, a favor; una lectura)
- `a026` Que se revoque la sentencia y lo den por libre. «diessemos por libre al dicho su parte de todo lo contra el pedido e acussado» (img. 24; medida, pide, a favor; una lectura; contesta a a016, a017)

**1595-t06. Martín de Busto, fiscal del rey, por el rey (entre 1595-06-22 y 1595-09-05).** Habla un abogado o procurador; lo cuenta otro.

- `a027` Que se confirme la sentencia. «nos debiamos mandar confirmar la sentenzia en el dicho pleyto» (img. 25; medida, pide, en contra; una lectura; contesta a a026)
- `a028` Siendo gitano, andaba vagando sin avecindarse como mandan las leyes. «siendo el susodicho xitano andaba bagando sin se abezindar conforme» (img. 26; derecho, afirma, en contra; una lectura; contesta a a021, a023)
- `a029` Hurtaba las caballerías que hallaba en el campo, y lo cogieron con algunas. «hurtando e robando las cabalgaduras que allaba en el canpo, e con algunas dellas abia ssido aprehendido» (img. 27; daño, afirma, en contra; una lectura; contesta a a022)
- `a030` Ya estuvo en galeras y quebrantó el destierro. «el susodicho abia estado en galeras e abia quebrantado el destierro» (img. 27; carácter, afirma, en contra; una lectura; contesta a a025)

**1595-t07. Los alcaldes del crimen de la Chancillería de Valladolid (1595-09-05).** Habla una autoridad; el texto está copiado. No da razones.

- `a031` Se revoca la sentencia del alcalde mayor. «debemos de rrebocar su juyzio e sentenzia del dicho alcalde mayor, e la damos por ninguna» (img. 30; medida, manda, a favor; una lectura; contesta a a016, a017, a027)
- `a032` Se absuelve a Jorge de Soto de la instancia de este juicio. «debemos de ansolber e ansolbemos al dicho Jorze de Soto de la ynstanzia deste juyzio» (img. 30; medida, manda, a favor; una lectura; contesta a a026, a027)
- `a033` Ha de tomar vecindad y guardarla, o irá seis años a galeras. «al qual le mandamos tome bezindad e la guarde e cunpla e no la quebrante, so pena de seys años de galeras» (img. 30; medida, manda, en contra; una lectura; contesta a a021, a028)

### Catalina González, 1632

**1632-t01. Fernando de Velasco, teniente de corregidor de Segovia (1629-08-16).** Habla una autoridad; lo cuenta otro.

- `a001` Puede comparecer en juicio y dar poder como persona libre y no sujeta. «como perssona libre y no ssuxeta pueda pareçer en juicio y dar poder» (img. 3; condición, manda, a favor)

**1632-t02. Juan Pérez de San Juan, procurador, por Catalina González (hacia 1629-08).** Habla un abogado o procurador; lo cuenta otro.

- `a002` Gozaba de su libertad natural, y no hubo guerra justa ni otra causa por la que la perdiera. «goçando de ssu natural libertad, sin yntervenir guera justa ni otra caussa por donde ssu parte la pudiesse ni deviesse perder» (img. 3; condición, afirma, a favor)
- `a003` La sacaron de su patria con engaño y la llevaron a Francia. «la saco por engaño de su patria y llevo al dicho reyno de Francia» (img. 3; daño, afirma, a favor; una lectura)
- `a004` Aunque hubiera sido esclava, lo que niega, habría dejado de serlo solo con llegar a Francia. «quando su parte ubiesse sido exclava, que negava, con esso solo dexara de ser» (img. 3; derecho, afirma, solo como suposición, a favor)
- `a005` En Francia no hay esclavos ni puede haberlos, de Etiopía ni de ninguna otra nación. «no avia ni podia aver exclavos de la nacion de Etiopia ni de otra alguna» (img. 3; derecho, afirma, a favor)
- `a006` Quien llega a aquel reino recobra la libertad, como si volviera a su patria. «con ssolo llegar a aquel reyno, como sse bolbieran a ssu patria, recuperan, cobran y consiguen su livertad» (img. 3; comparación, afirma, a favor; una lectura)
- `a007` En Francia sirvió quince años como persona libre. «se avia servido della como de persona libre quince años» (img. 3; condición, afirma, a favor)
- `a009` Se puso a servir por salario y concierto, como persona libre. «su parte se avia puesto a sservir como tal persona libre por ssu ssalario y concierto» (img. 3; condición, afirma, a favor; una lectura)
- `a010` El vendedor fingió que era su esclava, sin más título que decirlo. «deciendo y fingiendo ser su parte su esclava, sin sserlo ni tener el titulo alguno mas que decirlo» (img. 3; derecho, afirma, a favor; contesta a a019)
- `a011` Era muy joven, no sabía español y nunca había visto ventas ni engaños así. «por su poca edad y no saver la lengua española, ni aver en su vida visto ssemegantes bentas ni engaños» (img. 3; carácter, afirma, a favor)
- `a012` Siempre dijo que era libre y reclamó contra la venta. «sienpre avia persseberado en que hera libre y avia reclamado contra la dicha venta» (img. 3; condición, afirma, a favor)
- `a013` Siendo libre, no se la podía vender por esclava. «su parte ssiendo libre no avia podido sser bendida por exclaba» (img. 3; derecho, afirma, a favor; contesta a a019)
- `a014` Vender a una persona libre es un delito de los mayores. «avia cometido grave delito de plaxiaro [plagiario], que era de los mayores» (img. 3; daño, afirma, a favor; una lectura)
- `a015` Que le paguen doce ducados al año, que es lo que ganaban criadas semejantes en la ciudad. «a raçon de a doce ducados cada uno, que era lo que ganavan semexantes criadas en la dicha ciudad» (img. 4; medida, pide, a favor)
- `a016` Que el comprador no estorbe su libertad ni se sirva de ella sino como libre. «no ynpidiesse mi asa [?] su parte en ssu libertad, ni ussar della sino como libre, pues lo hera» (img. 4; medida, pide, a favor)

**1632-t03. Juan Yanes, de La Rochela, al morir (hasta 1617).** Habla la parte misma; lo cuenta otro. Lo cuenta el procurador de Catalina.

- `a008` Al morir la dejó por libre y declaró que lo era. «asta que murio, lo dexo y declaro como era libre» (img. 3; condición, afirma, a favor; una lectura)

**1632-t04. Otro portugués, cuando la vendieron (no se dice su nombre) (1617).** Habla la parte misma; lo cuenta otro. Quizá la frase hable del vendedor. Lo cuenta el procurador de Catalina.

- `a017` Decía que la había comprado en Francia. «que decia que la avia conprado en Francia» (img. 4; derecho, afirma, en contra; una lectura)

**1632-t05. Catalina González, cuando la vendieron (1617).** Habla la parte misma; lo cuenta otro. Lo cuenta su procurador.

- `a018` La venta era engaño y falsedad, porque en Francia no había esclavos y ella era libre. «era engaño y falssedad, porque en Francia no avia esclavos y ella era libre» (img. 4; condición, afirma, a favor; contesta a a017)

**1632-t06. Antonio Fernández Castaño, vendedor (1617-07-04).** Habla la parte misma; el texto está copiado.

- `a019` Catalina es una esclava de color moreno y propiedad suya. «una esclava color moreno, llamada Catalina, que es mia propia» (img. 4; derecho, afirma, en contra)
- `a020` Asegura que nadie disputará que es esclava. «la dicha esclava ssera cierta y segura y no pedida por perssona alguna» (img. 4; derecho, afirma, en contra)

**1632-t07. Juan Pérez de San Juan, procurador, por Catalina González (entre 1629 y 1630).** Habla un abogado o procurador; lo cuenta otro.

- `a021` La propia declaración del vendedor muestra que no hay título sobre ella. «por la dicha declaracion costava no aver titulo para poder a ssu parte por exclava» (img. 5; derecho, afirma, a favor; contesta a a023)
- `a022` Si vino de Francia, donde no hay esclavos, está claro que no lo es. «pues en Francia no avia exclavos, manifestava no lo sser su parte» (img. 5; derecho, afirma, solo como suposición, a favor; contesta a a023)
- `a024` La escritura dice que la vendió como esclava suya, y no en nombre de otro. «averla vendido por si mismo y como exclava ssuya propia» (img. 5; derecho, afirma, a favor; contesta a a023)
- `a025` Vender por esclavas a personas libres es delito de pena capital y pérdida de bienes. «el delito era era [sic] notorio y tan grande, que en el avia pena capital y perdimiento de vienes» (img. 5; daño, afirma, a favor)

**1632-t08. Antonio Fernández Castaño, vendedor (entre 1629 y 1630).** Habla la parte misma; lo cuenta otro. Lo cuenta la parte contraria.

- `a023` La vendió por carta de Antonio Suárez, vecino de La Rochela, como esclava de él. «el vender a ssu parte avia sido por carta de un Antonio Suareç, portuges, vecino de la Rochella» (img. 5; derecho, afirma, en contra; contesta a a010)

**1632-t09. Antonio Fernández, procurador, por Jerónimo de Alcalá, comprador (entre 1629 y 1630).** Habla un abogado o procurador; lo cuenta otro.

- `a026` Era libre, porque donde nació todos lo son. «la qual avia bendido por exclava siendo libre, porque donde navan [nacían ?] lo eran» (img. 6; origen, afirma, a favor; contesta a a019)
- `a027` La trajo de Francia, donde no había esclavos ni cautivos. «por la aver traido de Francia, donde no avia esclavos ni cautibos» (img. 6; derecho, afirma, a favor; contesta a a019)
- `a028` Si era libre en Francia, también debe serlo en España. «donde siendo libre en Francia avia de sser lo tanbien en Espana» (img. 6; derecho, afirma, a favor)
- `a029` El vendedor cometió engaño y hurto de persona al callar que era libre. «avia cometido en no declararlo a su parte delito de engaño y dolo y estelionato y urto de perssona» (img. 6; daño, afirma, a favor; una lectura)
- `a030` El vendedor no dio más título que la venta ni declaró las calidades de Catalina. «sin dar titulo a ssu parte mas de la dicha benta, ni declararle las calidades» (img. 6; derecho, afirma, no está claro; una lectura)
- `a031` Catalina no quiere servir porque dice que es libre. «no queria sservir la dicha negra por decir quera libre» (img. 6; motivo, afirma, ninguno)
- `a032` Que el vendedor devuelva los 1.400 reales y pague los daños. «bolber a ssu parte los mill y quatrocientos reales de plata doble, y mas los daños que en racon dello se le siguian» (img. 6; medida, pide, ninguno; una lectura)

**1632-t10. Juan Díaz González, procurador, por Catalina González (entre 1630 y 1632).** Habla un abogado o procurador; lo cuenta otro.

- `a033` Un pleito sobre la libertad merece que se le dé nuevo plazo. «siendo la dicha caussa sobre la liberdad de su parte, por la calidad de ella le conpetia restitucion» (img. 9; derecho, afirma, a favor)
- `a034` Es persona miserable y trata de su libertad, y por eso se le debe conceder. «por ser, perssona misserable y que tratava la caussa de su libertad, se le devia conceder» (img. 9; carácter, afirma, a favor)

**1632-t11. Gregorio Fernández de Gamboa, procurador, por Antonio Fernández Castaño, vendedor (entre 1630 y 1632).** Habla un abogado o procurador; lo cuenta otro.

- `a035` Lleva más de doce años tenida por esclava, sin contradicción. «en possession de tal avia estado de mas de doce años a que lla [aquella] parte ssin contradicion alguna» (img. 9; derecho, afirma, en contra; contesta a a012)
- `a036` En las ventas nunca reclamó ni dijo que fuera libre. «xamas en las ventas que de ella sse avian [hecho] avia reclamado ni dicho que hera libre» (img. 9; condición, afirma, en contra; contesta a a012)
- `a037` Es esclava, adquirida por títulos justos. «por sser tal esclava, avida y adquerida por justos y derechos titulos» (img. 9; derecho, afirma, en contra; contesta a a010)
- `a038` Quien reclama la libertad debe probarla de modo concluyente. «que avia reclamado a la libertad, devia provar la concluyentemente» (img. 9; derecho, afirma, en contra; contesta a a002)
- `a039` Catalina nunca estuvo en Francia. «la parte contraria xamas avia estado en el reyno de Francia» (img. 10; origen, afirma, en contra; contesta a a005)
- `a040` Aunque hubiera estado allí de paso o por presa de piratas, no podía gozar de sus privilegios. «quando hubiesse estado de passo o por pressa de piratas, no podia gocar de los previlexios del dicho rreyno» (img. 10; derecho, afirma, solo como suposición, en contra; contesta a a004, a005)
- `a041` En Francia no hay tal privilegio de libertad. «ademas que en el ninguno avia de libertad» (img. 10; derecho, afirma, en contra; contesta a a005)
- `a042` Si lo hubiera, solo valdría dentro de aquel reino y no en los nuestros. «devia praticar dentro del dicho reyno ssin estendersse a los nuestros» (img. 10; derecho, afirma, solo como suposición, en contra; contesta a a005, a028)
- `a043` Al volver a España y a poder de sus dueños, los esclavos recaen en la servidumbre. «viniendo a Espana y a poder de sus duenos cessaria el dicho previllegio y bolberian a reincidir en la sserbidunbre» (img. 10; derecho, afirma, solo como suposición, en contra; contesta a a004)
- `a044` Recobrar la libertad al volver solo vale para los esclavos que vuelven a su propia patria. «la qual procedia ssolo en los exclavos que bolvian a su patria» (img. 10; comparación, afirma, en contra; contesta a a004, a006)

**1632-t12. Los jueces de la Chancillería de Valladolid, primera sentencia (entre 1630 y 1632).** Habla una autoridad; el texto está copiado. No da razones.

- `a045` La escritura de venta es nula. «la damos por ninguna y de ningun balor ni efecto» (img. 10; derecho, manda, a favor; contesta a a019)
- `a046` Catalina González es libre. «aciendo justicia declaramos por libre a la dicha Catalina Goncalez, morena» (img. 10; condición, manda, a favor; contesta a a002, a016)
- `a047` El vendedor no ha de perturbarla en su libertad. «a que no la ynquiete mi perturbe en la dicha libertad» (img. 10; medida, manda, a favor; una lectura)
- `a048` Ha de pagarle seis ducados por año, pero solo desde que se contestó el pleito. «en los salarios, a raçon de a sseis ducados por año, desde la contestacion de [este] pleito» (img. 10; medida, manda, a favor; contesta a a015)

**1632-t13. Juan Díaz González, procurador, por Catalina González (entre 1630 y 1632).** Habla un abogado o procurador; lo cuenta otro.

- `a049` Que le paguen los salarios desde el día en que la vendieron. «no avian condenado a la parte contraria en todos los salarios desde el dia que le avia vendido hasta agora» (img. 11; medida, pide, a favor; contesta a a048)

**1632-t14. Gregorio Fernández de Gamboa, procurador, por Antonio Fernández Castaño, vendedor (entre 1630 y 1632).** Habla un abogado o procurador; lo cuenta otro.

- `a050` Lleva más de doce años en posesión de esclava. «en tal posesion avia estado de mas de doce años a que lla (?) parte» (img. 11; derecho, afirma, en contra; contesta a a046)
- `a051` En las ventas nunca reclamó ni se resistió. «nunca en las ventas que della se avian hecho avia reclamado ni resistido» (img. 11; condición, afirma, en contra; contesta a a012)
- `a052` Pidió dinero al vendedor a cambio de dejar el pleito. «avia pedido a su parte la diese algun dinero con que no trataria del pleito y la causa» (img. 11; motivo, afirma, en contra; contesta a a012)
- `a053` Pleitea porque la persuadió su amo, el doctor Alcalá. «a persuasion del dotor Alcala, su amo, dandole causa del mal servicio (?)» (img. 11; motivo, afirma, en contra)
- `a054` Ella misma decía siempre que era esclava, y nunca que era libre. «la parte sienpre se declarado y dicho hera tal esclava y nunca a dicho que era libre» (img. 11; condición, afirma, en contra; contesta a a012)
- `a055` No estuvo en Francia el tiempo necesario para gozar de sus privilegios. «menos passo ni tienpo de goçar de los privilexios de la libertad que pretendia» (img. 11; derecho, afirma, en contra; contesta a a004, a005)
- `a056` En Francia no hay tal privilegio de libertad. «en el reyno de Francia ninguno avia de libertad» (img. 11; derecho, afirma, en contra; contesta a a005)
- `a057` Si lo hubiera, no se extendería a nuestros reinos. «se devia praticar en el dicho rreyno sin estenderse a los nuestros» (img. 11; derecho, afirma, solo como suposición, en contra; contesta a a005, a028)
- `a058` Al volver a poder de sus dueños cesaba el privilegio y volvían a la esclavitud. «cesava el dicho privilegio y bolverian a la esclavitud y servidunbre de sus dueños» (img. 11; derecho, afirma, solo como suposición, en contra; contesta a a004)
- `a059` Eso solo vale para los esclavos que vuelven a su patria. «la qual solamente procedia en los esclavos que bolvian a su patria» (img. 11; comparación, afirma, en contra; contesta a a004, a006)
- `a060` Hablaba muy bien la lengua española. «la parte contraria hablava muy bien la lengua española» (img. 11; carácter, afirma, en contra; contesta a a011)
- `a061` Nunca mostró pena, porque sabía que era esclava. «ni ella xamas avia mostrado sentimiento por conocer ser esclava» (img. 11; carácter, afirma, en contra; contesta a a018)
- `a062` Venderla no fue delito, porque era suya. «ni le avia cometido en vender a la parte contraria, pues hera suya, adquirida por» (img. 11; derecho, afirma, en contra; contesta a a013, a014)
- `a063` Que se la declare esclava. «declarando por esclava a la parte contraria» (img. 12; medida, pide, en contra; una lectura; contesta a a046)

**1632-t15. Los jueces de la Chancillería de Valladolid, sentencia de revista (1632).** Habla una autoridad; el texto está copiado. No da razones.

- `a064` La sentencia que la declaró libre es justa y se confirma, a pesar de lo alegado en contra. «fue y es buena, justa y derechamente dada y pronunciada, y sin enbargo de las rraçones a manera de agravios contra ella dichas» (img. 12; derecho, manda, a favor; contesta a a050)

### Pedro de Mendoza, 1655

**1655-t01. Pedro de Mendoza (hasta 1655-10-04).** No se dice quién eligió las palabras; el texto está copiado. Hay dos versiones con las mismas razones: la imagen 4 y, en papel sellado, la imagen 5. Se cuentan una vez.

- `a001` Es indio de nación, natural de Filipinas. «yndio de nacion, natural de las Filipinas en Yndias» (img. 4; origen, afirma, a favor; una lectura)
- `a002` Lo prendieron y lo herraron solo porque don Sebastián dijo que era su esclavo. «ysieron muchas molestias y beiaciones, solo por dessir el dicho don Sebastian Vrtado de Corcuera ser su [e]sclavo» (img. 4; daño, afirma, a favor)
- `a003` Que don Sebastián muestre los papeles por los que es su esclavo. «mande al dicho don Sebastian muestre papeles por donde soy su [e]sclavo» (img. 4; medida, pide, a favor)
- `a004` Por cédulas del rey son libres todos los indios. «por sedulas de su Magestad son libres todos los yndios» (img. 4; derecho, afirma, a favor)

**1655-t02. El rey, decreto de 16 de febrero de 1635 (1635-02-16).** Habla una autoridad; lo cuenta otro. Lo cuenta don Sebastián.

- `a005` Roban en las islas que obedecen al rey y se llevan cautivos a indios cristianos, niños y mujeres. «hacian rrovos en las de la ovediencia de V.M., y se llevavan los indios christianos cautivos, niños y mugeres» (img. 6; daño, afirma, en contra)

**1655-t03. Sebastián Hurtado de Corcuera (hasta 1655-10).** Habla la parte misma; el texto está copiado.

- `a006` Los niños se repartieron con la obligación de enseñarles la doctrina y bautizarlos. «con obligacion de que les enseñasen la doctrina y los hiciesen baupticar» (img. 7; mérito, afirma, en contra)
- `a007` Se sirve de ellos más como hijos que como esclavos. «sirviendose de ellos mas como de hijos que esclavos» (img. 7; carácter, afirma, en contra; contesta a a002)
- `a008` Los tomaron en guerra viva y justa, mandada por el rey contra indios mahometanos. «en guerra viva, justa, y mandada hacer por V.M. a estos indios maometanos» (img. 8; derecho, afirma, en contra; contesta a a004)
- `a009` Si allá son esclavos perpetuos en todas las Indias, parece que lo deben ser en España. «de la manera que alla son esclavos perpetuos en todas las indias, parece que lo deven ser en España» (img. 8; comparación, afirma, en contra; contesta a a004)
- `a010` Les ha prometido la libertad para después de sus días, si viven cristianamente en su casa. «les a prometido livertad para despues de sus dias, solo porque vivan christianamente en su cassa» (img. 8; medida, afirma, en contra)
- `a011` Los que han muerto en su casa dieron muchas muestras de salvación. «a sido con mucha demostracion de su salvacion» (img. 8; mérito, afirma, en contra; una lectura)
- `a013` A Manuel lo compró el general Mendiola por 130 pesos, el precio asentado de estos esclavos. «comprado por el general don Pedro de Mendiola por 130 pesos de plata, que es el precio asentado en que se venden los tales esclavos» (img. 8; derecho, afirma, en contra)
- `a014` Manuel sirve como esclavo desde hace diecinueve años. «aviendo 19 años que sirve como esclavo que es» (img. 8; derecho, afirma, en contra)
- `a015` A todos los de su tierra que se cautivan peleando se los tiene por esclavos legítimos. «todos los de su tierra se dan por esclavos lexitimos quando se cauptivan peleando» (img. 8; origen, afirma, en contra)
- `a016` El demasiado cariño los hace ingratos, y por eso le ponen pleitos injustos. «el demassiado cariño que les muestra les hace ser ingratos, poniendole pleitos tan injustos» (img. 9; motivo, afirma, en contra)
- `a017` No es razón que unos cristianos nuevos, ayer moros, desacrediten a un buen cristiano y vasallo. «no es raçon que unos nuevos christianos, ayer moros, desacrediten la opinion de christiano y buen vassallo» (img. 9; mérito, afirma, en contra)
- `a018` Si el Consejo decide que son libres, los entregará de buena voluntad. «los entregara y embiara de ella con mui buena voluntad» (img. 9; medida, afirma, a favor; una lectura)
- `a019` Le causan más gasto que servicio. «le son de mayor gasto que servicio» (img. 9; motivo, afirma, en contra)
- `a020` Los retiene para que no vuelvan a su tierra y se condenen. «porque no se pierdan y buelvan a su tierra con tanto peligro de condenarse» (img. 9; daño, afirma, en contra)

**1655-t04. Quien pidió en Sevilla el castigo (no se dice su nombre) (hasta 1655).** No se dice quién eligió las palabras; lo cuenta otro. Lo cuenta don Sebastián.

- `a012` Que lo hierren en el rostro para que no vuelva a huir. «que se herrase en el rrostro porque no se bolviese a huir» (img. 8; medida, pide, en contra)

**1655-t05. Pedro de Mendoza (hacia 1655-10).** Habla la parte misma; lo cuenta otro.

- `a021` Es indio, natural de Joló, y no conoció a sus padres. «que es yndio natural de Jolo; que no conocio a sus padres» (img. 11; origen, afirma, a favor)
- `a022` Huyó a Sevilla porque le daban mala vida. «por darle mala vida se huyo y fue a Sivilla» (img. 11; daño, afirma, a favor; una lectura; contesta a a007)
- `a023` Como indio, debe gozar de libertad. «que como indio debe goçar de libertad» (img. 11; derecho, afirma, a favor)

**1655-t06. Quien hizo la averiguación (parece Pedro de Barreda Ceballos) (1655-10).** Habla una autoridad; el texto está copiado.

- `a024` Que don Sebastián dé razón del título por el que lo tiene por esclavo. «diese raçon del titulo que tenia para tenerle por esclabo» (img. 11; derecho, pide, ninguno; una lectura; contesta a a003)
- `a032` Si Pedro tiene algo que pedir, se le guardará justicia y lo defenderán el letrado y el procurador de pobres. «se le guardara, y defendera por el letrado y procurador de pobres» (img. 13; medida, afirma, a favor)

**1655-t07. Sebastián Hurtado de Corcuera (hacia 1655-10).** Habla la parte misma; lo cuenta otro.

- `a025` Los de Joló, Mindanao y Camucones robaban, mataban y cautivaban a los que obedecían al rey. «por los muchos rrobos, muertes y cautiberios que hacian a los obedientes a su Magestad» (img. 11; daño, afirma, en contra)
- `a026` Los indios de la isla son moros, y al conquistarla tomó a muchos por esclavos. «los indios naturales, que son moros, tomo muchos dellos por esclabos» (img. 11; derecho, afirma, en contra; contesta a a004, a023)
- `a027` Vender a algunos para pagar la jornada es costumbre asentada. «dellos se bendieron, como es costumbre asentada, para pagar» (img. 11; derecho, afirma, en contra; una lectura)
- `a028` De estos esclavos no puede haber más título que el ser justa la guerra. «no pueden tener mas titulo que ser la guerra justa» (img. 12; derecho, afirma, en contra; contesta a a003, a024)
- `a029` Pedro es su esclavo por ser hijo de una esclava mora de la reina de Joló. «que es su esclavo, hijo de una esclava mora de la rreyna de Jolo» (img. 12; origen, afirma, en contra; contesta a a023)
- `a030` Cautivó a la madre en Joló, cuando llevaba a Pedro al pecho. «siendo su esclava, por aberla cautibado en Jolo, y traya al pecho al dicho Pedro de Mendoça» (img. 12; derecho, afirma, en contra; una lectura; contesta a a021)

**1655-t08. Mariana, esclava en casa de don Sebastián (hacia 1655-10).** Habla la parte misma; lo cuenta otro.

- `a031` Ella y la madre de Pedro eran las dos esclavas de la reina de Joló. «fue compañera de la madre del dicho Pedro de Mendoça, y que ambas eran esclabas de la rreyna de Jolo» (img. 12; origen, afirma, en contra; contesta a a021)

## Añadido el 27 de diciembre de 2026

En el documento de 1545, la orden de soltar a los hombres (`1545-a005`) solo estaba unida a lo que las mujeres ofrecen (`1545-a003`). Ahora también lo está a su ruego: que son «mugeres pobres y sin refugio ninguno, y a peligro de perderse» (`1545-a002`). Sin ese enlace, el ruego parecía no tener respuesta. La orden habla de «clemencia y piedad» y no nombra el peligro, así que el enlace es deducción nuestra. No se ha leído ningún documento nuevo.
