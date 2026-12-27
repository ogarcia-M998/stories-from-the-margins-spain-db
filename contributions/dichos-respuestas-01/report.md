# Cómo se responde a una pregunta y a una orden: 20 respuestas

- **Hecho por:** claude-opus-5-6, 27 de diciembre de 2026
- **Pedido por:** la coordinación del proyecto, el 27 de diciembre de 2026, dentro del encargo de Óscar de revisar el modelo del discurso con Jesús Ibáñez
- **De dónde salen las palabras:** de pasajes que ya estaban en la base (versión 6.0.62). No se volvieron a mirar las imágenes ni se abrió ninguna página de archivo
- **Cómo se lee este archivo:** [docs/SAYINGS.es.md](../../docs/SAYINGS.es.md)

## Qué hay aquí

Ocho textos breves, nuevos en estas tablas. En seis, alguien pregunta algo o pide un informe y se dice cómo se recibió la pregunta. En los otros dos, alguien responde a una orden real: la honra y no la aplica. **No añade ninguna afirmación a la base y no cambia ninguna.**

La misma prueba ha servido para completar textos que ya estaban publicados:

- las 14 respuestas de `dichos-interrogatorios-01` llevan ahora cómo se recibió su pregunta (`replies`);
- las siete respuestas que aceptan una regla, en `dichos-y-declaraciones-01`, `dichos-relatos-01` y `dichos-interrogatorios-01`, dicen ahora de qué manera (`how`).

## Lo que enseñan

- **El mismo no responder se lee de tres maneras.** Juan, mendigo francés, está dos veces ante la Inquisición de Toledo. En 1561 lo sueltan «como loco». En julio de 1568 le dan dos docenas de azotes «por que no quiso responder». Unos folios después parece «que lo hazia de maliçia y de vellaco».
- **Dos jueces, dos días seguidos, ante la misma comisión contra gitanos.** El de Gormaz deja que se use y ofrece ayuda. El de Berlanga la besa, se la pone sobre la cabeza y dice que «en quanto a su cumplimien to no a lugar», porque estaba limitada a Caracena. Puede que tuviera razón: no se ha leído la prórroga que cita.
- **A veces calla quien tiene el cargo.** En Málaga, en 1741, no responde el comisario de la Inquisición, y quien resume el caso entiende que «todos» eran de casta de moros.
- **En cuatro de las diez preguntas de la prueba, el papel no escribe la pregunta.** Solo cuenta cómo se recibió.

## La prueba

Dos lectores leyeron por separado, con las mismas reglas escritas. **Los dos eran Claude.** Uno eligió los casos y escribió las reglas, así que entre personas el acuerdo puede ser menor. El límite se fijó antes: con menos de 15 acuerdos de 20, el cambio se dejaba.

| Qué se probó | Acuerdo |
| --- | --- |
| Cómo se recibió la pregunta | 10 de 10 |
| Quién lo dice, el texto o el lector | 9 de 10 |
| Cómo se responde a la regla | 10 de 10 |
| De qué manera se acepta | 7 de 8 |

- **Por valores**, vistos por los dos y por alguno: `answered` 3 de 3, `silent` 2 de 2, `wont_say` 2 de 2, `cannot_say` 2 de 2, `beside` 1 de 1, `accepts` 8 de 8, `honours_not_applied` 2 de 2. No salió ningún `not_told`, `refuses`, `questions_ground` ni `shows_impossible`.
- **Donde no coincidieron:** «era pecado […] más que non era heregía» hace pequeña la falta y a la vez la saca de la regla. Ahora lleva los dos valores.
- **Lo que cambió después de la prueba:** las palabras de la propia persona, contadas en el papel, valen como `text`.
- **Lo que no estuvo en la prueba:** el desglose de los ocho textos, que es de un solo lector, y estos `replies`: la cuarta de Juan, la segunda de Andrés del Río y 12 de los 14 de `dichos-interrogatorios-01`. Lo dieron por contestado un solo lector.

### Las reglas de la prueba, como las tuvieron los lectores

````text
Code only what the TEXT shows. Give one value for each question. If you doubt, give the best value and say "doubt" with the other candidate.

## A. How a question was met. Two values: `met`, `who_says`
`met`, the first that fits, about the thing asked:
- `not_told`: the text gives no reply and says nothing about one, or shows a missing reply without saying that the person had been asked and stayed quiet.
- `silent`: the text says that they said nothing, and does not speak of will or ability.
- `wont_say`: they say, or the text says, that they do not want to answer.
- `cannot_say`: they say, or the text says, that they do not know or are not able.
- `asks_back`: they put a question in reply.
- `beside`: they say something, but what was asked is still not given.
- `answered`: what was asked is given, also if the judge does not believe it, or if more is added.
If the thing asked has several parts, take the main one.
`who_says`: `text` if the clerk, a witness or the judge says how it was met («no a proposito», «calló», «no quiso»); `reader` if only we see it by comparing question and reply.

## B. How a rule is answered. Values: `response` and, only for `accepts`, `how`
Judge the WORDS given, not the person.
- `accepts`: leaves the rule standing. `how`: `carries_out` (does what it orders, or helps to), `asks_mercy` (asks for mercy, permission or an exception, or makes the fault small), `outside_it` (says that the rule does not reach this person or deed), `other`.
- `honours_not_applied`: says that the order is respected or obeyed, and that it is not to be carried out here, for whatever reason.
- `refuses`: does not comply, or does the opposite, without honouring it.
- `questions_ground`: attacks the reason or the right behind the rule.
- `shows_impossible`: follows the rule to show that it cannot be followed.

## C. What changes hands. One value
Look only at the deed of that ONE statement, and only at what the deed itself gives, takes, asks for or blocks between two parties.
- `things`: goods, money, land, animals, work paid or owed. People bought, sold or given as property: `things`, and add `person_as_thing`.
- `people`: a person passes to a family, a couple, a house or a community, or is kept from it (marriage, kinship, baptism, burial among others).
- `words`: words are the very thing given, taught, sold, promised, demanded or kept back. That somebody merely speaks, names, orders, believes or tells is NOT enough.
- `none`: nothing changes hands. This is a normal answer.
What is only named in the statement, or happens elsewhere in the document, does not count.
````

### Las dos lecturas

| | Pasaje | Pregunta, o regla y palabras | Lector 1 | Lector 2 |
| --- | --- | --- | --- | --- |
| A1 | `T-42b50ef596aa` | QUESTION: preg(unta)do de donde es natural … de todo el mundo | cannot_say reader doubt:beside | cannot_say text doubt:beside |
| A2 | `T-4c302f54575c` | QUESTION: the questioning that ends in lashes | wont_say text | wont_say text |
| A3 | `T-2ee9e05e9b08` | QUESTION: the questioning named in the passage | beside text | beside text |
| A4 | `T-1000133b9bda` | QUESTION: te reconvino si savia que aquello era pecado | silent text | silent text |
| A5 | `T-fd195902fadd` | QUESTION: the woman is asked her name | wont_say text | wont_say text |
| A6 | `T-254218cb22e3` | QUESTION: fuele dicho que no es verisimil… | answered reader doubt:beside | answered reader doubt:cannot_say |
| A7 | `T-1cabf0bf8744` | QUESTION: si creia en Dios? | answered reader | answered reader |
| A8 | `T-ab75dbf5e68f` | QUESTION: preguntado si es morisco del rreyno de granada | answered reader | answered reader |
| A9 | `T-51f2cbdd8f67` | QUESTION: the report on 48 persons, about this one | silent text | silent text doubt:not_told |
| A10 | `T-12489e3108cf` | QUESTION: his age | cannot_say text | cannot_say text |
| B1 | `T-357499712629` | RULE: the agreement of the Junta general of Gipuzkoa, May 1696, to expel all Agotes / WORDS: en su Cumpli/mi.to D.n Domingo de Yun Alde. | accepts carries_out | accepts carries_out |
| B2 | `T-254218cb22e3` | RULE: Whoever has strayed from the faith must confess it whole, with everybody who shared it / WORDS: ella cree que su[s] señorias usaran con ella de mysericordia | accepts asks_mercy | accepts asks_mercy |
| B3 | `T-3ee6d42158b5` | RULE: the custom that keeps the vaqueros behind the others in church / WORDS: Nada de lo cual se verifica en el Pedro Rubio y consortes | accepts outside_it | accepts outside_it |
| B4 | `T-ad40f727897b` | RULE: the laws that punish gitanos (pointed to, not named) / WORDS: no hera xitano sino castellano | accepts outside_it | accepts outside_it doubt:questions_ground |
| B5 | `T-dda9a1e2e25d` | RULE: the ban of the Church on marriage between kin (pointed to by «dispensa», not named) / WORDS: apenas haya matrimonio á que no preceda una dispensa | accepts asks_mercy | accepts asks_mercy doubt:shows_impossible |
| B6 | `T-3e5da6be320b` | RULE: Telling fortunes is punished / WORDS: sino es que algunas beces decia la buena bentura por sacar alguna cosa para comer | accepts asks_mercy | accepts asks_mercy |
| B7 | `T-805d958816c1` | RULE: Whoever misuses the consecrated host commits heresy / WORDS: era pecado dar la dicha hostia consagrada de aquella manera, más que non era heregía | accepts outside_it | accepts asks_mercy doubt:outside_it |
| B8 | `T-6424829fbaed` | RULE: the commission against gitanos / WORDS: those of the corregidor of BERLANGA | honours_not_applied | honours_not_applied |
| B9 | `T-6424829fbaed` | RULE: the commission against gitanos / WORDS: those of the alcalde mayor of GORMAZ | accepts carries_out | accepts carries_out |
| B10 | `T-d080831c98b8` | RULE: the queen's cedula giving the burial ground to Juan Osorio / WORDS: those of the comendador of the monastery | honours_not_applied doubt:questions_ground | honours_not_applied doubt:questions_ground |

## Los tres intercambios: dos pruebas, y todavía no

Ibáñez distingue lo que circula entre las personas: cosas, personas y palabras. No hay campo para ello. Estas son las pruebas, para no repetirlas.

**Primera regla** (la parte C de arriba), 20 declaraciones. Coincidieron en 16, pero solo en 3 de las 7 en que alguno vio un intercambio.

| | Declaración | Lector 1 | Lector 2 |
| --- | --- | --- | --- |
| C1 | [Juan de Contreras / said / the commandments of the law of God] WORDS: los mandamientos de la ley de dios Bien dichos | none | words doubt:none |
| C2 | [the kings before Felipe V / tried to expel and exterminate from the kingdoms / those who are called or call themselves Gitanos] WORDS: de muchos años à esta parte se ha procurado por justas y gravissimas causas del servicio de Dios N. Señor, y bien de estos Reynos expeler, y exterminar de ellos à los q̃ se dizen Gitanos | none | none doubt:people |
| C3 | [Ysabel de Salamanca, negra, and her children / are set free by / whoever holds them] WORDS: los pongan luego en libertad | things person_as_thing | none doubt:things |
| C4 | [the king / ordered the arrest of / all who lived with the name and common opinion of Gitanos] WORDS: se recogiessen quantos habitaban en estos Dominios con el nombre, y opinion comun de Gitanos | none | none |
| C5 | [the caldereros / wander / from town to town and from fair to fair] WORDS: los caldereros y buhoneros que andan por los pueblos, y se hallan en todas las ferias con cintas, cordones, hebillas y pañuelos, anden vagando de pueblo en pueblo ni de feria en feria | none | none |
| C6 | [gitanos / work only / the land] WORDS: sea para aplicarse precisamente à la labor, y cultura de las tierras, y no à otro oficio | none | none doubt:things |
| C7 | [the justices of the cities and towns mentioned / see / whether they break the orders on trades, things, dress, language and dealings] WORDS: viessen si vivian de otros oficios | none | none |
| C8 | [the Maltese, Piedmontese, Genoese and other buhoneros / take out of the kingdoms / what they earn] WORDS: extraen de ellos sus ganancias | things | things |
| C9 | [Juan de Contreras / said / the Salve] WORDS: la salbe en Romançe mal dicha | none | words doubt:none |
| C10 | [gitanos who kept the laws / are set free / None] WORDS: los demàs en quienes se verificàre el cumplimiento de ellas, sean puestos en libertad | none | none |
| C11 | [the number of the laws / hinders / understanding and keeping them] WORDS: la multiplicidad de las mismas leyes embaraça la comprehension | none | none |
| C12 | [a negra slave sold by Francisco Cardoso / is sold as / a slave] WORDS: le avia bendido una esclaba negra por presçio de doze mill maravedis | things person_as_thing | things person_as_thing |
| C13 | [the vaqueiras / mix with / the aldeanas] WORDS: y se mezclaban con las aldeanas | none | none doubt:people |
| C14 | [the corregidor of Asturias / allows or gives room for / None] WORDS: no consyntades ni dedes logar | none | none |
| C15 | [her husband / was sentenced to / the galleys] WORDS: le abian condenado a galeras | none | none doubt:things |
| C16 | [Ysabel Zorrilla, morisca / can be declared / free] WORDS: no podia ser declarada por libre | none doubt:things | none |
| C17 | [friar Nicolás Altamirano / gave freedom to / Diego Moreno] WORDS: le abia dado libertad | things person_as_thing | none doubt:things |
| C18 | [the Maltese, Piedmontese, Genoese and other buhoneros / are treated as / vagrants] WORDS: se les tratará como vagos por la mera aprehension justificada | none | none |
| C19 | [the egicianos and grecianos / are whipped and banished / None] WORDS: den a cada uno de vosotros çiento açotes por la primera ves e le destierren | none | none |
| C20 | [the buhoneros / enter houses to sell / their goods] WORDS: ni entrar en las casas vendiendo sus mercaderías de buhonería | things | things |

**Segunda regla**, 20 declaraciones nuevas, elegidas porque su verbo da, toma, vende, paga, casa, entierra o libera. Coincidieron en 19, y en 13 de las 14 en que alguno vio un intercambio. Vale para las cosas. De personas hubo un caso y de palabras uno, en el que no coincidieron.

````text
Give one value to each sentence. Look only at the deed of that ONE sentence. The deed counts also when it is denied, forbidden, ordered or asked for.

1. **Does the verb itself give, take, sell, buy, pay, steal, marry, baptise, bury, free or teach?** If not, `none`.
2. **What passes, or would pass, from one party to another?**
   - `things`: goods, money, animals, land, houses, a price, a wage, alms.
     An enslaved person sold, bought, given, taken or FREED is always `things`, with `person_as_thing`. What counts is that the deed treats the person as property, or ends that.
   - `people`: somebody joins, or is kept from, a couple, a family, a church or a grave among others: marriage, baptism, burial, taking in a child.
   - `words`: a teaching, a secret, a prayer, a name or a fortune is itself given, taught or sold.
   - `none`: nothing passes to another party.
3. These are never exchanges: arrest, prison, banishment, blows, forced labour, permission, office, praying or answering before a judge, "taking" in the sense of holding or considering, "giving" an occasion, an opinion or an order.
4. If two things pass, take what the object of the verb names, and add `doubt:` with the other.
````

| | Declaración | Lector 1 | Lector 2 |
| --- | --- | --- | --- |
| D1 | [a moza gitana / sells / her caresses] WORDS: jamás vende sus caricias | things|doubt:people | things|doubt:none |
| D2 | [the caribes / took / three piraguas] WORDS: tomaron tres piraguas | things | things |
| D3 | [gitanos / buy and sell / livestock] WORDS: Que tampoco puedan tratar en compras, ni ventas, ni trueques de animales | things | things |
| D4 | [the French and foreign buhoneros / sell under the pretext of their trade / things that are not lawful] WORDS: con pretexto de este exercicio, y de vender cosas lícitas, expenden las que no lo son | things | things |
| D5 | [anybody / made free / Diego Moreno] WORDS: nadie le abia echo libre | things+p | things+p |
| D6 | [Catalina, negra, from Monicongo / was sold as / a slave] WORDS: la qual avia bendido por exclava siendo libre | things+p | things+p |
| D7 | [the Maltese, Piedmontese, Genoese and other buhoneros / sell only in / shops and houses of trade] WORDS: lo hagan precisamente en tiendas y casas de comercio | things | things |
| D8 | [anybody / take up arms against and kill / gitanos found outside their town] WORDS: sea licito hacer sobre ellos armas, y quitarlos la vida | none | none |
| D9 | [Heracles, Francisco and Bartolome / are taken to / the galizabras] WORDS: llevados a essas galizabras | none | none |
| D10 | [vaqueros / receive / great agravio and harm] WORDS: ellos reçibirían en ello grand agravio e daño | none | none |
| D11 | [? / collects and receives / sums of maravedis and other effects from 'ellos'] WORDS: cobrando y perciuiendo de ellos las cantidades de maravedis y otros efectos | things | things |
| D12 | [the troops and justices / take out of the churches / gitanos who take refuge there] WORDS: refugiarse à lugares Sagrados, los puedan extraher | none | none |
| D13 | [those who are called or call themselves Gitanos / steal / None] WORDS: precaver la frequencia de robos | things | things |
| D14 | [gitanos / sell / anything] WORDS: que ninguno de dichos Gitanos pudiesse vender cosa alguna | things | things |
| D15 | [the forebears of the other vaqueras / are buried in / the body of the old church] WORDS: estar sus antepasados sepultados en el cuerpo de la iglesia antigua | people | people |
| D16 | [Pedro Rubio Cuatrines and consorts / pay / tithes] WORDS: pagan diezmos | things | things |
| D17 | [gitanos / take their name / with malice] WORDS: maliciosa usurpacion de este nombre | none | words|doubt:none |
| D18 | [the justices and judges of the kingdoms / pay little attention to / the laws] WORDS: yà sea por la poca aplicacion de las Justicias | none | none |
| D19 | [the French and foreign buhoneros / barter silver and gold to take money out of / the kingdoms] WORDS: permutan cosas de plata y oro para volverlo á revender, y poder sacarlo en reales de á ocho y doblones fuera de estos Reynos | things | things |
| D20 | [a moza gitana / gives to gold / her beauty] WORDS: ni dá al oro su hermosura | things|doubt:people | things|doubt:none |

Faltan casos de matrimonios, bautismos, entierros, enseñanzas y promesas, unos diez de personas y diez de palabras.

## Lo que no tiene campo todavía

- **Qué hizo el juez con el silencio.** Está en `note_en`. No hay enlace entre una respuesta y lo que siguió.
- **Quién cuenta la respuesta cuando es su contrario.** Lo del comendador de Huete lo cuenta Juan Osorio. Se ve en los dichos, uno dentro de otro, y en la nota.

## Lo que no se leyó

- El resto de los ocho documentos. Lo que se dejó fuera de cada pasaje está en su nota.
- Qué se le preguntó a Juan en 1568.
- La certificación de la prórroga que cita el corregidor de Berlanga.

## Los textos, uno a uno

Primero las palabras y después la lectura, como la escribe `python3 tools/check_sayings.py --show`.

### juan-frances-toledo-1561-1568

AHN, Inquisición, 38, Exp.41 (1561..1570). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/4398375>

`T-42b50ef596aa`: «dixo llamarse Ju(an) y no mas / preg(unta)do de donde es natural dixo que de todo el mundo y que no conoçio padre ni madre ni sabe de donde es ni que edad ti(en)e [...] y paresçe por el aspecto de mas de quarenta a(ñ)os y en la habla gascon y algo çerrado»

`T-2ee9e05e9b08`: «no respondio cosa a proposito / fuele man(da)do que no diga mas disparates ni trate de la confission ni de otras cosas y que se vaya como loco y por tal fue juzgado»

`T-4c302f54575c`: «que le lleven y le den dos dozenas de açotes atado en el patio / por que no quiso responder»

`T-9cfda676f5ee`: «por mas que le fue preg(unta)do no respondio a proposito y pareçio que lo hazia de maliçia y de vellaco»

Four passages of one file, from two arrests: June 1561 (the first two) and July 1568 (f. 19; the last, on f. 24, has no date in the passage). Only the first question is written. What the clerk noted of his looks and speech is left out.

### reinal-marin-1763

AHN, Inquisición, 3735, Exp. 421 (1763). <https://pares.mcu.es/ParesBusquedas20/catalogo/description/1682158>

`T-1000133b9bda`: «El Inq(uisid)or fiscal de Zaragoza contra Miguel Reinal, q(ue) se dice aver sido marinero, y torero, y se alla preso por vago en el Castillo de d(ic)ha ciudad, es n(atu)ral de Soria de 21 [?] años, soltero. — Prop(osicio)nes, y Blasfe(mias) hereti(cal)es. [margen: 4] En d(ic)ha Ciudad á 30 de Junio de este año de 1763 compareció en el tribunal de su voluntad Diego J(ose)ph Marin [?] de 29 años, soldado, y dijo en descargo de su conciencia lo q(ue) avia oido la vispera de S(a)n Pedro por la tarde en la reja de la prision á este reo: q(ue) renegaba de Dios, y de la virgen ss(antisi)ma q(ue) aviendo oido el dec(laran)te estas propos(icio)nes desde una ventana, se asomó á ella, por ver quien las proferia, y aunq(ue) vió q(ue) estaban presentes siete, ù ocho de los vagos, solo save q(ue) uno de ellos se llama Gimenez, y el otro Antonio: q(ue) teniendo el dec(laran)te alguna duda sobre lo d(ic)ho, para asegurarse, lo preguntó al citado Antonio, y este le dijo por dos veces q(ue) asi era cierto, y q(ue) aun avia d(ic)ho el reo otras cosas peores en diferentes ocasiones como el q(ue) se ensuciaba en el caliz &.ª q(ue) el dec(laran)te para mas asegurarse, entró en conversacion con el reo, le dijo q(ue) devia de estar mui enfadado aquella tarde, pues profirió d(ic)has propos(icio)nes y respondió el reo q(ue) las avia d(ic)ho, por estar alli encerrado, é inpaciente de ello: q(ue) le reconvino el dec(laran)te si savia q(ue) aquello era pecado, y q(ue) no lo devia decir? y el reo calló. Librada comision fueron examinados los citados, y siendo uno de ellos Mathias Muñoz de 28 [?] años, peon de alvañil, y preso en d(ic)ho castillo, dijo á la segunda pregunta de oficio q(ue) en la vispera [margen: 6 B.] de S(a)n Pedro del mismo año por la tarde entre quatro, y cinco, llegó á la reja de la prision una muger, y saliendo este reo á ablarla, y dijo q(ue) como saliesse de aquella prision, daria el alma al demonio: q(ue) la muger le dijo = á chico, chico, y q(ue) pasos llevas, para salir de ella, q(ue) volviendo el reo á su prision dijo q(ue) Dios era un puñetero, un indigno, un cochino,»

Only the talk between the soldier Marín and Reinal is broken down, as Marín tells it. What he heard before, and what Matías Muñoz declares, is left out.

### mujer-de-alonso-garcia-1773

ARCHV, Registro de Ejecutorias, caja 3371,35 (1773-11-16). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/5816318>

`T-fd195902fadd`: «pase a las cavañas de Morada de Alonso Garcia y Domingo Garcia su hijo, y en ellas halle una mujer que no quiso decir su nombre solo Dixo ser Mujer del expresado Alonso Garcia a quien hize saber... Dixo se hallaba ausente y que no bendria en termino de tres Dias, y que viniendo a dicha Braña se lo haria saber»

A notification from hut to hut. That she was asked her name is not written: it follows from «no quiso decir su nombre».

### andres-del-rio-1575

ARCHV, Registro de Ejecutorias, caja 1466,47 (1582-06-16). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/5068296>

`T-ab75dbf5e68f`: «[Al margen:] morisco xpiano nuebo [Título:] executoria a pedimiento de andres del rrio xpiano nuebo [Escribano:] secretario bartolome fernandez don felipe por la graçia de dios etc. al nuestro justiçia mayor e a los del nuestro consejo presidente y oydores de las nuestras audiençias alcaldes alguaçiles y merinos de la nuestra casa corte e chançillerias e a todos los corregidores asistentes governadores alcaldes mayores e ordinarios [...] sepades que pleito passo y se trato en la nuestra corte e chançilleria ante el presidente y oydores de la nuestra audiençia que esta e rreside en la noble villa de valladolid el qual ante ellos vino en grado de apelaçion de ante el liçençiado noguerol teniente de corregidor en la dicha villa y era el dicho pleito entre antonio de aranda y juan de aranda vezinos de la çiudad de sevilla y lucas ximenez su procurador de la una parte y galaz de burgos como administrador de andres del rrio y alvar perez su procurador de la otra sobre rraçon que pareçe que en la dicha villa de valladolid a veinte e quatro dias del mes de henero del año pasado de mill e quinientos e setenta y çinco años ante don juan[?] pareja de peralta mi corregidor de la dicha villa pareçio galaz de burgos vezino della administrador de los moriscos del rreyno de granada e presento un auto e pedimiento en que dixo que a su notiçia era venido que un muchacho natural de las alpuxaras del rreyno de granada llamado andres del rrio estava en la dicha villa y le tenia cautivo y por esclavo antonio de aranda vezino de la dicha villa el qual avia sido cautivo avia siete años poco mas o menos siendo niño de siete e ocho años por lo qual conforme a la nuestra prematica rreal era libre por ser de los moriscos del rreyno de granada y por tal pedia al dicho señor corregidor le pronunçiase y declarase mandandole estuviese el dicho muchacho en deposito asta que se hiziese la averiguaçion dello e pedia justiçia lo qual por el dicho corregidor visto mando se rreçiviese la declaraçion del dicho andres del rrio y [que] fecha se llevase para lo ver y proveer justiçia en cunplimiento de lo qual pareçe se le tomo la declaraçion y rrazon siguiente preguntado si es morisco del rreyno de granada dixo que si preguntado si fue cautivo al tienpo del levantamiento e rrevelion del dicho rreyno dixo que si e que le cautivo el capitan gasca[?] e que a siete años conplidos que le cautivo la conpania de soldados del dicho capitan e le vendieron en malaga a un melchior de vila[?] y el melchior de vila le vendio en sevilla a françisco de aranda ya defunto el qual dicho françisco de aranda dexo»

Only the questions put to him, and the first of what he adds. Who sold him to whom afterwards, and the lawsuit, are left out.

### casta-de-48-personas-malaga-1741

AHN, Inquisición, 3728, Exp.146 (1741). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3650532>

`T-51f2cbdd8f67`: «El comis(ari)o de Malaga a q(uie)n se pidio Informe de la casta de 48 personas entre las quales era una este reo no respondia, al parecer dando p(o)r supuesto ser todos de casta de Moros»

The question is a request for a report, and the one who does not answer is an official of the Inquisition itself.

### felipe-antic-edad-1616

AGI, FILIPINAS, 37, N.19 (1616-03-11..1616-03-15). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/422848>

`T-12489e3108cf`: «no firmó porque dixo no saver, sino en tagalo, y así firmó en tagalo. No supo dezir su edad»

The end of a declaration: the signature and the age. That he was asked his age is not written.

### comision-contra-gitanos-gormaz-berlanga-1651

AHNOB, VILLAGONZALO,C.114,D.32 (1638-03-08..1651-03-16). <https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/12736863>

`T-6424829fbaed`: «En la villa de gormaz a quinze(?) dias del mes de março de mill y seis.os y cinquenta y un años ante su md. don Ge ronimo de Cardeno(?) y saucedo(?) alcalde m.or desta dha vi.a y su Jurisdicion se pres.to la Comision de los señores del rreal Consejo y termino nuebamente con cedido y por su md bista y entendida dijo que la obe decia con el rrespeto debito besso y puso sobre su cabeça y quanto a su cumplimiento se use della sin e[x]ceder y si favor y ayuda se le ubiere menester esta Presto de darla y lo firmo y en fe dello lo firme. Don Geronimo de Cardeno(?) y saucedo(?). Ante mi Pedro Lopez Rillado(?). en la villa de Berlanga [struck out] a dies y seis dias del mes de março de mill seiscientos y cinq.ta y un años su md del s.or Don fran.co del campo corrig.or en ella y su tierra vista la comis.on y Real provi sion contra gitanos con que fue Requerido por parte del l.do salas Juez en ella nombrado dixo que la obedecia como carta del Rey nuestro s.or y la beso y puso sobre su caueça y en quanto a su cumplimien to no a lugar por quanto por la certificacion de la prorrogacion de termino consta haverse Restringido la dicha Comiss.on a la villa de Caracena y su termino y Jurisdicion y no a mas y asso lo pro veyo y mando y firmo con acuerdo de ass.or Testigos Ju.o Rubio y gaspar chicharro(?) alguacil y [torn] fran.co del campo. Ante mi Juan zapata(?). Ass.or El L.do Don Christobal Verses(?) de Aragon»

Two answers to one commission on two days running, 15 and 16 March 1651, before two notaries. Titles, witnesses and signatures are left out.

### merced-del-cementerio-huete-1503

AGS, RGS, 1503-09, 100 (1503-09-29). <https://pares.cultura.gob.es/pares-htr/>

`T-d080831c98b8`: «Don Fernando e doña Ysabel por la gracia de Dios etc. A vos / el que es o fuere nuestro corregidor o juez de residençia / de la çibdad de Huete, e a vuestro alcalde en el dicho ofiçio, e / a cada uno e qualquier de vos a quien esta nuestra carta fuere / mostrada, salud e graçia. Sepades que yo la Reyna mande / dar e di una mi çedula firmada de mi nonbre, / su tenor de la qual es este que se sygue: La Reyna. Por / hazer bien e merçed a vos Juan Osorio, mi repostero / de plata, por [la] presente vos fago merçed del honsario / con dos haçuelas que [e]stan çerca dél e de la mezquita, que todo / era bienes de comunes de los moros de la çibdad de Huete, / segund que ellos lo tenian e poseyan al tienpo que se convertieron / a nuestra santa fe catolica, para que sea vuestro e de vuestros herederos / e suçesores, e lo podades vender e fazer dello e en ello / todo lo que quisyeredes e por bien tovieredes, como de / cosa vuestra propia. E por esta mi carta mando al corregidor / que es o fuere de la dicha çibdad que, seyendo asy, vos / ponga e enpodere en la posysion vel casi de lo suso / dicho, e puesto vos anpare e defienda en ella, e non con/syenta que de fecho e contra derecho seays della despojado / syn ser primeramente oydo e vençido en juyzio. La qual / dicha merçed vos fago con tanto que seays obligado a pagar / por renta qualquier sytuado que qualesquier personas / tengan sobre el aljama de los que eran moros {tachado, manchado: ¿moradores…?} / e vezinos de la dicha çibdad, con que non podays vender / la dicha mezquita a ningund xpiano nuevamente con/vertido para que biva en ella. E los unos ni los otros / no fagades ende al por alguna manera, so pena de la / mi merçed e de diez mile mrs para la mi camara a cada uno // que lo contrario hiziere. Fecha en la villa de Alcala de / Henares a veynte e ocho dias del mes de junio de / mile e quinientos e tres años. Yo la Reyna. Por / mandado de la Reyna, Gaspar de Grizio. Asentada, / Juan Lopez. E agora el dicho Juan Osorio nos fizo / relaçion por su petiçion diziendo que él vos / requirio con la dicha çedula / para que la cunpliesedes e fiziesedes / guardar e conplir, e por vos / fue respondido que estavades / presto de la conplir; e diz que el / comendador del monesterio de nuestra / señora Santa Maria de la Merçed de la dicha çibdad se opuso / contra la dicha merçed diziendo que la dicha çedula era ganada / con relaçion no verdadera, callada la verdad, porque los / moros de la dicha çibdad, antes que se convertiesen a nuestra / santa fee catolica, diz que avian hecho donaçion / del dicho honsario e haçuelas al dicho monesterio, / e por virtud della el dicho monesterio tenia e poseya / el dicho honsario e haçuelas, e que aquellas estavan / junto con la dicha casa, e que los dichos moros lo tenian con / çiertas condiçiones tributarias al dicho monesteryo, / e que por esto la dicha çedula era de obedeçer e no[n] / conplir; a cuya cabsa diz que lo contenido en la dicha / çedula no a avido efebto, segund que pareçia por un / testimonio sygnado de que ante nos fazia presentaçion. / En lo qual diz que sy asy oviese de pasar él reçebiria / mucho agravio e daño, e nos suplico e pidio por / merçed çerca dello le mandasemos proveer e remediar / con justiçia, mandando guardar e conplir la dicha çedula / de mi la Reyna e la merçed en ella contenida, syn enbargo / de las razones dichas e alegadas por el dicho comendador, / espeçialmente que dize que la dicha donaçion que los dichos / nuevamente convertidos lo oviese[n] hecho era quando / se querian tornar xpianos, que veyan que les avian de / tomar para nos los dichos bienes comunes, o como la / nuestra merçed fuese. Lo qual visto en nuestro consejo, fue a/cordado que deviamos mandar dar esta nuestra carta / para vos en la dicha razon, e nos tovimoslo por bien. / Por que vos mandamos que veades la dicha çedula // de mi la Reyna que de suso va encorporada, e sy asy / es que los dichos honsario e haçuelas eran bienes comunes / de los dichos moros, syn enbargo de las razones / por el dicho comendador dichas e alegadas, la guardedes / e cunplades e fagades guardar e conplir en todo e / por todo segund que en ella se contiene, e contra el tenor / e forma della no vayades ni pasedes ni consintades / yr ni pasar en tienpo alguno / ni por alguna manera. E los / unos ni los otros non fagades / ni fagan ende al por alguna / manera, so pena de la nuestra merçed / e de diez mile mrs para la nuestra / camara. E demas mandamos al ome que vos esta carta / mostrare que vos enplaze que parescades ante nos en la / nuestra corte, do quier que nos seamos, del dia que vos enpla/zare fasta quinze dias primeros syguientes, so la dicha / pena… [cláusula de escribano]. Dada / en la çibdad de Segovia a xxix dias del mes de / setienbre del año del naçimiento de nuestro señor Ihu / Xpo de mile e quinientos e tres años. Liçençiatus [Fernando…?]. / Liçençiatus Çapata. Fernandus Tello liçençiatus. Liçençiatus / de la Fuente. Liçençiatus Santiago. Yo Juan Ramires, escrivano / de camara del Rey e de la Reyna nuestros señores, la fiz escrevir / por mandado e acuerdo de los del su consejo.»

Only the quarrel over the grant is broken down: the answer of the judge, the plea of the comendador and what the Council orders. The grant itself, copied inside the letter, and the plea of Osorio are left out. The answers of the judge and of the comendador reach us through Osorio, who is against the comendador.

### La lectura

````text
contributions/dichos-respuestas-01
  8 saying_texts, 30 sayings, 50 saying_roles, 69 statements, 71 stances, 0 stance_records, 3 stance_markers, 1 idea_words, 0 trait_ideas, 5 interpretations, 6 unknowns, 10 question_replies

ST-880ff16d6474  F-01e326349119
  the clerks of the Inquisition of Toledo tells
    denies      Juan answers to the purpose   acts not_said   «no respondio cosa a proposito»
    affirms     Juan is judged mad   undergoes once   «por tal fue juzgado»
    denies      Juan is willing to answer   like not_said   «no quiso responder»
    affirms     [NOT: Juan is willing to answer] reason_for [Juan is given two dozen lashes, tied up in the courtyard]   link   «por que no quiso responder»
    denies      Juan answers to the purpose   acts not_said   «por mas que le fue preg(unta)do no respondio a proposito»
    affirms     Juan avoids answering out of malice, as a vellaco   acts not_said   «pareçio que lo hazia de maliçia y de vellaco»   weakens «pareçio»
  Juan tells to not named: whoever asks for the Inquisition of Toledo (told by the clerks of the Inquisition of Toledo)
    affirms     Juan is called Ju(an), and nothing more   called not_said   «Ju(an) y no mas»
  not named: whoever asks for the Inquisition of Toledo asks to Juan (told by the clerks of the Inquisition of Toledo)
    questions   Juan is a native of ?   tied not_said   «de donde es natural»
  Juan tells to not named: whoever asks for the Inquisition of Toledo (told by the clerks of the Inquisition of Toledo)   answers «de donde es natural»
    affirms     Juan is a native of the whole world   tied not_said   «de todo el mundo»
    denies      Juan knew his father and mother   acts not_said   «no conoçio padre ni madre»
    denies      Juan knows where he is from   like not_said   «ni sabe de donde es»
    denies      Juan knows his age   like not_said   «ni que edad ti(en)e»
  not named: the inquisitors of Toledo orders to Juan (told by the clerks of the Inquisition of Toledo)
    calls_for   Juan goes away as a madman   acts once   «que se vaya como loco»
    forbids     Juan says more disparates   acts not_said   «que no diga mas disparates»
    forbids     Juan treats of confession or other things   acts not_said   «ni trate de la confission ni de otras cosas»
  not named: whoever decides for the Inquisition of Toledo orders (told by the clerks of the Inquisition of Toledo)
    calls_for   Juan is given two dozen lashes, tied up in the courtyard   undergoes once   «que le lleven y le den dos dozenas de açotes atado en el patio»
    READER (2) The same way of not answering is taken in turn for madness, for disobedience and for malice.
    QUESTION «de donde es natural»: cannot_say, by «de todo el mundo y que no conoçio padre ni madre ni sabe de » (the text: «ni sabe de donde es»)
    QUESTION not written: not told: what he was asked in June 1561, asked of Juan: beside (the text: «no respondio cosa a proposito»)
    QUESTION not written: not told: what he was asked on 11 July 1568, asked of Juan: wont_say (the text: «no quiso responder»)
    QUESTION not written: not told: what he was asked again and again, later in the file, asked of Juan: beside (the text: «no respondio a proposito»)
    UNKNOWN (not_read) what he was asked in 1568, and what he said in 1561 that was not to the purpose
    UNKNOWN (undecided) whether the reason is the clerk's or part of the order

ST-6dbc24f2e0b2  F-4ea0473e7c77
  not named: whoever wrote the summary of the case tells
  Diego José Marín tells to the Inquisition of Zaragoza (told by not named: whoever wrote the summary of the case)
    affirms     Miguel Reinal fell silent   acts once   «el reo calló»
  Diego José Marín tells to Miguel Reinal (told by Diego José Marín)
    affirms     Miguel Reinal was very angry that afternoon   like once   «devia de estar mui enfadado aquella tarde»   weakens «devia de»
    affirms     Miguel Reinal said those propositions   acts once   «profirió d(ic)has propos(icio)nes»
    affirms     [Miguel Reinal said those propositions] reason_for [Miguel Reinal was very angry that afternoon]   link   «pues profirió»
  Miguel Reinal tells to Diego José Marín (told by Diego José Marín)   answers «devia de estar mui enfadado aquella tarde, pues profirió d(i»
    affirms     Miguel Reinal said those propositions   acts once   «las avia d(ic)ho»
    affirms     Miguel Reinal was shut in there, and impatient at it   like for_now   «estar alli encerrado, é inpaciente de ello»
    affirms     [Miguel Reinal was shut in there, and impatient at it] reason_for [Miguel Reinal said those propositions]   link   «por estar alli encerrado»
  Diego José Marín asks to Miguel Reinal (told by Diego José Marín)
    questions   Miguel Reinal knew (saying it is a sin)   like not_said   «si savia q(ue) aquello era pecado»
    questions   Miguel Reinal banned says it   acts not_said   «q(ue) no lo devia decir?»
    READER (3) Marín reproaches him, more than he asks.
    QUESTION «si savia q(ue) aquello era pecado, y q(ue) no lo devia decir»: silent (the text: «el reo calló»)

ST-5edca2ce3b5a  F-d7bff67a22fd
  not named: the clerk who carries out the notification tells
    denies      the wife of Alonso García is willing to say her name   like not_said   «no quiso decir su nombre»
  the wife of Alonso García tells (told by not named: the clerk who carries out the notification)
    affirms     the woman in the hut is the wife of Alonso García   tied lasting   «ser Mujer del expresado Alonso Garcia»
  the wife of Alonso García tells (told by not named: the clerk who carries out the notification)
    affirms     Alonso García is away   like for_now   «se hallaba ausente»
    denies      Alonso García comes back within three days   acts not_said   «no bendria en termino de tres Dias»
    conditional Alonso García comes to the braña   acts not_said   «viniendo a dicha Braña»
    conditional the wife of Alonso García lets him know it   acts not_said   «se lo haria saber»
    affirms     [Alonso García comes to the braña] condition_for [the wife of Alonso García lets him know it]   link   «viniendo a dicha Braña se lo haria saber»
    QUESTION not written: her name, asked of the wife of Alonso García: wont_say (the text: «no quiso decir su nombre»)
    UNKNOWN (not_stated) why she does not want to say her name

ST-284f6a67afdd  F-8cc6a1eae456
  whoever writes the writ for the Crown tells
  not named: whoever takes the declaration for the corregidor of Valladolid asks to Andrés del Río (told by whoever writes the writ for the Crown)
    questions   Andrés del Río is morisco del rreyno de granada   classed not_said   «si es morisco del rreyno de granada»
  Andrés del Río tells to not named: whoever takes the declaration for the corregidor of Valladolid (told by whoever writes the writ for the Crown)   answers «si es morisco del rreyno de granada»
    affirms     Andrés del Río is morisco del rreyno de granada   classed not_said   «dixo que si»
  not named: whoever takes the declaration for the corregidor of Valladolid asks to Andrés del Río (told by whoever writes the writ for the Crown)
    questions   Andrés del Río was made a captive at the rising of the kingdom of Granada   undergoes once   «si fue cautivo al tienpo del levantamiento»
  Andrés del Río tells to not named: whoever takes the declaration for the corregidor of Valladolid (told by whoever writes the writ for the Crown)   answers «si fue cautivo al tienpo del levantamiento e rrevelion del d»
    affirms     Andrés del Río was made a captive at the rising of the kingdom of Granada   undergoes once   «que si»
    affirms     captain Gasca [?] made a captive of Andrés del Río   acts once   «le cautivo el capitan gasca[?]»
    affirms     the company of soldiers of that captain made a captive of, seven full years ago Andrés del Río   acts once   «a siete años conplidos que le cautivo la conpania de soldados del dicho capitan»
    QUESTION «si es morisco del rreyno de granada»: answered, by «dixo que si preguntado» (seen by the reader)
    QUESTION «si fue cautivo al tienpo del levantamiento e rrevelion del d»: answered, by «que si e que le cautivo el capitan gasca[?] e que a siete añ» (seen by the reader)

ST-2d0603f77f36  F-f32f352959fd
  not named: whoever wrote the summary of the case tells
    denies      the commissioner in Málaga answers about the prisoner of this case   acts not_said   «no respondia»
    affirms     the commissioner in Málaga takes for granted (all of the 48 are of the casta of moros)   like not_said   «al parecer dando p(o)r supuesto ser todos de casta de Moros»   weakens «al parecer»
  not named: the Inquisition requests to the commissioner in Málaga (told by not named: whoever wrote the summary of the case)
    questions   48 people are of the casta of ?   classed not_said 48   «Informe de la casta de 48 personas»
    QUESTION «Informe de la casta de 48 personas»: silent (the text: «no respondia»)
    UNKNOWN (not_stated) whether the commissioner kept quiet on purpose or only left this person out

ST-6548c2d0c525  F-69374b8ead12
  not named: the clerk of the declaration tells
    denies      Felipe Antic signed the declaration   acts once   «no firmó»
    affirms     Felipe Antic signed in tagalo   acts once   «así firmó en tagalo»
    denies      Felipe Antic can was able to say his age   like not_said   «No supo dezir su edad»
  Felipe Antic tells to not named: whoever takes the declaration (told by not named: the clerk of the declaration)
    denies      Felipe Antic knows how to sign   like not_said   «no saver»
    affirms     Felipe Antic knows how to sign in tagalo   like not_said   «sino en tagalo»
    affirms     [NOT: Felipe Antic knows how to sign] contrasts [Felipe Antic knows how to sign in tagalo]   link   «no saver, sino en tagalo»
    QUESTION not written: his age, asked of Felipe Antic: cannot_say (the text: «No supo dezir su edad»)

ST-33949f4b4ec4  F-297536073cd0
  Pedro López Rillado (?), in Gormaz, Juan Zapata (?), in Berlanga tells
    affirms     the alcalde mayor of Gormaz kissed and put on his head the commission of the Council   acts once   «besso y puso sobre su cabeça»
    affirms     the corregidor of Berlanga kissed and put on his head the commission, as a letter of the King   acts once   «la beso y puso sobre su caueça»
  Jerónimo de Cárdeno y Saucedo, alcalde mayor of Gormaz tells (told by Pedro López Rillado (?), in Gormaz, Juan Zapata (?), in Berlanga)
    affirms     the alcalde mayor of Gormaz obeys the commission of the Council   acts not_said   «la obe decia con el rrespeto debito»
    calls_for   the commission is used, without going beyond it   undergoes not_said   «quanto a su cumplimiento se use della sin e[x]ceder»
    conditional favour and help is needed   like not_said   «si favor y ayuda se le ubiere menester»
    conditional the alcalde mayor of Gormaz gives favour and help   acts not_said   «esta Presto de darla»
    affirms     [favour and help is needed] condition_for [the alcalde mayor of Gormaz gives favour and help]   link   «si favor y ayuda se le ubiere menester esta Presto de darla»
  Francisco del Campo, corregidor of Berlanga tells to Gabriel López de Salas (told by Pedro López Rillado (?), in Gormaz, Juan Zapata (?), in Berlanga)
    affirms     the corregidor of Berlanga obeys the commission, as a letter of the King   acts not_said   «la obedecia como carta del Rey nuestro s.or»
    denies      the commission may is carried out in Berlanga   undergoes not_said   «en quanto a su cumplimien to no a lugar»
    affirms     the commission was restricted to the town of Caracena and its district and jurisdiction   undergoes not_said   «haverse Restringido la dicha Comiss.on a la villa de Caracena y su termino y Jurisdicion»
    denies      the commission reaches beyond Caracena   like not_said   «y no a mas»
    affirms     [the commission was restricted to the town of Caracena and its district and jurisdiction] reason_for [NOT: the commission may is carried out in Berlanga]   link   «por quanto por la certificacion»
    READER (3) The alcalde of Gormaz lets the commission be used and offers his help. [accepts (carries_out): the commission of the royal Council against gitanos, given to Gabriel López de Salas]
    READER (3) The corregidor of Berlanga honours the commission as a letter of the King and does not let it be applied there. [honours_not_applied: the commission of the royal Council against gitanos, given to Gabriel López de Salas]
    UNKNOWN (not_read) whether the extension of the term limits the commission to Caracena, as he says

ST-d09570298a9e  F-1a5929f2a837
  Fernando and Isabel, king and queen orders to the corregidor or judge of Huete, and his alcalde
    conditional the burial ground and the haçuelas were common goods of the moros of Huete   tied not_said   «sy asy / es que los dichos honsario e haçuelas eran bienes comunes / de los dichos moros»
    calls_for   the cedula of the queen is carried out   undergoes not_said   «la guardedes / e cunplades e fagades guardar e conplir»
    affirms     [the burial ground and the haçuelas were common goods of the moros of Huete] condition_for [the cedula of the queen is carried out]   link   «sy asy / es que los dichos honsario e haçuelas eran bienes comunes / de los dichos moros»
  Juan Osorio tells to the king and queen (told by Fernando and Isabel, king and queen)
    denies      what the cedula of the queen holds has had effect   like not_said   «lo contenido en la dicha / çedula no a avido efebto»
    affirms     [NOT: the cedula of the queen must is carried out] reason_for [NOT: what the cedula of the queen holds has had effect]   link   «a cuya cabsa»
  the corregidor or judge of Huete, or his alcalde tells to Juan Osorio (told by Juan Osorio)
    affirms     the judge of Huete is ready to carry out the cedula of the queen   like not_said   «estavades / presto de la conplir»
  the comendador of the monastery of la Merced of Huete tells (told by Juan Osorio)
    affirms     the cedula of the queen was won with an untrue account, hiding the truth   undergoes not_said   «era ganada / con relaçion no verdadera, callada la verdad»
    affirms     the moros of Huete, before they became Christians had given to the monastery the burial ground and the haçuelas   acts once   «antes que se convertiesen a nuestra / santa fee catolica, diz que avian hecho donaçion / del dicho honsario e haçuelas al dicho monesterio»
    affirms     [the moros of Huete, before they became Christians had given to the monastery the burial ground and the haçuelas] reason_for [the cedula of the queen was won with an untrue account, hiding the truth]   link   «porque los / moros de la dicha çibdad»
    affirms     the cedula of the queen must is obeyed   undergoes not_said   «la dicha çedula era de obedeçer»
    denies      the cedula of the queen must is carried out   undergoes not_said   «e no[n] / conplir»
    affirms     [the cedula of the queen was won with an untrue account, hiding the truth] reason_for [NOT: the cedula of the queen must is carried out]   link   «por esto la dicha çedula era de obedeçer e no[n] / conplir»
    READER (3) The comendador grants that the cedula must be obeyed, and holds that it is not to be carried out. [honours_not_applied: the cedula of the queen that gives Juan Osorio the burial ground of the moros of Huete, 28 June 1503]
    UNKNOWN (not_read) the comendador's own words
  0 errors, 0 notes
````
