# Quién dice qué en veintidós textos

- **Hecho por:** claude-opus-5-6, 27 de diciembre de 2026
- **Pedido y aprobado por:** la persona dueña del proyecto, el 27 de diciembre de 2026
- **De dónde salen las palabras:** de pasajes que ya estaban en la base. No se volvieron a mirar las imágenes
- **Cómo se lee este archivo:** [docs/SAYINGS.es.md](../../docs/SAYINGS.es.md)

## Qué hay aquí

Son los textos con los que se probó el modelo nuevo: diecisiete trozos de documentos y cinco de obras literarias. Cada uno está descompuesto en quién habla, qué dice y si lo afirma, lo niega, lo pone en condicional, lo pide o lo prohíbe.

**No añade ninguna afirmación a la base y no cambia ninguna.** Es otra lectura de palabras que ya estaban. Tampoco es una muestra: los textos se eligieron por difíciles y por distintos entre sí, así que sus cuentas no dicen nada del resto.

## Cómo se hizo, y cuánto coincidieron los lectores

Cada texto lo leyeron por separado dos lectores, y después se acordó una sola lectura con las reglas finales. **Los dos lectores eran Claude**, así que su acuerdo muestra que las reglas se entienden igual dos veces, y no que la lectura sea la correcta.

| Qué se comparó | Coincidencia |
| --- | --- |
| Posturas encontradas por los dos (tercera ronda, diez textos) | 90, de 94 que halló uno y 100 el otro |
| Afirma, niega, en condicional… | 94 % |
| Fuerza del dicho | 99 % |
| Enlaces | 23, de 28 y 27 |
| `kind` (145 declaraciones) | 141 |
| `holds` (145 declaraciones) | 127 |
| Cómo se obtuvieron las palabras, y quién dice yo o nosotros (veinte textos) | 19 de 20 en cada una |
| Respuesta a una regla (veinte textos) | 18 de 20, sin contar los usos de una regla en favor propio |

Lo que cambió al acordar la lectura:

- **Las dos lecturas daban a Ana Cortés la frase entre paréntesis** «(que es donde queman los Judios)». Es de quien lo cuenta o de quien lo escribe. Lo decidió la persona dueña del proyecto.
- **Las dos lecturas daban a Joan Lombart la frase** «lo dit negre es tant pobre». El rey dice él mismo que es pobre, y solo repite «negre». Lo decidió la misma persona.
- **«No abia de ser castigado»** es un permiso negado: ya lo habían castigado. Lo decidió la misma persona.
- Las órdenes dejaron de contarse como afirmaciones, y los enlaces que ninguna palabra marca pasaron a interpretaciones.
- **`classed` se separó de `called`** después de la prueba: decir que alguien *se llama* gitano no es decir que *lo es*. El primer valor era uno solo cuando se contaron las 145 coincidencias. El reparto lo hizo un solo lector, con las mismas palabras delante: 14 declaraciones pasaron a `classed` y 2 a `unclear` («Christo es dios», «¿quién eres tú?»).
- **`supposes` pasó a llamarse `conditional`**: no es una sospecha. Quien dice «si lo saben, lo matarán» no dice que lo sepan ni que lo maten.
- **En qué no coincidieron en `holds`** (18 de 145): en 13, un lector no veía nada dicho y el otro sí; en 2 dudaron entre `for_now` y `lasting`; en 3 mezclaron frecuencia, duración y naturaleza. El orden de las respuestas se escribió después, y no se ha vuelto a probar.
- `kind` y `holds` de las declaraciones que no entraron en la prueba de 145 los puso un solo lector.

## Correcciones del 27 de diciembre, después de publicar la 6.0.59

La persona dueña del proyecto respondió a cinco preguntas sobre los textos dudosos. Los valores de antes están en `corrections`, dentro de `sayings.json`.

- **Garcés, 1626:** quiénes no dirán la verdad ya no se decide en la declaración. Que sean los gitanos que saben el caso es ahora una interpretación. El pacto sigue como dicho por Garcés, con la duda anotada.
- **Jovellanos:** la ironía y a quién apunta son dos interpretaciones.
- **Úbeda, 1915:** la interpretación ya no habla de una regla general.
- **Gaspar Sánchez, 1602:** estas palabras dejan abierto si era mulato. La interpretación cita el pasaje que la apoya, `T-5bcd4594dc83`, y dice qué no se sabe.

La regla que sale de los cinco está en [docs/SAYINGS.es.md](../../docs/SAYINGS.es.md#cuando-un-texto-deja-algo-abierto).

## Lo que se quedó fuera

- Lo que pasa de unas manos a otras (bienes, personas, mensajes): los lectores solo coincidieron en 6 de 20 textos.
- Quién preguntó: ningún texto de estos es un interrogatorio.
- El uso de una regla en favor propio: va en `rules_invoked`.

## El pasaje nuevo

La carta de 1485 estaba en la base en siete trozos sueltos. Aquí entra seguida, como la copió [vaqueiros-navia-03](../vaqueiros-navia-03/report.md) de las imágenes 1 y 2, para que se vea quién habla dentro de quién. AGS, RGS, 1485-02, 127, <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/1607583>. Los puntos suspensivos entre corchetes son del transcriptor.

[Imagen 1] «Sepades que los vaqueros que guardan ganado en el dicho prinçipado nos enbiaron faser relaçión por su petiçión que ante nos en el nuestro consejo fue presentada disiendo que ellos con sus ganados fasen vida con sus mugeres e fijos en los montes e brañas e pagan las brañas e yervas asy [que] los dichos sus ganados comen e paçen a los dueños dellos e personas que lo han de aver e cosa de lo ajeno no toman ni fazen daño ni agravio a persona alguna e como están e biven en los dichos montes [parte] del año diz que son fatygados de muchas gentes que los destruyen e despechan e comen de los dichos sus ganados […] demandándoles novillos vacas e terneras e carneros e quesos e manteca e sy aquellos que gelo demandan no gelo dan amenazan e desafían e gelo toman por fuerça e contra su voluntad e les fazen otras muchas synrazones e agravios e que sy asy oviese de pasar que ellos reçibirían en ello grand agravio e daño e abrían de dexar de criar los dichos sus ganados e nos suplicaron e pidieron por merçed […] con remedio de justiçia les mandásemos proveer e remediar o como la nuestra merçed fuese. E nos tovímoslo por bien […] vos mandamos […] que de aquí adelante no consyntades ni dedes logar a que ningunas ni algunas personas les tomen a los dichos vaqueros»

[Imagen 2] «los dichos sus ganados ni cosa de lo suyo por fuerça e contra su voluntad e sy alguna o algunas personas gelo quisyeren tomar gelo resystades e defendades e no dedes logar a ello proçediendo contra los tales e contra cada uno dellos como contra robadores e forçadores por manera que los dichos vaqueros no sean de aquí adelante robados de las tales personas faziéndoles sobre todo ello entero e breve conplimiento de justiçia por manera quella ellos ayan e alcançen e por defeto della no se nos ayan de venir ni enbiar más a quexar sobre ello. E los unos ni los otros etc. so pena de diez mill maravedís etc. enplazamiento llano etc. Dada en la noble çibdad de Sevilla a ocho días del mes de febrero de lxxxv años.»

## Los textos, uno a uno

Primero las palabras y después la lectura, como la escribe `python3 tools/check_sayings.py --show`. `READER` es lo que deduce un lector, con su seguridad de 1 a 3. `UNKNOWN` es lo que el texto no responde.

### mombeltran-1595

ARCHV, Registro de Ejecutorias, caja 1794,35 (1595-09-18). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/6039424>

`T-ad40f727897b`: «el d(ic)ho Francisco Hernandez no hera xitano sino castellano [e español?] nazido en estos rreynos de España y en caso negado que fuera xitano no por esso abia de ser castigado no cometiendo como no abia cometido delito alguno […] e porque permitido hera a qualquiera persona el andar por el rreyno procurando de trabaxar e ganar de comer»

The royal letter shows no voice of its own in these words: the heading of the document gives it. «No abia de ser castigado» is a permission denied: the punishment had already been given, and the lawyer says that it was not allowed. Decided by the owner of the project, 27 December 2026.

```text
  the Crown, in the royal letter tells
  Juan Gómez de Oropesa tells to the alcalde mayor (told by the Crown, in the royal letter)
    denies      Francisco Hernandez is xitano   classed not_said   «no hera xitano»
    conditional Francisco Hernandez is xitano   classed not_said   «en caso negado que fuera xitano»   contrary_to_fact «en caso negado»
    affirms     Francisco Hernandez is castellano   classed not_said   «sino castellano»
    affirms     Francisco Hernandez is español   classed not_said   «[e español?]»
    affirms     Francisco Hernandez is born in estos rreynos de España   undergoes once   «nazido en estos rreynos de España»
    denies      Francisco Hernandez may is punished   undergoes once   «no por esso abia de ser castigado»
    denies      Francisco Hernandez commits any delito   acts once   «no abia cometido delito alguno»
    affirms     any person may walks about the kingdom {how: seeking to work and to earn their food}   acts often all   «permitido hera a qualquiera persona el andar por el rreyno»
    affirms     [Francisco Hernandez is castellano] instead_of [NOT: Francisco Hernandez is xitano]   link   «no hera xitano sino castellano»
    affirms     [Francisco Hernandez is xitano] even_if [NOT: Francisco Hernandez may is punished]   link   «en caso negado que fuera xitano no por esso abia de ser castigado»
    denies      [Francisco Hernandez is xitano] reason_for [Francisco Hernandez may is punished]   link   «no por esso abia de ser castigado»
    affirms     [NOT: Francisco Hernandez commits any delito] reason_for [NOT: Francisco Hernandez may is punished]   link   «no cometiendo como no abia cometido delito alguno»
    affirms     [any person may walks about the kingdom {how: seeking to work and to earn their food}] reason_for [NOT: Francisco Hernandez may is punished]   link   «e porque permitido hera a qualquiera persona»
    READER (2) Francisco Hernandez was going about the kingdom seeking work
    READER (2) He says that he is not one of those whom the law speaks of, and leaves the law standing [accepts: the laws that punish gitanos (pointed to, not named)]
    READER (3) Being a gitano is no reason for a punishment if there is no crime [questions_ground: the laws that punish gitanos (pointed to, not named)]
    UNKNOWN (undecided) whether it says español
    UNKNOWN (not_read) what the permission is the reason for

```

### vaqueros-asturias-1485

AGS, RGS, 1485-02, 127 (1485). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/1607583>

`T-7250d0a0dd72`: «Sepades que los vaqueros que guardan ganado en el dicho prinçipado nos enbiaron faser relaçión por su petiçión que ante nos en el nuestro consejo fue presentada disiendo que ellos con sus ganados fasen vida con sus mugeres e fijos en los montes e brañas e pagan las brañas e yervas asy [que] los dichos sus ganados comen e paçen a los dueños dellos e personas que lo han de aver e cosa de lo ajeno no toman ni fazen daño ni agravio a persona alguna e como están e biven en los dichos montes [parte] del año diz que son fatygados de muchas gentes que los destruyen e despechan e comen de los dichos sus ganados […] demandándoles novillos vacas e terneras e carneros e quesos e manteca e sy aquellos que gelo demandan no gelo dan amenazan e desafían e gelo toman por fuerça e contra su voluntad e les fazen otras muchas synrazones e agravios e que sy asy oviese de pasar que ellos reçibirían en ello grand agravio e daño e abrían de dexar de criar los dichos sus ganados e nos suplicaron e pidieron por merçed […] con remedio de justiçia les mandásemos proveer e remediar o como la nuestra merçed fuese. E nos tovímoslo por bien […] vos mandamos […] que de aquí adelante no consyntades ni dedes logar a que ningunas ni algunas personas les tomen a los dichos vaqueros»

`T-ee44706f4a5d`: «los dichos sus ganados ni cosa de lo suyo por fuerça e contra su voluntad e sy alguna o algunas personas gelo quisyeren tomar gelo resystades e defendades e no dedes logar a ello proçediendo contra los tales e contra cada uno dellos como contra robadores e forçadores por manera que los dichos vaqueros no sean de aquí adelante robados de las tales personas faziéndoles sobre todo ello entero e breve conplimiento de justiçia por manera quella ellos ayan e alcançen e por defeto della no se nos ayan de venir ni enbiar más a quexar sobre ello. E los unos ni los otros etc. so pena de diez mill maravedís etc. enplazamiento llano etc. Dada en la noble çibdad de Sevilla a ocho días del mes de febrero de lxxxv años.»

The sentence of the order runs from image 1 to image 2, and what must not be taken stands at the top of image 2: the trial readers had only image 1, and that end was added afterwards. The rest of image 2 (to act against them as against robbers, the fine) is not broken down. «Muchas gentes» is several, also where they come back without a number.

```text
  the Crown tells to the corregidor of Asturias
    affirms     vaqueros guard ganado {where: the principality of Asturias}   acts often   «los vaqueros que guardan ganado en el dicho prinçipado»
    affirms     the Crown holds as good (the Crown provides and remedies vaqueros {how: with remedy of justice, or as is its pleasure})   acts once   «E nos tovímoslo por bien»
  vaqueros tells to the Crown, in its council (told by the Crown)
    affirms     vaqueros live in the montes and brañas {with whom: their wives and children, with their cattle}   tied lasting   «fasen vida con sus mugeres e fijos en los montes e brañas»
    affirms     vaqueros live in the montes {when: [part] of the year}   tied often   «están e biven en los dichos montes»
    affirms     vaqueros pay for the brañas and grass that their cattle eat {to whom: their owners and the persons who are to have it}   acts often   «pagan las brañas e yervas»
    denies      vaqueros take what belongs to others   acts often   «cosa de lo ajeno no toman»
    denies      vaqueros do harm or wrong to any person   acts often   «ni fazen daño ni agravio a persona alguna»
    affirms     many people harass (fatigan) vaqueros   acts often several   «son fatygados de muchas gentes»   hearsay «diz que»
    affirms     many people destroy and despoil (despechan) vaqueros   acts often several   «los destruyen e despechan»   hearsay «diz que» (?)
    affirms     many people eat of the cattle of the vaqueros   acts often several   «comen de los dichos sus ganados»   hearsay «diz que» (?)
    conditional vaqueros give novillos, cows, calves, rams, cheeses and butter {to whom: those who demand it}   acts often   «sy aquellos que gelo demandan no gelo dan»
    affirms     many people threaten and defy vaqueros   acts often several   «amenazan e desafían»   hearsay «diz que» (?)
    affirms     many people take what they demand from the vaqueros {how: by force and against their will}   acts often several   «gelo toman por fuerça e contra su voluntad»   hearsay «diz que» (?)
    affirms     many people do many other synrazones and agravios to the vaqueros   acts often several   «les fazen otras muchas synrazones e agravios»   hearsay «diz que» (?)
    conditional this treatment of the vaqueros goes on   unclear often   «sy asy oviese de pasar»
    conditional vaqueros receive great agravio and harm   undergoes not_said   «ellos reçibirían en ello grand agravio e daño»
    conditional vaqueros must cease to raise their cattle   becomes not_said   «abrían de dexar de criar los dichos sus ganados»
    affirms     [NOT: vaqueros give novillos, cows, calves, rams, cheeses and butter {to whom: those who demand it}] condition_for [many people threaten and defy vaqueros]   link   «sy aquellos que gelo demandan no gelo dan amenazan e desafían»
    affirms     [NOT: vaqueros give novillos, cows, calves, rams, cheeses and butter {to whom: those who demand it}] condition_for [many people take what they demand from the vaqueros {how: by force and against their will}]   link   «sy aquellos que gelo demandan no gelo dan amenazan e desafían e gelo toman por fuerça»
    affirms     [this treatment of the vaqueros goes on] condition_for [vaqueros receive great agravio and harm]   link   «sy asy oviese de pasar que ellos reçibirían»
    affirms     [this treatment of the vaqueros goes on] condition_for [vaqueros must cease to raise their cattle]   link   «sy asy oviese de pasar que ellos reçibirían en ello grand agravio e daño e abrían de dexar de criar»
  many people requests to vaqueros (told by vaqueros)
    calls_for   vaqueros give novillos, cows, calves, rams, cheeses and butter {to whom: those who demand it}   acts often   «demandándoles novillos vacas e terneras e carneros e quesos e manteca»
  vaqueros requests to the Crown (told by the Crown)
    calls_for   the Crown provides and remedies vaqueros {how: with remedy of justice, or as is its pleasure}   acts once   «les mandásemos proveer e remediar»
  the Crown orders to the corregidor of Asturias (told by the Crown)
    forbids     the corregidor of Asturias allows or gives room for (any persons take from the vaqueros their cattle or anything of theirs {how: by force and against their will}) {when: from now on}   acts often   «no consyntades ni dedes logar»
    forbids     any persons take from the vaqueros their cattle or anything of theirs {how: by force and against their will}   acts often some   «ningunas ni algunas personas les tomen a los dichos vaqueros»
    READER (2) the Crown accepts the account of the vaqueros as credible
    UNKNOWN (undecided) for what part of the year they live there

```

### viga-de-la-iglesia-1957

M. Gómez Santos, sobre los vaqueiros de alzada (El Diario Palentino, 17 de octubre de 1957) (1957-10-17). <https://prensahistorica.mcu.es/es/catalogo_imagenes/grupo.do?path=985301&idImagen=2014669872>

`T-3b763d5a2e3a`: «unidas, cortaban las sayas de las vaqueiras con navajas»

`T-a7dc28021c14`: «En alguna iglesia asturiana permanece aún escrito»

Two loose fragments of one article. They are not next to each other in it.

```text
  M. Gómez Santos tells to the readers
    affirms     women not named here cut the skirts of the vaqueiras {with: knives, how: together}   acts often   «unidas, cortaban las sayas de las vaqueiras con navajas»
    affirms     something is still written in some church of Asturias   tied not_said   «En alguna iglesia asturiana permanece aún escrito»
    UNKNOWN (not_read) who cut them
    UNKNOWN (not_read) what is written in the church

```

### garces-pacto-1626

AHN, Inquisición, 26, Exp. 20 (1626). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/4335616>

`T-f9d40984188b`: «El caso le sauen muchos jitanos y gitanas, y q(ue) no se atreue a señalar ningún testigo, lo vno porque no an de decir la verdad, lo otro porq(ue) si sauen que lo a descubierto le an de matar […] diciendo tienen entre ellos por raçón de estado y pacto no descubrir los delitos»

His name is not in these words: it comes from the same document. He is himself a gitano, so «entre ellos» may include him or not.

```text
  the clerk of the Inquisition tells
  Miguel Garcés tells to the Inquisition (told by the clerk of the Inquisition)
    affirms     muchos jitanos y gitanas know the case   like not_said several   «El caso le sauen muchos jitanos y gitanas»
    denies      Miguel Garcés dares to name any witness   acts once   «no se atreue a señalar ningún testigo»
    denies      those who will not tell the truth (the words do not settle who) tell the truth   acts once   «no an de decir la verdad»
    conditional Miguel Garcés discloses the case   acts once   «lo a descubierto»
    conditional muchos jitanos y gitanas know (Miguel Garcés discloses the case)   like not_said   «si sauen que lo a descubierto»
    conditional muchos jitanos y gitanas kill Miguel Garcés   acts once   «le an de matar»
    affirms     jitanos y gitanas have among them a pact not to disclose crimes {how: as reason of state and pact}   tied lasting   «tienen entre ellos por raçón de estado y pacto no descubrir los delitos»
    affirms     [muchos jitanos y gitanas know (Miguel Garcés discloses the case)] condition_for [muchos jitanos y gitanas kill Miguel Garcés]   link   «si sauen que lo a descubierto le an de matar»
    affirms     [NOT: those who will not tell the truth (the words do not settle who) tell the truth] reason_for [NOT: Miguel Garcés dares to name any witness]   link   «lo vno porque no an de decir la verdad»
    affirms     [[muchos jitanos y gitanas know (Miguel Garcés discloses the case)] condition_for [muchos jitanos y gitanas kill Miguel Garcés]] reason_for [NOT: Miguel Garcés dares to name any witness]   link   «lo otro porq(ue) si sauen que lo a descubierto le an de matar»
    READER (2) the pact is why they would not tell the truth
    READER (3) Miguel Garcés has in fact disclosed it by speaking here
    READER (2) Those who will not tell the truth are the gitanos who know the case
    UNKNOWN (undecided) whether Garcés says it, or others do
    UNKNOWN (undecided) who will not tell the truth

```

### agotes-cofradias-1737

AD64, G 14 (1737-05-26). <https://earchives.le64.fr/archives-en-ligne/ark:/81221/r31116zp9q9prk/f26?context=ead::FRAD064003_IR0007_de-14>

`T-1425ae0bf73c`: «Nous aurions aussi appris que trois Confreries pretendues Etablies dans la dite Paroisse n'auroient ny statuts ny approbation; Qu'il y auroit des disputes Et même des procés Entre quelques femmes au sujet de leurs places dans l'Eglise; Qu'au mepris des arrets rendus En faveur des Agots plusieurs personnes continueroient de les traiter avec mepris Et refuseroient de les admettre dans les differentes Confreries»

The French conditional is the way to tell what others have said. It is marked as hearsay and not as doubt. «Refuseroient» already denies by itself, so it stays inside the statement.

```text
  the authority who visits the parish tells
  people not named tells to the authority who visits the parish (told by the authority who visits the parish)
    denies      three confraternities have statutes {where: the parish}   tied not_said   «n'auroient ny statuts ny approbation»   hearsay «n'auroient»
    denies      three confraternities have approval {where: the parish}   tied not_said   «n'auroient ny statuts ny approbation»   hearsay «n'auroient»
    affirms     some women dispute and sue over their places in the church   acts often some   «Qu'il y auroit des disputes Et même des procés Entre quelques femmes»   hearsay «auroit»
    affirms     several people treat with contempt the Agots   acts often several   «plusieurs personnes continueroient de les traiter avec mepris»   hearsay «continueroient»
    affirms     several people refuse to admit to the confraternities the Agots   acts often several   «refuseroient de les admettre dans les differentes Confreries»   hearsay «refuseroient»
    affirms     judgments were given in favour of the Agots   undergoes once   «des arrets rendus En faveur des Agots»
    affirms     [judgments were given in favour of the Agots] even_if [several people treat with contempt the Agots]   link   «Qu'au mepris des arrets»
    affirms     [judgments were given in favour of the Agots] even_if [several people refuse to admit to the confraternities the Agots]   link   «Qu'au mepris des arrets»
    READER (3) Those who go on treating the Agots with contempt do not comply with the judgments [refuses: the judgments (arrêts) given in favour of the Agots]
    UNKNOWN (not_stated) who told it to the authority

```

### legorreta-agotes-1697

AHM Ordizia, Judicial histórico, Asuntos judiciales criminales, Legajo 1, núm. 2 (1696..1700). <https://www.artxibo.euskadi.eus/webartxi00-container/es/ad53aArchivoHistoricoWar/badator/002/00060>

`T-357499712629`: «Juan de Arçaiz y Legorretazarra Alcalde y Juez hor/dinario desta Villa de Legorretta, y su termino y Juris/dicion por su Mag.d = Por quanto esta Muy noble y muy / leal Prou.a de Guipuzcoa en su Junta general que celebro / a los catorze de maio del año proximo passado de no/benta Y seis en la Noble y leal Villa de Tolosa acordo / que todos los Agotes que Viben en su distrito fuesen echa/dos y expelidos de el dentro de dos meses, y en su Cumpli/mi.to D.n Domingo de Yun Alde. que era dho año de esta / dha Villa expelio y echo con sus hijos a Gabriel de Yturral/de, quien fue a la de Ysasondo de donde tambien ha / sido echado por el Alde. de ella»

Only the grounds of the order are copied, so its outer force is tells. The text never calls Gabriel de Yturralde an Agote: see the interpretation. What he himself answered is not shown.

```text
  Juan de Arçaiz y Legorretazarra tells
    affirms     Juan de Arçaiz y Legorretazarra is alcalde and juez ordinario of Legorretta   tied for_now   «Alcalde y Juez hor»
    affirms     Domingo de Yun is alcalde of Legorretta {when: that year (1696)}   tied for_now   «que era dho año de esta»
    affirms     Domingo de Yun expels Gabriel de Yturralde {with whom: with his children, where: from Legorretta}   acts once   «expelio y echo con sus hijos a Gabriel de Yturral»
    affirms     Gabriel de Yturralde goes to Ysasondo   acts once   «quien fue a la de Ysasondo»
    affirms     the alcalde of Ysasondo expels Gabriel de Yturralde {where: from Ysasondo}   acts once   «echado por el Alde. de ella»
    affirms     [Domingo de Yun expels Gabriel de Yturralde {with whom: with his children, where: from Legorretta}] fulfils [the Agotes who live in the district of Guipuzcoa are expelled from the district of Guipuzcoa {when: within two months}]   link   «en su Cumpli»
  the Junta general of the province of Guipuzcoa orders (told by Juan de Arçaiz y Legorretazarra)
    calls_for   the Agotes who live in the district of Guipuzcoa are expelled from the district of Guipuzcoa {when: within two months}   undergoes once all   «todos los Agotes que Viben en su distrito fuesen echa»
    affirms     Agotes live in the district of Guipuzcoa   tied not_said   «los Agotes que Viben en su distrito»
    READER (3) Gabriel de Yturralde and his children were held to be Agotes
    READER (2) he has come back to Legorretta, or may do so, and an order about him follows
    READER (3) The alcalde obeys the agreement of the Junta [accepts: the agreement of the Junta general of Gipuzkoa, May 1696, to expel all Agotes]
    UNKNOWN (not_read) what Juan de Arçaiz orders
    UNKNOWN (not_stated) to whom he speaks

```

### roso-de-luna-1916

M. Roso de Luna, Por la Asturias tenebrosa. El concejo de Miranda (La Esfera, 13 de mayo de 1916) (1916-05-13). <https://hemerotecadigital.bne.es/hd/es/viewer?id=61aa1add-d456-49b5-a348-9a1e7da0be09&page=8>

`T-09f14ea38ca0`: «hasta llegar á las brañas de las cumbres de San Esteban, Villar de Zuegos, el Quintanal y el Abedul, habitados por una raza aún casi proscrita, la de los vaqueiros de alzada, antiguos parias como los agotes navarros, los chuetas baleares, los cagots, auvergniac, etc., franceses, vaqueiros que desde sus brañas de invierno, se han internado, nieve arriba, dominando los más enhiestos puertos de Leitariegos, Somiedo, Pajares, Laviana y cien otros en buena compañía con los ganados de esos castellanos trashumantes flor y nata de la vieja hidalguía española del medio-evo.»

«Raza» is entered as the name that the author gives, and not as a claim about birth. Each group that the author compares has its own statement.

```text
  M. Roso de Luna tells to the readers
    affirms     the vaqueiros de alzada live in the brañas of San Esteban, Villar de Zuegos, el Quintanal and el Abedul   tied not_said   «habitados por una raza»
    affirms     the vaqueiros de alzada are a raza   classed not_said   «una raza aún casi proscrita, la de los vaqueiros de alzada»
    affirms     the vaqueiros de alzada are almost proscribed {when: still}   like for_now   «aún casi proscrita»   weakens «casi»
    affirms     the vaqueiros de alzada were parias   classed for_now   «antiguos parias»
    affirms     the vaqueiros de alzada went into the passes of Leitariegos, Somiedo, Pajares and Laviana {from: their winter brañas}   acts often   «desde sus brañas de invierno, se han internado»
    affirms     the vaqueiros de alzada are in good company with the herds of the Castilians   tied not_said   «en buena compañía con los ganados de esos castellanos trashumantes»
    affirms     the Castilians with herds are the flower of the old hidalguía   like not_said   «flor y nata de la vieja hidalguía española»
    affirms     the agotes of Navarre were parias   classed for_now   «como los agotes navarros»
    affirms     [the vaqueiros de alzada were parias] compares [the agotes of Navarre were parias]   link   «como los agotes navarros»
    affirms     the chuetas of the Balearic Islands were parias   classed for_now   «los chuetas baleares»
    affirms     [the vaqueiros de alzada were parias] compares [the chuetas of the Balearic Islands were parias]   link   «los chuetas baleares»
    affirms     the cagots, auvergniac and others of France were parias   classed for_now   «los cagots, auvergniac, etc., franceses»
    affirms     [the vaqueiros de alzada were parias] compares [the cagots, auvergniac and others of France were parias]   link   «los cagots, auvergniac, etc., franceses»
    READER (2) He raises the vaqueiros by placing them beside hidalgos

```

### egipcianas-1545

AGS, CCA, CED, 112 (1545). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/5316556>

`T-76c21ac6a85e`: «por p(ar)te de Graçia de Estepa y M(ari)a de Oliva y Elena de Ribera q(ue) se dizen Egipçianas nos ha sydo hecha relaçion q(ue) andando en el Prinçipado de Asturias sus maridos q(ue) se dizen Heracles, Fran(cis)co [antes leído Fern(and)o] y Bar(tolo)me fueron presos diziendo q(ue) conforme a las leyes y prematicas destos rey(n)os no podian andar en ellos. y llevados a essas galizabras donde ha muchos dyas q(ue) estan. y han passado y pasan mucho trabajo y que ellas tanbyen andan fatigadas por ser como son mugeres pobres y sin refugio ning(un)o. y a peligro de perderse»

The women tell the reason given for the arrest, and do not say that it was just.

```text
  the Crown tells
    affirms     Graçia de Estepa, Maria de Oliva and Elena de Ribera call themselves or are called Egipçianas   called not_said   «q(ue) se dizen Egipçianas»
  Graçia de Estepa, Maria de Oliva, Elena de Ribera tells to the Crown (told by the Crown)
    affirms     Heracles, Francisco and Bartolome are husbands of Graçia de Estepa, Maria de Oliva and Elena de Ribera   tied not_said   «sus maridos»
    affirms     the husbands of Graçia de Estepa, Maria de Oliva and Elena de Ribera are called Heracles, Francisco and Bartolome   called not_said   «sus maridos q(ue) se dizen Heracles»
    affirms     Heracles, Francisco and Bartolome walk about in the principality of Asturias   acts often   «andando en el Prinçipado de Asturias»
    affirms     Heracles, Francisco and Bartolome are arrested {where: the principality of Asturias}   undergoes once   «fueron presos»
    affirms     Heracles, Francisco and Bartolome are taken to the galizabras   undergoes once   «llevados a essas galizabras»
    affirms     Heracles, Francisco and Bartolome are in the galizabras {how long: many days}   tied for_now   «donde ha muchos dyas q(ue) estan»
    affirms     Heracles, Francisco and Bartolome suffer much hardship {when: before and now}   undergoes for_now   «han passado y pasan mucho trabajo»
    affirms     Graçia de Estepa, Maria de Oliva and Elena de Ribera go about worn out (fatigadas)   like for_now   «ellas tanbyen andan fatigadas»
    affirms     Graçia de Estepa, Maria de Oliva and Elena de Ribera are poor   like not_said   «por ser como son mugeres pobres»
    affirms     Graçia de Estepa, Maria de Oliva and Elena de Ribera are without any refuge   like not_said   «sin refugio ning(un)o»
    affirms     Graçia de Estepa, Maria de Oliva and Elena de Ribera are in danger of being lost (perderse)   like for_now   «a peligro de perderse»
    affirms     [NOT: Heracles, Francisco and Bartolome may walk about in these kingdoms {according to: the laws and pragmatics of these kingdoms}] reason_for [Heracles, Francisco and Bartolome are arrested {where: the principality of Asturias}]   link   «fueron presos diziendo q(ue) conforme a las leyes»
    affirms     [Graçia de Estepa, Maria de Oliva and Elena de Ribera are poor] reason_for [Graçia de Estepa, Maria de Oliva and Elena de Ribera go about worn out (fatigadas)]   link   «andan fatigadas por ser como son mugeres pobres»
    affirms     [Graçia de Estepa, Maria de Oliva and Elena de Ribera are without any refuge] reason_for [Graçia de Estepa, Maria de Oliva and Elena de Ribera go about worn out (fatigadas)]   link   «andan fatigadas por ser como son mugeres pobres y sin refugio»
  those who arrested the husbands, not named tells (told by Graçia de Estepa, Maria de Oliva, Elena de Ribera)
    denies      Heracles, Francisco and Bartolome may walk about in these kingdoms {according to: the laws and pragmatics of these kingdoms}   acts often   «no podian andar en ellos»
    READER (2) the husbands were held to be Egipçianos
    READER (2) 'perderse' may mean the loss of their honour
    UNKNOWN (not_stated) who arrested them
    UNKNOWN (undecided) who gives them the name
    UNKNOWN (undecided) the name of the second husband
    UNKNOWN (not_read) what the women ask, and what the Crown orders

```

### palma-inquisidores-1679

AHN, Inquisición, 1708, Exp.20 (1690..1692). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3567508>

`T-c727ff6b5d9e`: «ellos ya lo saben; pero no lo quieren saber, porque de esta manera tienen sus puestos, y nos tienen debaxo de sus pies, y nos dizen quereys creher que Christo es dios, y sino vamos al valle de la puerta de Jesus (que es donde queman los Judios) al fin hazen lo que quieren»

The names of the witness and of the speaker are not in these words: they come from the same document. An explanation in brackets belongs to whoever tells or writes it, so the clause on where Jews are burned is the witness's or the clerk's, and not hers. Both readers had given it to her. Decided by the owner of the project, 27 December 2026.

```text
  Onofre José Cortés tells to the Inquisition of Mallorca
    affirms     los Judios are burned at the valley of the gate of Jesus   undergoes often   «que es donde queman los Judios»
  Ana Cortés tells (told by Onofre José Cortés)
    affirms     the inquisitors know it (lo)   like not_said   «ellos ya lo saben»
    denies      the inquisitors want to know it (lo)   like not_said   «no lo quieren saber»
    affirms     the inquisitors have their posts {how: in this way}   tied for_now   «tienen sus puestos»
    affirms     the inquisitors have under their feet Ana Cortés and her people (nos) {how: in this way}   tied not_said   «nos tienen debaxo de sus pies»
    affirms     the inquisitors do what they want   acts often   «al fin hazen lo que quieren»
    affirms     [the inquisitors know it (lo)] contrasts [NOT: the inquisitors want to know it (lo)]   link   «ellos ya lo saben; pero no lo quieren saber»
    affirms     [the inquisitors have their posts {how: in this way}] reason_for [NOT: the inquisitors want to know it (lo)]   link   «no lo quieren saber, porque de esta manera tienen sus puestos»
    affirms     [the inquisitors have under their feet Ana Cortés and her people (nos) {how: in this way}] reason_for [NOT: the inquisitors want to know it (lo)]   link   «porque de esta manera tienen sus puestos, y nos tienen debaxo de sus pies»
  the inquisitors asks to Ana Cortés and her people (nos) (told by Ana Cortés)
    questions   Ana Cortés and her people (nos) believe (Christ is God)   like not_said   «quereys creher que Christo es dios»
    leaves_open Christ is God   unclear not_said   «Christo es dios»
  the inquisitors threatens to Ana Cortés and her people (nos) (told by Ana Cortés)
    conditional Ana Cortés and her people (nos) go to the valley of the gate of Jesus   acts once   «vamos al valle de la puerta de Jesus»
    affirms     [NOT: Ana Cortés and her people (nos) believe (Christ is God)] condition_for [Ana Cortés and her people (nos) go to the valley of the gate of Jesus]   link   «y sino vamos al valle de la puerta de Jesus»
    conditional Ana Cortés and her people (nos) believe (Christ is God)   like not_said   «y sino»
    READER (3) they will be burned
    READER (2) Ana Cortés does not believe it
    READER (3) the question is a demand to believe
    READER (2) The inquisitors judge to keep their posts and their power, and not because they do not know [questions_ground: the demand of the inquisitors to believe that Christ is God, under pain of burning]
    UNKNOWN (not_stated) what «lo» is
    UNKNOWN (undecided) whether the witness or the clerk explains the place

```

### olarte-loydi-1598

ARCHV, Registro de Ejecutorias, caja 1872,12 (1598-10-26). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/7146319>

`T-b946fe1c3a0b`: «el dicho su parte en el escripto que ubiera dado en la junta general de la probinzia de guipuzcoa no dixera que el dicho martin de olarte fuera dezendiente de moros ni judios ni agotes sino solo rrefiriera lo que por hordenanzas e prebilexios estubiera probeydo zerca de las calidades que ubieran de tener siendo estranjeros e de fuera parte que que fueran a bibir a ella que era que no fueren de la dicha dezendenzia e que fueran hombres hixosdalgo limpios e que probaran la dicha su hidalguia en la forma que por hordenanza de la dicha probinzia confirmada por los señores [reyes] estubiera declarada»

What somebody is said not to have said: «the client said that Martin descends from them» is denied, and whether he descends from them is left open. The rule is a saying of its own: the ordinances call for it, and the client only tells it.

```text
  the king (royal letter) tells
  the lawyer of the other side tells (told by the king (royal letter))
    denies      the client of the lawyer of the other side said (Martin de Olarte descends from moros, judios or agotes) {where: in the paper given to the junta general}   acts once   «no dixera que el dicho martin de olarte fuera dezendiente»
    leaves_open Martin de Olarte descends from moros, judios or agotes   tied lasting   «martin de olarte fuera dezendiente de moros ni judios ni agotes»
    affirms     the client of the lawyer of the other side reported what the hordenanzas e prebilexios provide on the qualities required of foreigners and people from outside who go to live in guipuzcoa {except: only this}   acts once   «sino solo rrefiriera lo que por hordenanzas»
    affirms     [the client of the lawyer of the other side reported what the hordenanzas e prebilexios provide on the qualities required of foreigners and people from outside who go to live in guipuzcoa {except: only this}] instead_of [NOT: the client of the lawyer of the other side said (Martin de Olarte descends from moros, judios or agotes) {where: in the paper given to the junta general}]   link   «sino solo rrefiriera»
    affirms     the kings confirmed the hordenanza of the province   acts once   «confirmada por los señores [reyes]»
  the client of the lawyer of the other side tells to the junta general of guipuzcoa (told by the lawyer of the other side)
  the hordenanzas e prebilexios of guipuzcoa orders to foreigners and people from outside who go to live in guipuzcoa (told by the client of the lawyer of the other side)
    forbids     foreigners and people from outside who go to live in guipuzcoa descend from moros, judios or agotes   tied lasting   «que no fueren de la dicha dezendenzia»
    calls_for   foreigners and people from outside who go to live in guipuzcoa are hixosdalgo   classed not_said   «que fueran hombres hixosdalgo»
    calls_for   foreigners and people from outside who go to live in guipuzcoa are limpios   like not_said   «hixosdalgo limpios»
    calls_for   foreigners and people from outside who go to live in guipuzcoa prove their hidalguia {how: in the form declared by the hordenanza of the province}   acts once   «que probaran la dicha su hidalguia»
    READER (2) By telling the rule in his case, the client may have hinted that Martin did not meet it
    UNKNOWN (not_stated) the names of the lawyer and of his client

```

### jovellanos-matrimonios

Jovellanos, Carta novena a Antonio Ponz, sobre los vaqueros de alzada (Obras publicadas é inéditas, tomo 2, 1859) (1859). <https://archive.org/details/bub_gb_KOFFAAAAcAAJ>

`T-dda9a1e2e25d`: «Los vaqueiros no tienen mas mujeres á que aspirar que las de sus brañas, y la virtud, la belleza y las gracias de la mejor de sus doncellas, no serán jamás merecedoras de la mano de un rústico labriego. Viene de aquí que apenas haya matrimonio á que no preceda una dispensa»

«Apenas… que no» is entered as all, weakened by «apenas». That the maidens have virtue, beauty and grace is taken for granted, and it is not entered as a statement.

```text
  Gaspar Melchor de Jovellanos tells to Antonio Ponz
    denies      vaqueiros have, to aspire to, women {except: those of their own brañas}   tied not_said   «no tienen mas mujeres á que aspirar que las de sus brañas»
    denies      the virtue, beauty and graces of the best of the doncellas of the vaqueiros deserve the hand of a labriego {when: ever, in the future}   like lasting   «no serán jamás merecedoras de la mano»
    affirms     labriego is rústico   like not_said   «rústico labriego»
    affirms     marriage of vaqueiros is preceded by a dispensa   tied often all   «apenas haya matrimonio á que no preceda una dispensa»   weakens «apenas»
    affirms     [NOT: vaqueiros have, to aspire to, women {except: those of their own brañas}] reason_for [marriage of vaqueiros is preceded by a dispensa]   link   «Viene de aquí que»
    affirms     [NOT: the virtue, beauty and graces of the best of the doncellas of the vaqueiros deserve the hand of a labriego {when: ever, in the future}] reason_for [marriage of vaqueiros is preceded by a dispensa]   link   «Viene de aquí que apenas haya matrimonio»
    READER (3) Irony: Jovellanos does not share the judgement.
    READER (3) The dispensas are for kinship, because they marry among themselves.
    READER (1) They ask for the dispensation, and so leave the ban standing [accepts: the ban of the Church on marriage between kin (pointed to by «dispensa», not named)]
    READER (2) The irony is aimed at the labriegos, whom he blames for looking down on the vaqueiros.
    UNKNOWN (not_stated) who keeps the vaqueiros from other women
    UNKNOWN (undecided) whether «de aquí» points to one or to both of the sentences before

```

### gaspar-sanchez-caribes-1602

AGI, SANTO_DOMINGO, 179, R.4, N.74 (1612..1615). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/400934>

`T-9e92b9a74fdc`: «los d(ic)hos caribes tomaron tres piraguas que las vogauan yndios nuestros amigos y mataron a tres españoles y prendieron y cautiuaron a Gaspar Sanches pensando que era mulato, porque a los mulatos y a los negros no los matan los caribes sino que los lleuan para hazerlos esclauos, y que despues en vn puerto desta ysla el d(ic)ho Gaspar Sanches se huyo y vino a esta ciudad a dar la nueua de lo que auia susedido»

A thought is not a saying: what they thought is entered as a statement, and whether he was mulato is left open.

```text
  the teller of the paper (not named) tells
    affirms     the caribes took three piraguas   acts once   «tomaron tres piraguas»
    affirms     yndios rowed the three piraguas   acts once   «las vogauan yndios»
    affirms     the yndios who rowed the piraguas are friends of us (the side of the teller)   tied not_said   «yndios nuestros amigos»
    affirms     the caribes killed three españoles   acts once   «mataron a tres españoles»
    affirms     the caribes captured Gaspar Sanches   acts once   «prendieron y cautiuaron a Gaspar Sanches»
    affirms     the caribes thought (Gaspar Sanches is mulato)   like once   «pensando que era mulato»
    leaves_open Gaspar Sanches is mulato   classed not_said   «era mulato»   weakens «pensando»
    affirms     [the caribes thought (Gaspar Sanches is mulato)] reason_for [the caribes captured Gaspar Sanches]   link   «cautiuaron a Gaspar Sanches pensando que era mulato»
    denies      the caribes kill mulatos and negros   acts often   «a los mulatos y a los negros no los matan los caribes»
    affirms     the caribes take away mulatos and negros {for what: to make them esclauos}   acts often   «los lleuan para hazerlos esclauos»
    affirms     [the caribes take away mulatos and negros {for what: to make them esclauos}] instead_of [NOT: the caribes kill mulatos and negros]   link   «sino que los lleuan»
    affirms     [NOT: the caribes kill mulatos and negros] reason_for [[the caribes thought (Gaspar Sanches is mulato)] reason_for [the caribes captured Gaspar Sanches]]   link   «porque a los mulatos y a los negros no los matan»
    affirms     [the caribes take away mulatos and negros {for what: to make them esclauos}] reason_for [[the caribes thought (Gaspar Sanches is mulato)] reason_for [the caribes captured Gaspar Sanches]]   link   «sino que los lleuan para hazerlos esclauos»
    affirms     Gaspar Sanches fled from the caribes {when: afterwards, where: in a port of this island}   acts once   «se huyo»
    affirms     Gaspar Sanches came to this city {for what: to give the news of what had happened}   acts once   «vino a esta ciudad»
    READER (2) Gaspar Sanches was not mulato.
    READER (2) The story comes from Gaspar Sanches himself.
    UNKNOWN (not_stated) who tells it
    UNKNOWN (not_stated) from whom he fled
    UNKNOWN (undecided) whether there is another voice between

```

### descendientes-sagell-1778

BNE Digital, id 780789b4-0a03-46b9-a335-da726cd39b30 Papel en derecho de la Ciudad y la Universidad de Mallorca, Madrid, 15-2-1778 (1778-02-15)

`T-2091248a920b`: «…este costoso recurso, que no es en verdad para ociosos, pobres y abatidos. Están muy ricos los descendientes de Judios de Mallorca, y es mucho el oro que encierra el barrio del Sagell de Palma: no piensan ellos ocuparse en otra cosa que en su comercio, y apoderarse ahora de unos puestos que solo han estado destinados para aquellos ciudadanos que mantuvieron constantes la Religion y la Patria. Y en fin, en Mallorca no se les priva de su industria, ni el que se destinen al trabajo corporal del campo de que ellos huyen»

«Costoso» stays inside the subject. The second thing that they are said to intend, to seize the posts, stands both in the exception and as a statement of its own.

```text
  the City of Mallorca, the University of Mallorca tells
    denies      this costly recurso is for ociosos, pobres y abatidos   tied not_said   «no es en verdad para ociosos, pobres y abatidos»   strengthens «en verdad»
    affirms     the descendientes de Judios de Mallorca are very rich   like not_said   «Están muy ricos los descendientes de Judios»
    affirms     the barrio del Sagell de Palma holds much gold   tied not_said   «es mucho el oro que encierra el barrio del Sagell»
    denies      the descendientes de Judios de Mallorca intend to occupy themselves with anything {except: their comercio and seizing the posts}   like not_said   «no piensan ellos ocuparse en otra cosa que en su comercio»
    affirms     the descendientes de Judios de Mallorca intend to seize posts {when: now}   like for_now   «apoderarse ahora de unos puestos»
    affirms     the posts have been destined for the ciudadanos who kept Religion and Patria {except: only for them}   tied lasting   «solo han estado destinados para aquellos ciudadanos»
    affirms     those ciudadanos kept constant the Religion and the Patria   acts lasting   «mantuvieron constantes la Religion y la Patria»
    denies      people not named deprive the descendientes de Judios de Mallorca of their industria {where: Mallorca}   acts not_said   «no se les priva de su industria»
    denies      people not named deprive the descendientes de Judios de Mallorca of devoting themselves to bodily work in the fields {where: Mallorca}   acts not_said   «ni el que se destinen al trabajo corporal del campo»
    affirms     the descendientes de Judios de Mallorca flee from bodily work in the fields   acts often   «de que ellos huyen»
    READER (3) They are not among those who kept the Religion and the Patria.
    READER (3) Their wealth is given as proof that they are not oppressed, since they can pay for the recurso.
    UNKNOWN (not_stated) the name of the lawyer
    UNKNOWN (not_stated) to whom it speaks

```

### gitano-de-linares-ubeda-1915

Gaceta de Madrid, 1915/81 (1915-03-22). <https://www.boe.es/gazeta/dias/1915/03/22/pdfs/D01181-01188.pdf>

`T-5d4082fda0e6`: «Un gitano desconocido el cual no es pintado de viruelas, pero de primera intención parece serlo; de estatura más bien alta, grueso, bigote negro, sin barba, siendo su aspecto bueno y no pareciendo gitano, y el cual dijo ser de Linares, desconociéndose su nombre y apellidos y actual domicilio; comparecerá ante el Juzgado de instrucción de Ubeda, á prestar declaración como testigo en la causa que se sigue sobre hurto de una mula al vecino de Torreperogil, Santos Roa Redondo, bajo apercibimiento que, de no comparecer, le parará el perjuicio legal procedente.»

«No pareciendo gitano» denies the look and not the name, so it does not deny that he is one. «Parece serlo» affirms, weakly, what the same voice has just denied: that his face is marked by smallpox.

```text
  the Juzgado de instrucción de Ubeda tells
    affirms     the gitano desconocido is gitano   classed not_said   «Un gitano desconocido»
    affirms     the gitano desconocido is desconocido   like not_said   «desconocido»
    denies      the gitano desconocido is pintado de viruelas   like not_said   «no es pintado de viruelas»
    affirms     the gitano desconocido is pintado de viruelas   like not_said   «de primera intención parece serlo»   weakens «parece»; weakens «de primera intención»
    affirms     the gitano desconocido is tall   like not_said   «de estatura más bien alta»   weakens «más bien»
    affirms     the gitano desconocido is stout   like not_said   «grueso»
    affirms     the gitano desconocido has black moustache   like not_said   «bigote negro»
    denies      the gitano desconocido has beard   like not_said   «sin barba»
    affirms     the aspect of the gitano desconocido is good   like not_said   «siendo su aspecto bueno»
    denies      the gitano desconocido looks like gitano   like not_said   «no pareciendo gitano»
    affirms     the name, surnames and present home of the gitano desconocido are unknown   like for_now   «desconociéndose su nombre y apellidos y actual domicilio»
  the gitano desconocido tells (told by the Juzgado de instrucción de Ubeda)
    affirms     the gitano desconocido is from Linares   tied lasting   «ser de Linares»
  the Juzgado de instrucción de Ubeda orders to the gitano desconocido (told by the Juzgado de instrucción de Ubeda)
    calls_for   the gitano desconocido appears before the Juzgado de instrucción de Ubeda {for what: to declare as a witness in the case of the theft of a mule}   acts once   «comparecerá ante el Juzgado de instrucción de Ubeda»
    affirms     a person not named stole a mule from Santos Roa Redondo   acts once   «hurto de una mula al vecino de Torreperogil»
    affirms     Santos Roa Redondo is vecino of Torreperogil   tied not_said   «vecino de Torreperogil, Santos Roa Redondo»
  the Juzgado de instrucción de Ubeda threatens to the gitano desconocido (told by the Juzgado de instrucción de Ubeda)
    conditional the gitano desconocido appears before the Juzgado de instrucción de Ubeda {for what: to declare as a witness in the case of the theft of a mule}   acts once   «de no comparecer»
    conditional the legal perjuicio falls on the gitano desconocido   undergoes once   «le parará el perjuicio legal procedente»
    affirms     [NOT: the gitano desconocido appears before the Juzgado de instrucción de Ubeda {for what: to declare as a witness in the case of the theft of a mule}] condition_for [the legal perjuicio falls on the gitano desconocido]   link   «de no comparecer, le parará el perjuicio»
    READER (2) The court seems to link his good aspect with not looking gitano.
    READER (2) Somebody told the court that he was gitano, or the court knew it by something other than his looks.
    UNKNOWN (not_stated) on what ground he is called gitano
    UNKNOWN (not_stated) to whom he said that he was from Linares

```

### joan-lombart-1505

ACA, Cancillería, reg. 3808 (1505). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/2586045>

`T-552502f4bb11`: «Veguer a nos ha recorregut Joan lombart negre molt pobre e mis(er)able exposant nos co(m) mossen rosanes li seria debitor de xxviii sol(d)s p(er) fena y traballs p(er) ell ha fets y p(er) quant lo dit negre es tant pobre y mendicant que no te forma de passar la vida ni pladejar ab dit rosanes qui segons diu lo passa ab dilacions y per que los salaris de traballs han prompte execucio e s'en deu fer Justicia summaria p(er)tant vos diem y manam que vista la present façau prompte Justicia al dit negre mis(er)able totes dilacions post posades»

The king himself says «es tant pobre y mendicant». The name «negre» he only repeats. Decided by the owner of the project, 27 December 2026. Both readers had given the poverty to the petitioner.

```text
  the king tells to the veguer
    affirms     Joan lombart is negre   classed not_said   «Joan lombart negre»
    affirms     Joan lombart is poor   like not_said   «molt pobre»
    affirms     Joan lombart is poor   like not_said   «lo dit negre es tant pobre»
    affirms     Joan lombart is miserable   like not_said   «al dit negre mis(er)able»
    affirms     Joan lombart is mendicant   like not_said   «es tant pobre y mendicant»
    denies      Joan lombart has means to live (passar la vida)   like not_said   «no te forma de passar la vida»
    denies      Joan lombart has means to litigate with mossen rosanes   like not_said   «ni pladejar ab dit rosanes»
    affirms     wages for work have prompt execution   like lasting   «los salaris de traballs han prompte execucio»
    affirms     somebody must does summary justice about wages   acts not_said   «s'en deu fer Justicia summaria»
    affirms     [Joan lombart is poor] reason_for [NOT: Joan lombart has means to live (passar la vida)]   link   «es tant pobre y mendicant que no te forma de passar la vida»
    affirms     [Joan lombart is poor] reason_for [NOT: Joan lombart has means to litigate with mossen rosanes]   link   «es tant pobre y mendicant que no te forma de passar la vida ni pladejar»
    affirms     [Joan lombart is mendicant] reason_for [NOT: Joan lombart has means to live (passar la vida)]   link   «tant pobre y mendicant que no te forma de passar la vida»
    affirms     [Joan lombart is mendicant] reason_for [NOT: Joan lombart has means to litigate with mossen rosanes]   link   «tant pobre y mendicant que no te forma de passar la vida ni pladejar»
    affirms     Joan lombart is negre   classed not_said   «lo dit negre»   hearsay «lo dit»
  Joan lombart tells to the king (told by the king)
    affirms     mossen rosanes is debtor to Joan lombart {how much: 28 sous}   tied for_now   «mossen rosanes li seria debitor de xxviii sol(d)s»   weakens «seria»
    affirms     Joan lombart does fena and work for mossen rosanes   acts not_said   «p(er) fena y traballs p(er) ell ha fets»
    affirms     mossen rosanes puts off Joan lombart {how: with delays}   acts often   «lo passa ab dilacions»   hearsay «segons diu»
    affirms     [Joan lombart does fena and work for mossen rosanes] reason_for [mossen rosanes is debtor to Joan lombart {how much: 28 sous}]   link   «debitor de xxviii sol(d)s p(er) fena y traballs»
  the king orders to the veguer (told by the king)
    calls_for   the veguer does prompt justice to Joan lombart {when: on seeing this letter, how: setting aside all delays}   acts once   «façau prompte Justicia al dit negre mis(er)able»
    affirms     [Joan lombart is poor] reason_for [the veguer does prompt justice to Joan lombart {when: on seeing this letter, how: setting aside all delays}]   link   «p(er)tant vos diem y manam»
    affirms     [wages for work have prompt execution] reason_for [the veguer does prompt justice to Joan lombart {when: on seeing this letter, how: setting aside all delays}]   link   «p(er)tant vos diem y manam que vista la present»
    affirms     [somebody must does summary justice about wages] reason_for [the veguer does prompt justice to Joan lombart {when: on seeing this letter, how: setting aside all delays}]   link   «p(er)tant vos diem y manam que vista la present façau prompte Justicia»
    READER (3) the king does not vouch for the debt
    UNKNOWN (undecided) whether the king gives this ground, or repeats the plea
    UNKNOWN (undecided) what «fena» is beside «traballs»

```

### ejecutoria-1580-pena

ARCHV, Registro de Ejecutorias, caja 1423,19 (1580-06-30). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/4938455>

`T-023883536e50`: «[sigue el mandamiento de cumplirla] so pena de la nuestra merçed y de diez mill maravedis para la nuestra camara e fisco [...] dada en la noble villa de valladolid a treynta dias del mes de junyo de mill e quinientos e ochenta años libraronla los señores liçençiados el doctor geronimo espinossa el liçençiado don lorenço de cordoba el liçençiado melchor de durango [Firma:] martin ruiz de mitarte»

Only the penalty, the date and the signatures. Nothing is said of people or groups, so there are no statements. An empty reading is a correct one.

```text
  the Crown orders
    UNKNOWN (not_stated) who must obey
    UNKNOWN (undecided) in what role martin ruiz de mitarte signs

```

### fragmento-1751-cobros

ARCHV, Registro de Ejecutorias, caja 3216,15 (1751). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/5826921>

`T-3c15a73a947a`: «cobrando y perciuiendo de ellos las cantidades de maravedis y otros efectos en que se ajustan y combienen»

A fragment kept to show what a broken text allows: little more than questions.

```text
  the Crown, in the royal letter tells
    affirms     ? collects and receives sums of maravedis and other effects from 'ellos'   acts often   «cobrando y perciuiendo de ellos las cantidades de maravedis y otros efectos»
    affirms     ? agree on the sums of maravedis and other effects   acts often   «en que se ajustan y combienen»
    UNKNOWN (not_read) who collects
    UNKNOWN (not_read) who «ellos» are
    UNKNOWN (not_stated) who agrees
    UNKNOWN (undecided) whether it is told, charged, ordered or forbidden
    UNKNOWN (undecided) whether the letter repeats the words of a party

```

### gitanilla-1r

Miguel de Cervantes Saavedra, La gitanilla (1613). <https://archive.org/details/novelasexemplare00cerv>

`WP-331e90491ad0`: «PARECE Que los Gitanos, y Gitanas solamente nacieron en el mundo para ser ladrones: nacen de padres ladrones, crianse con ladrones, estudian para ladrones, y finalmente salen con ser ladrones corrientes, y molientes à todo ruedo: y la gana del hurtar, y el hurtar son en ellos como acidentes inseparables, que no se quitan sino con la muerte. Vna pues desta nacion, Gitana vieja (que podia ser jubilada en la ciencia de Caco) criò vna muchacha en nombre de nieta suya, a quien puso nombre Preciosa»

Invented people. The narrator is a voice of the story, and not Miguel de Cervantes.

```text
  the narrator tells
    affirms     Gitanos y Gitanas are born to be ladrones {except: only for this}   undergoes by_nature   «solamente nacieron en el mundo para ser ladrones»   weakens «PARECE»
    affirms     Gitanos y Gitanas are born of their parents   undergoes by_nature   «nacen de padres ladrones»   weakens «PARECE» (?)
    affirms     the parents of the Gitanos are ladrones   like not_said   «padres ladrones»   weakens «PARECE» (?)
    affirms     Gitanos y Gitanas are brought up with ladrones   undergoes not_said   «crianse con ladrones»   weakens «PARECE» (?)
    affirms     Gitanos y Gitanas study to be ladrones   acts often   «estudian para ladrones»   weakens «PARECE» (?)
    affirms     Gitanos y Gitanas come out as ladrones corrientes y molientes {when: in the end, how: à todo ruedo}   becomes lasting   «salen con ser ladrones corrientes, y molientes»   weakens «PARECE» (?)
    affirms     the desire to steal is like an inseparable accident in Gitanos y Gitanas   tied by_nature   «la gana del hurtar, y el hurtar son en ellos como acidentes inseparables»   weakens «PARECE» (?)
    affirms     stealing is like an inseparable accident in Gitanos y Gitanas   tied by_nature   «el hurtar son en ellos como acidentes inseparables»   weakens «PARECE» (?)
    denies      the desire to steal and stealing are removed from Gitanos y Gitanas {except: with death}   undergoes by_nature   «no se quitan sino con la muerte»   weakens «PARECE» (?)
    affirms     the old Gitana is Gitana   classed not_said   «Vna pues desta nacion, Gitana vieja»
    affirms     the old Gitana is old   like not_said   «Gitana vieja»
    affirms     the old Gitana can is retired with honour (jubilada) in the science of Caco   undergoes not_said   «podia ser jubilada en la ciencia de Caco»
    affirms     the old Gitana brings up a girl {how: under the name of her granddaughter}   acts not_said   «criò vna muchacha en nombre de nieta suya»
    affirms     the old Gitana gives a name to the girl {what name: Preciosa}   acts once   «a quien puso nombre Preciosa»
    READER (2) the generalisation may be ironic, and need not be what Cervantes thinks
    READER (3) she is a great expert in stealing
    READER (2) the girl may not be her real granddaughter
    READER (2) the old woman is brought in as an example of what was said of all
    READER (2) The narrator says the same in five ways, so that birth, upbringing and study all end in one name
    UNKNOWN (undecided) how far «PARECE» reaches

```

### gitanilla-16v

Miguel de Cervantes Saavedra, La gitanilla (1613). <https://archive.org/details/novelasexemplare00cerv>

`WP-441af257baf6`: «pero desdichada de aquella que en vuestras lenguas deposita su secreto, y en vuestra ayuda pone su honra. No todas somos malas, respondio, Preciosa, quizà ay alguna entre nosotras, que se precia de secreta, y de verdadera, tanto quanto el hombre mas estirado q(ue) ay en esta sala: y vamonos abuela, que aqui nos tienen en poco: pues en verdad que no somos ladronas, ni rogamos a nadie.»

Invented people. She denies the trait, thieves, and not the name, gitanas. «Vamonos abuela» is said to somebody else, so it is another saying.

```text
  the narrator tells
  a gentleman exclaims to Preciosa (told by the narrator)
    affirms     a woman who trusts her secret and her honour to gitanas is unhappy   like not_said   «desdichada de aquella que en vuestras lenguas deposita su secreto»
  Preciosa tells to the gentlemen (told by the narrator)
    denies      gitanas are bad {who: the women}   like not_said all   «No todas somos malas»
    affirms     gitanas prides herself on being secret and truthful {who: the women, how: as much as the proudest man in the room}   like not_said some   «ay alguna entre nosotras, que se precia de secreta, y de verdadera»   weakens «quizà»
    denies      Preciosa and the others (nosotras) are thieves   like not_said   «no somos ladronas»   strengthens «en verdad»
    denies      Preciosa and the others (nosotras) beg from anybody   acts often   «ni rogamos a nadie»   strengthens «en verdad» (?)
  Preciosa requests to her grandmother (told by the narrator)
    calls_for   Preciosa and her grandmother leave the room   acts once   «vamonos abuela»
    affirms     the people of the room despise Preciosa and the others (nosotras)   like not_said   «aqui nos tienen en poco»
    affirms     [the people of the room despise Preciosa and the others (nosotras)] reason_for [Preciosa and her grandmother leave the room]   link   «que aqui»
    READER (3) The gentleman says that gitanas betray secrets
    READER (2) Preciosa means herself
    READER (3) That there is one such is given as the reason why not all are bad
    UNKNOWN (undecided) whether «no somos» speaks of all gitanas or of those in the room

```

### gitanilla-7v

Miguel de Cervantes Saavedra, La gitanilla (1613). <https://archive.org/details/novelasexemplare00cerv>

`WP-217bf2c2f442`: «Los ingenios de las Gitanas van por otro Norte, que los de las demas gentes: siempre se adelanta(n) a sus años: no ay Gitano necio, ni Gitana lerda. Que como el sustentar su vida consiste en ser agudos, astutos, y embusteros, despauilan el ingenio a cada paso»

Invented people. The praise of wit and the charge of lying stand in one sentence.

```text
  the narrator of La gitanilla tells
  a character (not said which) tells (told by the narrator of La gitanilla)
    affirms     the ingenios of the Gitanas go by another Norte {compared with: those of other people}   like not_said   «van por otro Norte, que los de las demas gentes»
    affirms     the ingenios of the Gitanas run ahead of their years {when: always}   like lasting   «siempre se adelanta(n) a sus años»
    denies      Gitanos are necio {who: the men}   like not_said some   «no ay Gitano necio»
    denies      Gitanas are lerda {who: the women}   like not_said some   «ni Gitana lerda»
    affirms     Gitanos and Gitanas sustain their life by being agudos and astutos   acts lasting   «el sustentar su vida consiste en ser agudos, astutos»
    affirms     Gitanos and Gitanas sustain their life by being embusteros   acts lasting   «embusteros»
    affirms     Gitanos and Gitanas sharpen their ingenio {when: at every step}   acts often   «despauilan el ingenio a cada paso»
    affirms     [Gitanos and Gitanas sustain their life by being agudos and astutos] reason_for [Gitanos and Gitanas sharpen their ingenio {when: at every step}]   link   «como el sustentar su vida consiste en ser agudos, astutos»
    affirms     [Gitanos and Gitanas sustain their life by being embusteros] reason_for [Gitanos and Gitanas sharpen their ingenio {when: at every step}]   link   «como el sustentar su vida consiste en ser agudos, astutos, y embusteros»
    affirms     [Gitanos and Gitanas sharpen their ingenio {when: at every step}] reason_for [NOT: Gitanos are necio {who: the men}]   link   «Que como el sustentar su vida»
    affirms     [Gitanos and Gitanas sharpen their ingenio {when: at every step}] reason_for [NOT: Gitanas are lerda {who: the women}]   link   «Que como el sustentar su vida consiste»
    READER (2) Praise of wit and prejudice go together: lying is given as the trade of all Gitanos.
    UNKNOWN (not_stated) which character speaks
    UNKNOWN (undecided) whether it is the women only, or both
    UNKNOWN (undecided) what «Que» explains

```

### gloria-244

Benito Pérez Galdós, Gloria (1890). <https://archive.org/details/gloria00prez>

`WP-e12646cccbe1`: «—¡A qué delirio te lleva tu fanatismo!—dijo Daniel, contemplándola con expresión compasiva.—Acúsame por haberte ocultado la verdad; pero no injuries á mi desgraciada raza, ni participes de un odio vulgar, indigno de tí. / —Si es verdad lo que me has dicho, ¿por qué no tuviste mala apariencia, como tienes mala religión? ¿Por qué no fueron horribles tus acciones, tus palabras y tu persona como lo es tu creencia? ¡Impostor, cien veces impostor!»

Invented people. The first person is in the words of both characters, and not in those of the narrator. «Por qué no…» denies the thing and asks for its reason: the reason is the open end of a link.

```text
  the narrator tells
    affirms     Daniel gazed at Gloria {how: with a compassionate expression}   acts once   «contemplándola con expresión compasiva»
  Daniel exclaims to Gloria (told by the narrator)
    affirms     the fanatismo of Gloria leads Gloria to delirio   acts once   «A qué delirio te lleva tu fanatismo»
    affirms     Gloria has fanatismo   like not_said   «tu fanatismo»
  Daniel requests to Gloria (told by the narrator)
    calls_for   Gloria accuses Daniel   acts once   «Acúsame»
    affirms     Daniel hid the truth from Gloria   acts once   «haberte ocultado la verdad»
    affirms     [Daniel hid the truth from Gloria] reason_for [Gloria accuses Daniel]   link   «Acúsame por haberte ocultado la verdad»
    forbids     Gloria insults the raza of Daniel   acts not_said   «no injuries á mi desgraciada raza»
    affirms     the raza of Daniel is desgraciada   like not_said   «mi desgraciada raza»
    forbids     Gloria shares in a vulgar hatred   like not_said   «ni participes de un odio vulgar»
    affirms     the hatred of the raza of Daniel is vulgar   like not_said   «odio vulgar»
    affirms     the hatred of the raza of Daniel is unworthy of Gloria   like not_said   «indigno de tí»
  Gloria asks to Daniel (told by the narrator)
    conditional what Daniel told Gloria is true   like not_said   «Si es verdad lo que me has dicho»
    denies      Daniel had bad appearance   like not_said   «no tuviste mala apariencia»
    questions   [?] reason_for [NOT: Daniel had bad appearance]   link   «¿por qué no tuviste mala apariencia»
    affirms     Daniel has bad religion   like not_said   «tienes mala religión»
    affirms     [Daniel has bad religion] compares [Daniel had bad appearance]   link   «como tienes mala religión»
    denies      the actions, words and person of Daniel were horrible   like not_said   «no fueron horribles tus acciones, tus palabras y tu persona»
    questions   [?] reason_for [NOT: the actions, words and person of Daniel were horrible]   link   «¿Por qué no fueron horribles tus acciones»
    affirms     the creencia of Daniel is horrible   like not_said   «como lo es tu creencia»
    affirms     [the creencia of Daniel is horrible] compares [the actions, words and person of Daniel were horrible]   link   «como lo es tu creencia»
  Gloria exclaims to Daniel (told by the narrator)
    affirms     Daniel is impostor   like not_said   «¡Impostor, cien veces impostor!»   strengthens «cien veces»
    READER (3) Gloria expects a bad religion to show in body and conduct, and Daniel did not fit it.
    READER (3) What Daniel told her is that he is a Jew.
    READER (2) The questions are reproaches and not requests for an answer.
    READER (2) Daniel tells Gloria that she has insulted his raza and shares a common hatred.

```

### camborio-prendimiento

Federico García Lorca, Primer romancero gitano (1924-1927) (1928). <https://archive.org/details/romancerogitano_202401>

`WP-bffd7dd3ef64`: «Antonio, ¿quién eres tú? / Si te llamaras Camborio, / hubieras hecho una fuente / de sangre, con cinco chorros. / Ni tú eres hijo de nadie, / ni legítimo Camborio. / ¡Se acabaron los gitanos / que iban por el monte solos! / Están los viejos cuchillos, / tiritando bajo el polvo.»

Invented people. The name is refused because of a deed that he has not done: to be a Camborio is to have fought.

```text
  the voice of the poem tells
  not named asks to Antonio (told by the voice of the poem)
    questions   Antonio is ?   unclear not_said   «¿quién eres tú?»
  not named tells to Antonio (told by the voice of the poem)
    conditional Antonio is called Camborio   called not_said   «Si te llamaras Camborio»   contrary_to_fact «hubieras hecho»
    conditional Antonio makes a fountain of blood with five jets   acts once   «hubieras hecho una fuente
de sangre, con cinco chorros»   contrary_to_fact «hubieras hecho»
    denies      Antonio is son of anybody   tied lasting   «Ni tú eres hijo de nadie»
    denies      Antonio is a legítimo Camborio   classed lasting   «ni legítimo Camborio»
    affirms     [Antonio is called Camborio] condition_for [Antonio makes a fountain of blood with five jets]   link   «Si te llamaras Camborio»
  not named exclaims (told by the voice of the poem)
    affirms     gitanos went alone through the hills   acts often   «que iban por el monte solos»
    affirms     gitanos who went alone through the hills come to an end   becomes once   «¡Se acabaron los gitanos»
    affirms     the old knives shiver under the dust   like for_now   «Están los viejos cuchillos,
tiritando bajo el polvo»
    READER (2) A real Camborio would have fought and shed blood
    READER (3) Nobody fights any more
    READER (2) He is told that he does not deserve the name because he let himself be taken
    UNKNOWN (not_stated) who speaks to Antonio
    UNKNOWN (not_stated) whether it is said to him
```

## Unión con lo que ya estaba en la base (27 de diciembre)

Se añadieron a las posturas `same_as` y `tells`. No cambió ninguna palabra, postura ni declaración. Las unió un solo lector.

- **Cinco argumentos y diez retratos** de estos textos descansan en las mismas palabras que alguna postura, y ya están unidos: ninguno quedó fuera.
- **Hechos que alguna voz cuenta:** el corte de sayas (1957), las cofradías de Villefranque (1737), la orden de las Juntas de Gipuzkoa y dos expulsiones de Gabriel de Iturralde (1697), el ganado quitado a los vaqueros (1485) y la prisión de tres egipcianos (1545).

## Corregido el 27 de diciembre de 2026: `mombeltran-1595`

La lectura `T-ad40f727897b`, copiada arriba, se retiró. La imagen 11 dice «no era xitano sino castellano español», sin «e» y sin duda. El texto se apoya ahora en `T-f9e74b420a84` (imagen 11) y `T-2936950e48b1` (imagen 12), que tienen las mismas palabras enteras. «Español» es una palabra segura del abogado, y se quita la pregunta de si el papel la dice. Los demás pasos del desglose son los mismos. La razón entera está en [correcciones-enlaces-07](../correcciones-enlaces-07/report.md).

Las imágenes enteras traen cinco argumentos que la lectura retirada no tenía. Dos dicen lo mismo que una postura y se unen a ella (`AG-d83097e47fd2`, `AG-c7716594ebad`). Tres quedan aparte, con su razón, porque sus palabras no están en el trozo desglosado (`AG-4c9acd8e8824`, `AG-6c3a7e338a7e`, `AG-b55f5c4b74b4`).
