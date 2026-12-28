# Quién pregunta y quién responde, en nueve textos

- **Hecho por:** claude-opus-5-6, 27 de diciembre de 2026
- **Pedido por:** la persona dueña del proyecto, el 27 de diciembre de 2026
- **De dónde salen las palabras:** de pasajes que ya estaban en la base. No se volvieron a mirar las imágenes
- **Cómo se lee este archivo:** [docs/SAYINGS.es.md](../../docs/SAYINGS.es.md)

## Qué hay aquí

Nueve textos que el modelo no había visto. En cinco, unas preguntas y sus respuestas. En otro, un testigo que responde a preguntas que no están en el texto. Los otros tres son una orden real sobre gitanos y dos obras literarias. **No añade ninguna afirmación a la base y no cambia ninguna.** Se eligieron para probar las reglas, así que sus cuentas no dicen nada del resto.

## Cuánto coincidieron los lectores

Dos lectores trabajaron por separado, con la guía delante. **Los dos eran Claude**, así que su acuerdo muestra que la guía se entiende igual dos veces, y no que la lectura sea la correcta.

| Qué se comparó | Coincidencia |
| --- | --- |
| Posturas (sin los enlaces) que hallaron los dos | 129, de 144 y 154 |
| Afirma, niega, pregunta… | 124 de 129 |
| `kind`, ya con `called` y `classed` separados | 127 de 129 |
| `holds`, con el orden nuevo | 119 de 129. En la prueba anterior, 127 de 145 |
| `norm`, con `banned` y `power` | 129 de 129 |
| Enlaces que hallaron los dos | 10, de 15 y 12, y con la misma relación |
| Qué respuesta va con qué pregunta | Las mismas 14 en los dos |
| Cosas que trajo quien preguntaba y el otro aceptó o negó | Las mismas 10 en los dos |

- **Las posturas que halló uno solo** son sobre todo la misma cosa con un trozo distinto de las palabras, o cargos y oficios que un lector separó y el otro dejó dentro del nombre.
- **Lo que prueba poco:** `called` y `classed` salen en pocas declaraciones, y `power` en una sola («qualquier confesor podía absolver»).

## Lo que cambió en las reglas

Son los puntos en que los lectores dijeron que habían tenido que adivinar:

- Una orden que depende de un «si» sigue siendo `calls_for`.
- Lo que una orden manda averiguar es `questions`. En esto no coincidieron: uno puso `leaves_open` en los cinco casos.
- Un sí corto y lo que se añade detrás son dos declaraciones.
- «No es verisimil que…» es una negación debilitada.
- Ser «de raza de agotes» es `classed`. La descendencia de una persona es `tied`.
- Un estado al que el texto pone final es `for_now`.
- `obtained` va en el primer dicho de la persona de quien se obtuvieron las palabras. Los dos lectores habían puesto `examination` en interrogatorios de acusados. Con la regla aclarada son `confession`.

La lectura acordada parte de la de un lector, corregida con estas reglas. Los identificadores de personas y los grupos se pusieron después, y no entraron en la prueba.

## Lo que no tiene campo todavía

- Si una respuesta contesta de lado, o deja sin contestar parte de la pregunta. Va en `unknowns` o en la nota del texto.
- Los puntos en que el escribano resume en vez de copiar. El texto no lo dice.

## Los textos, uno a uno

Primero las palabras y después la lectura, como la escribe `python3 tools/check_sayings.py --show`.

### contreras-audiencia-1649

AHN, Inquisición, 33, Exp.46 (1649..1650). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/4389003>

`T-84c9fcf390c0`: «Preg(unta)do si es christiano baupticado y confirmado y si oye missa confiessa y comulga en los tienpos que manda la s(an)ta madre yglesia. Dixo que es christiano baupticado y confirmado y q(ue) le baupticaron en la yglesia mayor de sevilla abra doçe años y que le bauptiço el canonigo don matheo bazquez Arçediano de Carmona y que dentro de dos semanas le confirmaron en la cassa del obispo que asiste en sevilla y que fueron sus Padrinos Don fran(cis)co de mendoça y la marquessa de Peñaflor. Signose y santiguose y dixo el Paternoste(r) Abemaria y credo en Romançe Bien dichos y la salbe en Romançe mal dicha y los mandamientos de la ley de dios Bien dichos y dixo que no savia otra cossa de la dotrina christiana = Preguntado si sabe leer ni escrivir / dixo q(ue) no sabe leer ni escrivir = Preguntado Por el discurso de su bida / Dixo que el naçio en marruecos y se crio alli y fue soldado y le prendio el marques de santa Cruz en un aduar y le trujo a españa y le bendieron en sevilla a don matheo bazquez Arçediano de Carmona y despues Passo a Poder del dicho don diego de Ribas y a estado en madrid asta que le Prendieron Por este s(an)to ofiçio = Preguntado si sabe o presume la caussa Porque A sido pres[o y] traido a este s(an)to ofiçio =»

The name comes from the same document. The prisoner says yes to 'baptised and confirmed' and then tells when, where and by whom: the short yes and the fuller fact are kept as separate statements, because equal parts would otherwise not meet the question. Offices and titles of the people named stay inside the subject or object. 'Until' a past date fits neither for_now nor lasting well; for_now was chosen.

```text
  the clerk of the Inquisition of Toledo tells
    affirms     Juan de Contreras crossed himself   acts once   «Signose y santiguose»
    affirms     Juan de Contreras said the Paternoster, Ave Maria and Credo {how: well said, in: Romance}   acts once   «dixo el Paternoste(r) Abemaria y credo en Romançe Bien dichos»
    affirms     Juan de Contreras said the Salve {how: badly said, in: Romance}   acts once   «la salbe en Romançe mal dicha»
    affirms     Juan de Contreras said the commandments of the law of God {how: well said}   acts once   «los mandamientos de la ley de dios Bien dichos»
  not named: whoever asks for the Inquisition of Toledo asks to Juan de Contreras (told by the clerk of the Inquisition of Toledo)
    questions   Juan de Contreras is christiano   classed not_said   «si es christiano»
    questions   Juan de Contreras was baptised   undergoes once   «baupticado»
    questions   Juan de Contreras was confirmed   undergoes once   «confirmado»
    questions   Juan de Contreras hears mass {when: at the times that the holy mother church commands}   acts often   «si oye missa»
    questions   Juan de Contreras confesses {when: at the times that the holy mother church commands}   acts often   «confiessa»
    questions   Juan de Contreras takes communion {when: at the times that the holy mother church commands}   acts often   «comulga en los tienpos que manda la s(an)ta madre yglesia»
  Juan de Contreras tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «si es christiano baupticado y confirmado y si oye missa conf»
    affirms     Juan de Contreras is christiano   classed not_said   «es christiano»
    affirms     Juan de Contreras was baptised   undergoes once   «baupticado»
    affirms     Juan de Contreras was confirmed   undergoes once   «confirmado»
    affirms     Juan de Contreras was baptised {where: in the main church of Seville, when: about twelve years ago}   undergoes once   «le baupticaron en la yglesia mayor de sevilla abra doçe años»   weakens «abra»
    affirms     canon don matheo bazquez, Archdeacon of Carmona baptised Juan de Contreras   acts once   «le bauptiço el canonigo don matheo bazquez Arçediano de Carmona»
    affirms     Juan de Contreras was confirmed {when: within two weeks of the baptism, where: in the house of the bishop who assists in Seville}   undergoes once   «dentro de dos semanas le confirmaron en la cassa del obispo que asiste en sevilla»
    affirms     Don francisco de mendoça and the marquessa de Peñaflor were godparents of Juan de Contreras   tied lasting 2   «fueron sus Padrinos Don fran(cis)co de mendoça y la marquessa de Peñaflor»
  Juan de Contreras tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)
    denies      Juan de Contreras knows something else of the Christian doctrine   like not_said   «no savia otra cossa de la dotrina christiana»
  not named: whoever asks for the Inquisition of Toledo asks to Juan de Contreras (told by the clerk of the Inquisition of Toledo)
    questions   Juan de Contreras can read   acts not_said   «si sabe leer»
    questions   Juan de Contreras can write   acts not_said   «si sabe leer ni escrivir»
  Juan de Contreras tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «si sabe leer ni escrivir»
    denies      Juan de Contreras can read   acts not_said   «no sabe leer»
    denies      Juan de Contreras can write   acts not_said   «no sabe leer ni escrivir»
  not named: whoever asks for the Inquisition of Toledo asks to Juan de Contreras (told by the clerk of the Inquisition of Toledo)
    questions   Juan de Contreras has lived ?   acts not_said   «Por el discurso de su bida»
  Juan de Contreras tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «Por el discurso de su bida»
    affirms     Juan de Contreras was born {where: in marruecos}   undergoes once   «el naçio en marruecos»
    affirms     Juan de Contreras grew up {where: in marruecos}   undergoes not_said   «se crio alli»
    affirms     Juan de Contreras was a soldier   tied not_said   «fue soldado»
    affirms     Juan de Contreras was captured by the marques de santa Cruz {where: in an aduar}   undergoes once   «le prendio el marques de santa Cruz en un aduar»
    affirms     Juan de Contreras was brought by the marques de santa Cruz {where: to Spain}   undergoes once   «le trujo a españa»
    affirms     Juan de Contreras was sold to don matheo bazquez, Archdeacon of Carmona {where: in Seville}   undergoes once   «le bendieron en sevilla a don matheo bazquez Arçediano de Carmona»
    affirms     Juan de Contreras passed into the power of don diego de Ribas {when: afterwards}   undergoes once   «despues Passo a Poder del dicho don diego de Ribas»
    affirms     Juan de Contreras has been in madrid {when: until he was arrested}   tied for_now   «a estado en madrid asta que le Prendieron»
    affirms     Juan de Contreras was arrested by this Holy Office   undergoes once   «le Prendieron Por este s(an)to ofiçio»
  not named: whoever asks for the Inquisition of Toledo asks to Juan de Contreras (told by the clerk of the Inquisition of Toledo)
    questions   Juan de Contreras knows the cause why he was arrested and brought to this Holy Office   like not_said   «si sabe»
    questions   Juan de Contreras presumes the cause why he was arrested and brought to this Holy Office   like not_said   «presume la caussa Porque A sido pres[o y] traido a este s(an)to ofiçio»
    READER (3) He was a slave: captured, sold and passed from one master to another.
    READER (3) The question takes for granted that there is a cause for his arrest.
    UNKNOWN (not_stated) whether he hears mass, confesses and takes communion when the Church commands: he was asked and the answer written here passes over it
    UNKNOWN (not_stated) whether he was asked what else he knew of the doctrine, or said it unasked
    UNKNOWN (not_read) what he answered to the last question / 
```

### yuce-franco-hostia-1491

Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco (1490-12-17..1491-11-18). <https://archive.org/details/boletndelarealac11madr>

`T-805d958816c1`: «Fue preguntado si el dicho alonso franco, ó el dicho benito garcía fablaron con este confesante cerca de la dicha hostia consagrada, déspués que gela dió. Dixo que non. Fue preguntado si le dieron alguna cosa de lo que le prometieron. Dixo que nunca le dieron nada. Fue preguntado quanto tienpo, después que este confesante dió la dicha hostia consagrada al dicho benito garcía, prendieron al dicho alonso franco é á sus hermanos. Dixo que los prendieron después, obra de cinco meses poco más ó menos. Fuele preguntado por sus Reverencias si creía él que en la hostia consagrada eslava y está el cuerpo verdadero deihesu christó. Dixo que siempre aquello creyó, antes que diese la dicha hostia, y agora tanbién lo cree, é quando la dió tanbién lo creía; é que alonso franco é benito garcía, cada uno por sí, quando sobrello fablavan con este confesante le desían que era pecado dar la dicha hostia consagrada de aquella manera, más que non era heregía, éque qualquier confesor podía absolver de aquel pecado. É que por el presente non se le acuerda más ; é que cada é quando que más se le acordare lo verná desiendo. E dise este confesante que cuando sacó la dicha hostia consagrada del sagrario, que falló dos hostias consagradas, y tomó la una Jiostia y dexó la otra. E dise que aquella sola se quedó en el sagrario, é non puso otra en su lugar que non fuese consagrada. Á la qual dicha confesión estovieron presentes el padre fray johán gallego Religioso de santo thomás é iohán blazquez capellán de la dicha inquisición. .»

He denies that Alonso Franco or Benito García spoke with him about the host after he gave it, and later tells what they said when they spoke of it: both are kept, and the time of the second is an unknown. The first answer to the belief question (yes) and its fuller form (always) are two statements. His offer to tell more later changes the force, so it is a saying of its own.

```text
  the clerk of the Inquisition of Ávila tells
    affirms     fray johán gallego, Religious of santo thomás, and iohán blazquez, chaplain of the inquisition were present at this confession   tied once 2   «Á la qual dicha confesión estovieron presentes el padre fray johán gallego Religioso de santo thomás é iohán blazquez capellán de la dicha inquisición»
  not named: whoever asks for the Inquisition of Ávila asks to Yucé Franco (told by the clerk of the Inquisition of Ávila)
    questions   alonso franco or benito garcía spoke with Yucé Franco {about: the consecrated host, when: after he gave it}   acts not_said   «si el dicho alonso franco, ó el dicho benito garcía fablaron con este confesante cerca de la dicha hostia consagrada, déspués que gela dió»
  Yucé Franco tells to not named: whoever asks for the Inquisition of Ávila (told by the clerk of the Inquisition of Ávila)   answers «si el dicho alonso franco, ó el dicho benito garcía fablaron»
    denies      alonso franco or benito garcía spoke with Yucé Franco {about: the consecrated host, when: after he gave it}   acts not_said   «Dixo que non»
  not named: whoever asks for the Inquisition of Ávila asks to Yucé Franco (told by the clerk of the Inquisition of Ávila)
    questions   they (alonso franco and benito garcía, or others) gave Yucé Franco {what: something of what they promised him}   acts not_said   «si le dieron alguna cosa de lo que le prometieron»
  Yucé Franco tells to not named: whoever asks for the Inquisition of Ávila (told by the clerk of the Inquisition of Ávila)   answers «si le dieron alguna cosa de lo que le prometieron»
    denies      they (alonso franco and benito garcía, or others) gave Yucé Franco {what: something of what they promised him}   acts not_said   «nunca le dieron nada»
  not named: whoever asks for the Inquisition of Ávila asks to Yucé Franco (told by the clerk of the Inquisition of Ávila)
    questions   alonso franco and his brothers were arrested {when: ? after he gave the consecrated host to benito garcía}   undergoes once   «quanto tienpo, después que este confesante dió la dicha hostia consagrada al dicho benito garcía, prendieron al dicho alonso franco é á sus hermanos»
  Yucé Franco tells to not named: whoever asks for the Inquisition of Ávila (told by the clerk of the Inquisition of Ávila)   answers «quanto tienpo, después que este confesante dió la dicha host»
    affirms     alonso franco and his brothers were arrested {when: about five months after he gave the consecrated host to benito garcía}   undergoes once   «los prendieron después, obra de cinco meses poco más ó menos»   weakens «obra de cinco meses poco más ó menos»
  their Reverences (the inquisitors) asks to Yucé Franco (told by the clerk of the Inquisition of Ávila)
    questions   Yucé Franco believes (the true body of Jesus Christ is in the consecrated host)   like not_said   «si creía él que en la hostia consagrada eslava y está el cuerpo verdadero deihesu christó»
  Yucé Franco tells to their Reverences (the inquisitors) (told by the clerk of the Inquisition of Ávila)   answers «si creía él que en la hostia consagrada eslava y está el cue»
    affirms     Yucé Franco believes (the true body of Jesus Christ is in the consecrated host)   like not_said   «aquello creyó»
    affirms     Yucé Franco believes (the true body of Jesus Christ is in the consecrated host) {when: always: before he gave the host, when he gave it, and now}   like lasting   «siempre aquello creyó, antes que diese la dicha hostia, y agora tanbién lo cree, é quando la dió tanbién lo creía»
    denies      Yucé Franco remembers more {when: at present}   like for_now   «por el presente non se le acuerda más»
  alonso franco and benito garcía, each by himself tells to Yucé Franco (told by Yucé Franco)
    affirms     giving the consecrated host in that way is a sin   like not_said   «era pecado dar la dicha hostia consagrada de aquella manera»
    denies      giving the consecrated host in that way is heresy   like not_said   «non era heregía»
    affirms     confessors power absolve from that sin   acts not_said all   «qualquier confesor podía absolver de aquel pecado»
    affirms     [giving the consecrated host in that way is a sin] contrasts [NOT: giving the consecrated host in that way is heresy]   link   «más que non era heregía»
  Yucé Franco promises to their Reverences (the inquisitors) (told by the clerk of the Inquisition of Ávila)
    conditional Yucé Franco remembers more {when: later, whenever it may be}   like not_said   «cada é quando que más se le acordare»
    conditional Yucé Franco comes and tells it   acts not_said   «lo verná desiendo»
    affirms     [Yucé Franco remembers more {when: later, whenever it may be}] condition_for [Yucé Franco comes and tells it]   link   «cada é quando que más se le acordare lo verná desiendo»
  Yucé Franco tells to not named: whoever asks for the Inquisition of Ávila (told by the clerk of the Inquisition of Ávila)
    affirms     Yucé Franco found two consecrated hosts {when: when he took the host out of the tabernacle}   acts once   «cuando sacó la dicha hostia consagrada del sagrario, que falló dos hostias consagradas»
    affirms     Yucé Franco took one of the two hosts   acts once   «tomó la una Jiostia»
    affirms     Yucé Franco left the other host   acts once   «dexó la otra»
    affirms     only the other host remained in the tabernacle   tied not_said   «aquella sola se quedó en el sagrario»
    denies      Yucé Franco put another host, not consecrated, in its place   acts once   «non puso otra en su lugar que non fuese consagrada»
    READER (3) The question takes for granted that they had promised him something for the host.
    READER (2) Alonso Franco and Benito García, as he tells it, leave the rule on heresy standing and say that this deed does not fall under it. [accepts: Whoever misuses the consecrated host commits heresy]
    UNKNOWN (undecided) whether they told him this before or after he gave the host: he denied that they spoke with him about it afterwards
    UNKNOWN (undecided) who «they» are that promised and did not give
    UNKNOWN (not_stated) whether he was asked about the hosts in the tabernacle or told it unasked / 
```

### maria-de-arana-ley-de-moros-1596

AHN, Inquisición, 191, Exp.17 Proceso de fe de María de Arana, Inquisición de Toledo (1594..1598). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4543892>

`T-254218cb22e3`: «manera que tiene dicha y que tubo por buena la ley de los moros para su salbacion, sabia y entendia que la Yglesia catolica rromana tenia lo contrario: dixo que si savia, y con todo eso tubo por buena en su coraçon la ley de los moros. / Preguntada que tanto tiempo a que tubo por buena la ley de los moros y hasta quando: dixo que desde que estaba en Seron hasta que vino a este Santo Officio y hasta oy que lo confiesa. / Fuele dicho que no es verisimil que aviendo ella tenido por buena para su salbacion la ley de los moros tanto tiempo aya dexado de hazer las ceremonias de la dicha ley y tratadolo con otras personas…: dixo que ella cree que su[s] señorias usaran con ella de mysericordia, pero que asi la salbe Dios que no save otra cosa ni lo a tratado con nadie. / Fuele dicho que ella a dicho que a tratado con su hermano [? abreviado «her.no»], que pues es assi que declare que cosas destas a tratado con él: dixo que no a tratado con él cosa alguna dellas, antes sienpre andava rriñendo con él. … / Preguntada que es lo que agora tiene y cree y en que ley quiere bibir y morir de aqui adelante: //»

The passage starts inside a question and ends with one. In «no es verisimil que ... aya dexado de hazer las ceremonias ... y tratadolo con otras personas» the reach of «dexado de» over «tratadolo» is not plain in grammar; the sense (they do not believe that she kept it to herself) is taken, so that her denial meets it. What is presented to her as already said is a saying of hers inside theirs.

```text
  the clerk of the Inquisition of Toledo tells
  not named: whoever asks for the Inquisition of Toledo asks to María de Arana (told by the clerk of the Inquisition of Toledo)
    questions   María de Arana knew (the Roman Catholic Church held the contrary (of holding the ley de los moros good for salvation))   like not_said   «sabia y entendia que la Yglesia catolica rromana tenia lo contrario»
  María de Arana tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «manera que tiene dicha y que tubo por buena la ley de los mo»
    affirms     María de Arana knew (the Roman Catholic Church held the contrary (of holding the ley de los moros good for salvation))   like not_said   «si savia»
    affirms     María de Arana held good the ley de los moros {where: in her heart}   like not_said   «tubo por buena en su coraçon la ley de los moros»
    affirms     [María de Arana knew (the Roman Catholic Church held the contrary (of holding the ley de los moros good for salvation))] even_if [María de Arana held good the ley de los moros {where: in her heart}]   link   «con todo eso»
  not named: whoever asks for the Inquisition of Toledo asks to María de Arana (told by the clerk of the Inquisition of Toledo)
    questions   María de Arana held good the ley de los moros {since: ?, until: ?}   like not_said   «que tanto tiempo a que tubo por buena la ley de los moros y hasta quando»
  María de Arana tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «que tanto tiempo a que tubo por buena la ley de los moros y »
    affirms     María de Arana held good the ley de los moros {since: since she was in Seron, until: until she came to this Holy Office and until today, when she confesses it}   like for_now   «desde que estaba en Seron hasta que vino a este Santo Officio y hasta oy que lo confiesa»
  not named: whoever asks for the Inquisition of Toledo tells to María de Arana (told by the clerk of the Inquisition of Toledo)
    affirms     María de Arana held good the ley de los moros {how long: so much time, for what: for her salvation}   like not_said   «aviendo ella tenido por buena para su salbacion la ley de los moros tanto tiempo»
    denies      María de Arana left off performing the ceremonies of that law   acts not_said   «no es verisimil que aviendo ella tenido por buena para su salbacion la ley de los moros tanto tiempo aya dexado de hazer las ceremonias de la dicha ley»   weakens «no es verisimil»
    affirms     María de Arana discussed it with other people   acts not_said   «no es verisimil que aviendo ella tenido por buena para su salbacion la ley de los moros tanto tiempo aya dexado de hazer las ceremonias de la dicha ley y tratadolo con otras personas»   weakens «no es verisimil»
    affirms     [María de Arana held good the ley de los moros {how long: so much time, for what: for her salvation}] reason_for [NOT: María de Arana left off performing the ceremonies of that law]   link   «aviendo ella tenido por buena para su salbacion la ley de los moros tanto tiempo»
  María de Arana tells to their lordships (the inquisitors) (told by the clerk of the Inquisition of Toledo)   answers «no es verisimil que aviendo ella tenido por buena para su sa»
    affirms     María de Arana believes (their lordships will use mercy with María de Arana)   like not_said   «ella cree que su[s] señorias usaran con ella de mysericordia»
    denies      María de Arana knows something else   like not_said   «no save otra cosa»   strengthens «asi la salbe Dios»
    denies      María de Arana discussed it with other people   acts not_said   «ni lo a tratado con nadie»   strengthens «asi la salbe Dios»
    affirms     [María de Arana believes (their lordships will use mercy with María de Arana)] contrasts [NOT: María de Arana knows something else]   link   «pero que»
  not named: whoever asks for the Inquisition of Toledo tells to María de Arana (told by the clerk of the Inquisition of Toledo)
  María de Arana tells (told by not named: whoever asks for the Inquisition of Toledo)
    affirms     María de Arana has dealt with her brother   acts not_said   «a tratado con su hermano»
  not named: whoever asks for the Inquisition of Toledo orders to María de Arana (told by the clerk of the Inquisition of Toledo)
    affirms     María de Arana has dealt with her brother   acts not_said   «pues es assi»
    calls_for   María de Arana declares (María de Arana has discussed with her brother ? of these things)   acts once   «que declare que cosas destas a tratado con él»
    questions   María de Arana has discussed with her brother ? of these things   acts not_said   «que cosas destas a tratado con él»
    affirms     [María de Arana has dealt with her brother] reason_for [María de Arana declares (María de Arana has discussed with her brother ? of these things)]   link   «pues es assi que declare»
  María de Arana tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «pues es assi que declare que cosas destas a tratado con él»
    denies      María de Arana has discussed with her brother some of these things   acts not_said   «no a tratado con él cosa alguna dellas»
    affirms     María de Arana quarrelled with her brother   acts often   «sienpre andava rriñendo con él»
    affirms     [María de Arana quarrelled with her brother] instead_of [NOT: María de Arana has discussed with her brother some of these things]   link   «antes sienpre andava rriñendo con él»
  not named: whoever asks for the Inquisition of Toledo asks to María de Arana (told by the clerk of the Inquisition of Toledo)
    questions   María de Arana holds and believes ? {when: now}   like for_now   «que es lo que agora tiene y cree»
    questions   María de Arana wants to live and die in ? law {when: from now on}   like lasting   «en que ley quiere bibir y morir de aqui adelante»
    READER (2) She leaves standing the demand to confess everything, hopes for mercy, and says that there is no more to tell. [accepts: Whoever has strayed from the faith must confess it whole, with everybody who shared it]
    READER (3) The question takes for granted that she held the law of the Moors good for her salvation, as she had already said.
    UNKNOWN (not_read) the beginning of the question
    UNKNOWN (not_stated) whether she performed the ceremonies: her answer does not speak of them expressly
    UNKNOWN (undecided) whether the word is «hermano»: the transcription resolves the abbreviation «her.no» with a question mark
    UNKNOWN (undecided) what exactly she had said about dealing with her brother: these matters, or something else
    UNKNOWN (undecided) whether she held it until she came to the Holy Office or until today: the words say both
    UNKNOWN (not_read) what stands in the two places marked with an ellipsis
    UNKNOWN (not_read) what she answered to the last question / 
```

### ysabel-cortes-1625

AHN, Inquisición, 84, Exp.5 (1625-01). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/4434507>

`T-3e5da6be320b`: «dijo que nunca a tenido otro nonbre mas que el de Ysabel Cortes lo qual se podra saber y aberiguar en el bar(r)io donde a bi[b]ido y bibia quando la prendieron. Preguntada en que se ocupa en la corte y quanto abia que abia benido a ella dijo que abria seis u ocho meses questaba en Madrid y que abia benido a solicitar un pleyto de su marido que le abian condenado a galeras y abia apelado de la sentencia y que jamas abia echo cosa por donde la pudiesen castigar sino es que algunas beces decia la buena bentura por sacar alguna cosa para comer»

«No other name but Ysabel Cortes» does two things: it denies another name and affirms this one. «sino es que» (except that) has no relation of its own among the links; contrasts was used. The question on what she does is answered only sideways.

```text
  the clerk of the Inquisition of Toledo tells
  Ysabel Cortes tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)
    denies      Ysabel Cortes has had another name   called not_said   «nunca a tenido otro nonbre»
    affirms     Ysabel Cortes has had the name Ysabel Cortes   called lasting   «nunca a tenido otro nonbre mas que el de Ysabel Cortes»
    affirms     her having had no other name can be learnt and found out {where: in the neighbourhood where she lived}   undergoes not_said   «lo qual se podra saber y aberiguar en el bar(r)io»
    affirms     Ysabel Cortes lived in that neighbourhood {when: before, and when she was arrested}   tied not_said   «donde a bi[b]ido y bibia quando la prendieron»
    affirms     Ysabel Cortes was arrested   undergoes once   «la prendieron»
  not named: whoever asks for the Inquisition of Toledo asks to Ysabel Cortes (told by the clerk of the Inquisition of Toledo)
    questions   Ysabel Cortes works at ? {where: at the court}   acts not_said   «en que se ocupa en la corte»
    questions   Ysabel Cortes came to the court {when: ?}   acts once   «quanto abia que abia benido a ella»
  Ysabel Cortes tells to not named: whoever asks for the Inquisition of Toledo (told by the clerk of the Inquisition of Toledo)   answers «en que se ocupa en la corte y quanto abia que abia benido a »
    affirms     Ysabel Cortes has been in Madrid {how long: six or eight months}   tied not_said   «abria seis u ocho meses questaba en Madrid»   weakens «abria seis u ocho meses»
    affirms     Ysabel Cortes came to Madrid {for what: to pursue a lawsuit of her husband}   acts once   «abia benido a solicitar un pleyto de su marido»
    affirms     her husband was sentenced to the galleys   undergoes once   «le abian condenado a galeras»
    affirms     her husband, or she for him appealed against the sentence   acts once   «abia apelado de la sentencia»
    denies      Ysabel Cortes did something for which she could be punished   acts not_said   «jamas abia echo cosa por donde la pudiesen castigar»
    affirms     Ysabel Cortes told the buena bentura   acts often   «algunas beces decia la buena bentura»
    affirms     [Ysabel Cortes told the buena bentura] contrasts [NOT: Ysabel Cortes did something for which she could be punished]   link   «sino es que algunas beces decia la buena bentura»
    affirms     [Ysabel Cortes gets something to eat] purpose_of [Ysabel Cortes told the buena bentura]   link   «por sacar alguna cosa para comer»
    READER (2) She leaves the rule against fortune-telling standing and makes the deed small: sometimes, and to eat. [accepts: Telling fortunes is punished]
    UNKNOWN (not_read) what she was asked before the first answer
    UNKNOWN (undecided) who appealed, the husband or she
    UNKNOWN (undecided) whether she grants that telling fortunes could be punished, or only mentions it / 
```

### montanel-bula-1763

AHN, Inquisición, 3732, Exp.400 (1763). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/1681955>

`T-1cabf0bf8744`: «respondio q(ue) eso de la bula es una patarata: q(ue) le pregunto el dec(laran)te si creia en Dios? y respondio ia se ve q(ue) creo [final comido por el margen], mas eso de ser precisa la bula, para comer huevos en quaresma, era como el decir q(ue) caian almas en el Infierno como los copos de nieve en tierra, quando nieva: q(ue) este dec(laran)te le dijo si creia lo q(ue) se decia en los pulpitos? y respondio q(ue) tampoco creia el q(ue) huviesse Infierno»

The name comes from the same document. Three voices one inside another: the summary, the witness, and the talk that the witness tells. The accused compares the need of the bull with an image of souls falling into Hell and never says in so many words that either is false: only the comparison is a stance, and the denial is an interpretation.

```text
  not named: whoever wrote the summary of the case tells
  the witness («el declarante») tells to not named (told by not named: whoever wrote the summary of the case)
  Mateo Montanel tells to the witness («el declarante») (told by the witness («el declarante»))
    affirms     that business of the bull is una patarata   like not_said   «eso de la bula es una patarata»
  the witness («el declarante») asks to Mateo Montanel (told by the witness («el declarante»))
    questions   Mateo Montanel believes in God   like not_said   «si creia en Dios?»
  Mateo Montanel tells to the witness («el declarante») (told by the witness («el declarante»))   answers «si creia en Dios?»
    affirms     Mateo Montanel believes in God   like not_said   «ia se ve q(ue) creo»   strengthens «ia se ve»
    affirms     [whoever eats eggs in Lent must have the bull] compares [souls fall into Hell {how: like snowflakes on the ground when it snows}]   link   «eso de ser precisa la bula, para comer huevos en quaresma, era como el decir q(ue) caian almas en el Infierno como los copos de nieve en tierra»
  the witness («el declarante») asks to Mateo Montanel (told by the witness («el declarante»))
    questions   Mateo Montanel believes what is said in the pulpits   like not_said   «si creia lo q(ue) se decia en los pulpitos?»
  Mateo Montanel tells to the witness («el declarante») (told by the witness («el declarante»))   answers «si creia lo q(ue) se decia en los pulpitos?»
    denies      Mateo Montanel believes (Hell exists)   like not_said   «tampoco creia el q(ue) huviesse Infierno»
    READER (3) He holds that the bull is not needed to eat eggs in Lent, and mocks the image of souls falling like snow.
    READER (3) He attacks the reason of the rule on the bull, and not only its reach. [questions_ground: To eat eggs in Lent one needs the bull]
    READER (2) He does not believe what is said in the pulpits either.
    UNKNOWN (not_read) what was said to him that he answers with the patarata
    UNKNOWN (illegible) the words lost in the margin after «creo»
    UNKNOWN (not_read) who the witness is
    UNKNOWN (not_stated) how the witness came to declare / 
```

### estrada-canela-1555

AGI, PATRONATO, 116, N.2, R.1 (1555-04..1555-05). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/123749>

`T-47188ed1fe10`: «El d(ic)ho Fran(cis)co de Estrada, vezino de la çibdad de Salamanca, estante al presente en esta corte e villa de Vall(adol)id […] A la primera pregunta dixo que conoçe al d(ic)ho Antonio Rrodriguez de diez y ocho años a esta parte poco mas o menos e le conoçio en la çibdad de Salamanca ser vezino e morador della e despues le conoçio en las probinçias del Peru»

The question is not in the text, so the answer has no «answers». To know somebody is placed as tied. Being a neighbour of Salamanca is both how he knew him and a statement about Rodríguez, and is kept apart.

```text
  not named: the clerk of the proof tells
    affirms     Francisco de Estrada is a vezino of the city of Salamanca   tied not_said   «vezino de la çibdad de Salamanca»
    affirms     Francisco de Estrada is staying in this court and town of Valladolid   tied for_now   «estante al presente en esta corte e villa de Vall(adol)id»
  Francisco de Estrada tells to not named: whoever takes the proof (told by not named: the clerk of the proof)
    affirms     Francisco de Estrada knows Antonio Rrodriguez {how long: for eighteen years}   tied for_now   «conoçe al d(ic)ho Antonio Rrodriguez de diez y ocho años a esta parte poco mas o menos»   weakens «poco mas o menos»
    affirms     Francisco de Estrada knew Antonio Rrodriguez {where: in the city of Salamanca}   tied not_said   «le conoçio en la çibdad de Salamanca»
    affirms     Antonio Rrodriguez was a vezino and resident of the city of Salamanca   tied not_said   «ser vezino e morador della»
    affirms     Francisco de Estrada knew Antonio Rrodriguez {where: in the provinces of Peru, when: afterwards}   tied not_said   «despues le conoçio en las probinçias del Peru»
    READER (3) Both men were in Peru.
    UNKNOWN (not_read) what the first question asked
    UNKNOWN (not_read) what stands in the place marked «[…]» / 
```

### orden-gitanos-1746

ARChV, CÉDULAS Y PRAGMÁTICAS, CAJA 25,40 (1746-07-19..1746-08-01). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/7340339>

`T-8f1ccd96e503`: «Oviedo, Orense, Betanzos, San Phelipe, Colinjativa, Orihuela, Alcira, Castellòn de la Plana, Calatayud, Tarazona, Teruel, Daroca, Borja, y Balbastro: Tambien sabeis, que por Provision expedida por los del nuestro Consejo en ocho de Octubre de mil setecientos treinta y ocho, se declarò havian debido estàr en su fuerza, y vigor la Pragmatica, y Provisiones expedidas por los del nuestro Consejo en quatro de Febrero de setecientos y veinte y siete, y catorce de Septiembre de setecientos treinta y uno, segun, y como en cada una de ellas con mas extension se contenìa; y en su consequencia se mandò à las Justicias de las Ciudades, y Villas, que quedan mencionadas, registrassen las personas de los que se decian Gitanos, sus casas, y habitaciones, y viessen si vivian de otros oficios que los que les estaban permitidos, y si tenian alguna de las cosas que les estaban vedadas; si usaban trage diferente; si hablaban la lengua gerigonza; si hospedaban, ò tenian alguna comunicacion, ò trato con Gitanos forasteros; y hallandoles transgressores de qualquiera de los Capitulos de la Pragmatica, ù Ordenes posteriores, les impusiessen las penas en ella establecidas, y diessen cuenta de ello al Tribunal donde correspondiesse, con otras prevenciones que mas por extenso resultan, y se expressan en dicha Provision: Assimismo os consta, que por Real Cedula de nuestra Real Persona de treinta de Octubre de mil setecientos quarenta y cinco se mandò, que todos los Comandantes Generales, Intendentes, y Corregidores de Cabezas de Provincias, hiciessen publicar Vandos, y fixar Edictos, para que todos los Gitanos, que tenian vecindad en las Ciudades, y Villas de su assignacion, se restituyessen en el»

Only from «y en su consequencia se mandò» to «al Tribunal donde correspondiesse» was read. The provision of 1738 is told by the king in 1746, in indirect speech but with its content, so it is a saying inside his. The king speaks as «nuestro» and «nuestra» in the rest of the passage. What the justices had to look into is `questions`: nobody says that it was so.

```text
  the king, in the royal order of 1746 tells to not named in the part read
  not named in the part read («se mandò»): the provision that the king recalls orders to the justices of the cities and towns mentioned (told by the king, in the royal order of 1746)
    calls_for   the justices of the cities and towns mentioned search the persons, houses and dwellings of those who called themselves Gitanos   acts not_said   «registrassen las personas de los que se decian Gitanos, sus casas, y habitaciones»
    affirms     those to be searched call themselves Gitanos   called not_said   «los que se decian Gitanos»
    calls_for   the justices of the cities and towns mentioned see whether they break the orders on trades, things, dress, language and dealings   acts not_said   «viessen si vivian de otros oficios»
    questions   those who called themselves Gitanos live by trades other than those allowed to them   acts not_said   «si vivian de otros oficios que los que les estaban permitidos»
    questions   those who called themselves Gitanos have some of the things banned to them   tied not_said   «si tenian alguna de las cosas que les estaban vedadas»
    questions   those who called themselves Gitanos wear different dress   acts not_said   «si usaban trage diferente»
    questions   those who called themselves Gitanos speak the lengua gerigonza   acts not_said   «si hablaban la lengua gerigonza»
    questions   those who called themselves Gitanos lodge Gitanos from elsewhere   acts not_said   «si hospedaban»
    questions   those who called themselves Gitanos have communication or dealings with Gitanos from elsewhere   acts not_said   «tenian alguna comunicacion, ò trato con Gitanos forasteros»
    affirms     those who called themselves Gitanos may live by certain trades   acts not_said   «les estaban permitidos»
    affirms     those who called themselves Gitanos banned have certain things   tied not_said   «les estaban vedadas»
    conditional those who called themselves Gitanos are found to have broken some chapter of the Pragmatica or later orders   undergoes not_said   «hallandoles transgressores de qualquiera de los Capitulos de la Pragmatica, ù Ordenes posteriores»
    calls_for   the justices of the cities and towns mentioned impose on them the penalties established in the Pragmatica   acts not_said   «les impusiessen las penas en ella establecidas»
    affirms     the penalties are established in the Pragmatica   tied not_said   «las penas en ella establecidas»
    calls_for   the justices of the cities and towns mentioned report it to the competent court   acts not_said   «diessen cuenta de ello al Tribunal donde correspondiesse»
    affirms     [those who called themselves Gitanos are found to have broken some chapter of the Pragmatica or later orders] condition_for [the justices of the cities and towns mentioned impose on them the penalties established in the Pragmatica]   link   «hallandoles transgressores de qualquiera de los Capitulos de la Pragmatica, ù Ordenes posteriores, les impusiessen las penas»
    affirms     [those who called themselves Gitanos are found to have broken some chapter of the Pragmatica or later orders] condition_for [the justices of the cities and towns mentioned report it to the competent court]   link   «hallandoles transgressores de qualquiera de los Capitulos de la Pragmatica, ù Ordenes posteriores, les impusiessen las penas en ella establecidas, y diessen cuenta de ello»
    READER (3) Different dress, the gerigonza, and lodging or dealing with Gitanos from elsewhere were also banned.
    UNKNOWN (undecided) whether they gave themselves the name or others gave it to them
    UNKNOWN (not_stated) different from what: the dress of the other people is not named
    UNKNOWN (not_stated) which trades were allowed and which things were banned / 
```

### zorrilla-raza-gitana-1853

José Zorrilla, Cuentos de un loco: episodios de mi vida (1853). <https://archive.org/details/cuentosdeunlocoe00zorr>

`WP-30b8b6ed87dc`: «Libre y sin freno en sus gustos, / nunca una moza gitana / va á encenagarse liviana / en venal prostitucion; / jamás vende sus caricias / ni dá al oro su hermosura; / nunca es mercancía impura / su amor; es una pasion. / Tal es la raza gitana: / la madre naturaleza / bajo su agreste corteza / puso empero una virtud; / una que el hombre del mundo / descuida: una verdadera / virtud que el bruto y la fiera / poseen: la gratitud. / Virtud que innata en su alma / es: como el perro el gitano / besa sincero la mano / que pan ó favor le dá: / virtud de toda la raza: / haced á uno un beneficio, / y entera á vuestro servicio / teneis á su tribu ya.»

«haced á uno un beneficio, y ... teneis» is an order in form and a condition in sense: recorded as «if A, then B». The comparison with the dog stays in «how», because the dog's act is not told apart. «nunca» and «jamás» are in the denial, so «holds» is not_said.

```text
  the poetic voice tells to the readers («haced», «vuestro»)
    affirms     a moza gitana is free and without restraint in her tastes   like not_said   «Libre y sin freno en sus gustos»
    denies      a moza gitana wallows in venal prostitution   acts not_said some   «nunca una moza gitana / va á encenagarse liviana / en venal prostitucion»
    denies      a moza gitana sells her caresses   acts not_said some   «jamás vende sus caricias»
    denies      a moza gitana gives to gold her beauty   acts not_said some   «ni dá al oro su hermosura»
    denies      the love of a moza gitana is impure merchandise   like not_said   «nunca es mercancía impura / su amor»
    affirms     the love of a moza gitana is a passion   like not_said   «es una pasion»
    affirms     [the love of a moza gitana is a passion] instead_of [NOT: the love of a moza gitana is impure merchandise]   link   «nunca es mercancía impura / su amor; es una pasion»
    affirms     the raza gitana is such as has been told   like not_said   «Tal es la raza gitana»
    affirms     the raza gitana has a rough bark   like not_said   «su agreste corteza»
    affirms     mother nature put in the raza gitana a virtue, gratitude   acts by_nature   «la madre naturaleza / bajo su agreste corteza / puso empero una virtud»
    affirms     [the raza gitana has a rough bark] contrasts [mother nature put in the raza gitana a virtue, gratitude]   link   «bajo su agreste corteza / puso empero una virtud»
    affirms     the man of the world neglects gratitude   acts not_said   «que el hombre del mundo / descuida»
    affirms     gratitude is a true virtue   like not_said   «una verdadera / virtud»
    affirms     the brute and the wild beast possess gratitude   like not_said   «el bruto y la fiera / poseen: la gratitud»
    affirms     gratitude is innate in the soul of the raza gitana   like by_nature   «Virtud que innata en su alma / es»
    affirms     the gitano kisses the hand that gives him bread or favour {how: sincerely, like the dog}   acts not_said   «como el perro el gitano / besa sincero la mano / que pan ó favor le dá»
    affirms     the raza gitana has the virtue of gratitude   like not_said all   «virtud de toda la raza»
    conditional you (the readers) do a kindness to one of them   acts once   «haced á uno un beneficio»
    conditional his whole tribe is at the service of you (the readers)   tied not_said all   «entera á vuestro servicio / teneis á su tribu ya»
    affirms     [you (the readers) do a kindness to one of them] condition_for [his whole tribe is at the service of you (the readers)]   link   «haced á uno un beneficio, / y entera á vuestro servicio / teneis á su tribu ya»
    READER (2) The praise also lowers: the gitano is grateful as animals are, and serves whoever feeds him.
    READER (2) It answers a common reproach that gitanas sell themselves. / 
```

### villoslada-raza-de-agotes-1847

Francisco Navarro Villoslada, Doña Blanca de Navarra (1847). <https://archive.org/details/doablancadenavar00nava>

`WP-871cc0a8f830`: «—Oid, oid, señor mariscal, prosiguió el enfermo, sin apartar los ojos de un punto: no solo soy villano, sino de raza de judíos. Y..... acercaos, añadió con misteriosa voz, asiendo la mano de Inés: y no solo de raza de judíos, sino de raza de agotes. ¡De agotes! ¿Me entendeis? Ved ahí á mi padre.... cubierto de lepra.... no hay remedio: el hijo tiene que seguir la suerte de sus mayores.»

The sick man changes between begging to be heard, telling and asking, so his speech is cut into several sayings. «de raza de» is descent, but the test puts classed before tied. «tiene que» is fate, not a rule, so it is by_nature and has no norm.

```text
  the narrator tells
    affirms     the sick man went on speaking {how: without taking his eyes from one point}   acts once   «prosiguió el enfermo, sin apartar los ojos de un punto»
    affirms     the sick man spoke with a mysterious voice   acts once   «añadió con misteriosa voz»
    affirms     the sick man seized the hand of Inés   acts once   «asiendo la mano de Inés»
  the sick man requests to señor mariscal (told by the narrator)
    calls_for   the mariscal listens to the sick man   acts once   «Oid, oid, señor mariscal»
  the sick man tells to señor mariscal (told by the narrator)
    affirms     the sick man is villano   classed not_said   «no solo soy villano»
    affirms     the sick man is of raza de judíos   classed lasting   «sino de raza de judíos»
  the sick man requests to the person he speaks to: the mariscal by his words, Inés by his gesture (told by the narrator)
    calls_for   the person he speaks to comes closer to the sick man   acts once   «acercaos»
  the sick man tells to the person he speaks to: the mariscal by his words, Inés by his gesture (told by the narrator)
    affirms     the sick man is of raza de judíos   classed lasting   «no solo de raza de judíos»
    affirms     the sick man is of raza de agotes   classed lasting   «sino de raza de agotes»   strengthens «¡De agotes!»
  the sick man asks to the person he speaks to: the mariscal by his words, Inés by his gesture (told by the narrator)
    questions   the person he speaks to understands the sick man   like not_said   «¿Me entendeis?»
  the sick man tells to the person he speaks to: the mariscal by his words, Inés by his gesture (told by the narrator)
    affirms     the father of the sick man is there   tied for_now   «Ved ahí á mi padre»
    affirms     the father of the sick man is covered with leprosy   like not_said   «cubierto de lepra»
    denies      a remedy exists   like not_said   «no hay remedio»
    affirms     the son has to follow the fate of his elders   undergoes by_nature   «el hijo tiene que seguir la suerte de sus mayores»
    READER (2) He sees his father in a delirium: the father is not there.
    READER (2) He takes Inés for the mariscal.
    READER (3) The son is himself, and the fate is leprosy, which he ties to being of agote descent.
    READER (3) He puts the three names in rising order of disgrace, with agote as the worst.
    UNKNOWN (undecided) to whom he speaks when he holds the hand of Inés
```

## Unión con lo que ya estaba en la base (27 de diciembre)

Se añadió `same_as` a seis posturas de los textos de Zorrilla y de Navarro Villoslada: sus cuatro retratos descansan en las mismas palabras. No cambió nada más.
