# Quién habla y cómo muestra a las personas: los procesos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de los textos ya descompuestos en los lotes `toledo-*`. No se abrió ningún documento nuevo
- **Las reglas** son las de [quien-habla-01](../quien-habla-01/report.md), con lo que se fijó en [quien-habla-18](../quien-habla-18/report.md) y [quien-habla-19](../quien-habla-19/report.md)

## Qué faltaba

Los procesos de Toledo dicen a menudo que alguien es esclavo, hereje, pobre, buen cristiano o hechicera, pero solo unas 250 de sus 9.881 afirmaciones tenían marcada la idea. Por eso casi nada de los procesos se veía entre las palabras que se dicen de cada grupo.

1. **Se marcó la idea en 514 afirmaciones más** (579 palabras), en el `sayings.json` de cada lote. La palabra es la del documento y la idea es nuestra. No se cambió nada más de esos lotes.
2. **Se juzgó desde dónde habla cada persona y si habla bien o mal**, en 754 frases: las nuevas y las que ya tenían idea y nadie había juzgado.

| Lote | Afirmaciones con idea nueva | Frases juzgadas aquí |
| --- | --- | --- |
| [toledo-alonso-de-abalos-comediante-1589-01](../toledo-alonso-de-abalos-comediante-1589-01/report.md) | 6 | 7 |
| [toledo-ana-ruiz-la-paba-1768-01](../toledo-ana-ruiz-la-paba-1768-01/report.md) | 2 | 5 |
| [toledo-antonia-de-ango-guadalajara-1538-01](../toledo-antonia-de-ango-guadalajara-1538-01/report.md) | 4 | 12 |
| [toledo-antonio-de-cochin-guadalupe-1569-01](../toledo-antonio-de-cochin-guadalupe-1569-01/report.md) | 23 | 23 |
| [toledo-antonio-de-santa-maria-1623-01](../toledo-antonio-de-santa-maria-1623-01/report.md) | 71 | 79 |
| [toledo-cecilia-fernandez-cabanillas-1538-01](../toledo-cecilia-fernandez-cabanillas-1538-01/report.md) | 0 | 4 |
| [toledo-eleno-cespedes-1587-01](../toledo-eleno-cespedes-1587-01/report.md) | 8 | 29 |
| [toledo-eleno-cespedes-1587-02](../toledo-eleno-cespedes-1587-02/report.md) | 12 | 27 |
| [toledo-eleno-cespedes-1587-03](../toledo-eleno-cespedes-1587-03/report.md) | 0 | 5 |
| [toledo-eleno-cespedes-1587-04](../toledo-eleno-cespedes-1587-04/report.md) | 12 | 43 |
| [toledo-gonzalez-cautivo-argel-1629-01](../toledo-gonzalez-cautivo-argel-1629-01/report.md) | 22 | 34 |
| [toledo-ines-diaz-borox-1624-01](../toledo-ines-diaz-borox-1624-01/report.md) | 3 | 7 |
| [toledo-isabel-de-la-cruz-berberisca-madrid-1648-01](../toledo-isabel-de-la-cruz-berberisca-madrid-1648-01/report.md) | 47 | 49 |
| [toledo-isabel-de-la-pena-1644-01](../toledo-isabel-de-la-pena-1644-01/report.md) | 55 | 57 |
| [toledo-isabel-villasenor-01](../toledo-isabel-villasenor-01/report.md) | 16 | 34 |
| [toledo-joaquin-santa-teresa-1758-01](../toledo-joaquin-santa-teresa-1758-01/report.md) | 16 | 24 |
| [toledo-juan-bautista-hazman-almaden-1697-01](../toledo-juan-bautista-hazman-almaden-1697-01/report.md) | 46 | 48 |
| [toledo-juan-de-herrera-madrid-1539-01](../toledo-juan-de-herrera-madrid-1539-01/report.md) | 43 | 54 |
| [toledo-juan-de-nigroponte-ciudad-real-1486-01](../toledo-juan-de-nigroponte-ciudad-real-1486-01/report.md) | 18 | 39 |
| [toledo-juan-de-tunez-1541-01](../toledo-juan-de-tunez-1541-01/report.md) | 20 | 33 |
| [toledo-juan-gonzalez-mendigo-mora-1636-01](../toledo-juan-gonzalez-mendigo-mora-1636-01/report.md) | 44 | 45 |
| [toledo-juan-hungaro-esclavo-01](../toledo-juan-hungaro-esclavo-01/report.md) | 5 | 19 |
| [toledo-maria-y-magdalena-gitanas-madrid-1623-01](../toledo-maria-y-magdalena-gitanas-madrid-1623-01/report.md) | 12 | 13 |
| [toledo-moriscas-princesa-portugal-01](../toledo-moriscas-princesa-portugal-01/report.md) | 6 | 23 |
| [toledo-valentina-polonia-madrid-1624-01](../toledo-valentina-polonia-madrid-1624-01/report.md) | 18 | 18 |
| [toledo-zambra-guadalajara-1538-01](../toledo-zambra-guadalajara-1538-01/report.md) | 5 | 23 |

## Cómo se eligieron las ideas

- Se leyeron todas las afirmaciones de esos lotes sobre cómo es alguien, qué se le llama, en qué se convierte o qué le pasa, y las de actos cuyas palabras llevan una idea (huir, engañar, mendigar, robar, blasfemar). Las demás afirmaciones de actos no se leyeron una por una.
- La idea se marca también cuando se niega o se pregunta. «No es ereje» lleva `impious`, y quien habla lo niega.
- **Un hecho sin carga no lleva idea**: la edad, saber firmar, haber sido bautizado en tal iglesia, el color, el origen o ser moro, morisco, gitano o judío.
- **«Libres y solteros»** no lleva `free`: ahí significa que no están casados.
- **La idea va con la persona de la que se dice.** El segundo lector encontró tres casos puestos en otra persona, y al repasar salieron más. Se quitaron 12 en total antes de entregar, además del de «libres y solteros».
- La elección la hizo un solo lector. El segundo pudo objetar cualquiera al juzgar la frase.

## Cuánto coinciden los dos lectores

Los dos son inteligencia artificial. Leyeron por separado, y el segundo se repartió en tres partes. El primero leyó las frases con quién habla, de quién y a quién, y acudió al texto de alrededor solo en algunas; el segundo tuvo siempre ese texto delante. En cuatro frases de Juan de Nigroponte el primero había leído antes las dudas del segundo: no cuentan en «bien o mal».

| Lista | Igual | De | |
| --- | --- | --- | --- |
| Poder de quien habla | 698 | 754 | 93 % |
| Bien o mal | 677 | 750 | 90 % |

## Quién muestra bien o mal

| Quien habla | Bien | Mal | Ninguna | No se sabe |
| --- | --- | --- | --- | --- |
| La propia persona, de sí misma | 73 | 0 | 89 | 4 |
| Los demás | 87 | 254 | 246 | 1 |

- Son las frases que llevan una idea y no miden los procesos enteros. Las acusaciones del fiscal usan las mismas palabras en casi todos los procesos («hereje», «perjuro»), y a menudo la sentencia las repite.
- **Las palabras de todos pasan por el notario, el secretario o el inquisidor.**

## Reglas que se fijaron al comparar

- **Quien habla ante el tribunal de alguien que no está en juicio** (la esposa que cuenta la enfermedad del marido, el reo que habla de su madre): `beside`. `asks_power` queda para quien declara sobre la persona juzgada o sobre quien puede serlo.
- **El comisario que solo toma declaración y escribe** es `asks_power`; el que tiene presa a la persona o la envía, `decides`.
- **Un antiguo amo del que el esclavo huyó** sigue siendo `owner` si nada dice que lo vendió o lo dejó libre.
- **El secretario que apunta lo que votaron los jueces** es `decides`: la opinión es de ellos.
- **«Sí, es cristiano bautizado»**, como respuesta a la pregunta de siempre, es `neither`. Es `good` cuando se dice contra una acusación o un insulto.
- **La huida contada por testigos en el proceso en que la huida es el cargo** es `bad`.
- **Las preguntas de la defensa** («si es verdad que no hubo engaño») son `good`.
- **La pobreza y la enfermedad** son `neither`, salvo que con ellas se pida algo.

## Los 131 casos en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| Juan de nigro ponte begged among the Jews | «anduuo a pedir limosna alos Judios» | Bien o mal | good | neither | good | The defence grants that he begged only to excuse it |
| Juan de nigro ponte is a good Jew | «le tenya por bue(n) Judio» | Bien o mal | neither | good | cannot_tell | «Buen Judio» may be esteem, or only a real Jew |
| Antona de Ango is very ill | «estoy muy enferma» | Bien o mal | neither | good | good | The illness is the ground on which mercy is asked |
| María de la Mota is as saved as God | «estaba m(ari)a. de la mota tan salba como dios estaba» | Poder | beside | tells | tells | No tie between them is told |
| Antona de Ango said that she did no harm, and so need not confess | «dixo q(ue) lo dexava de hazer porq(ue) ella no hazia mal a nadie ni hurtava a nadie nada» | Bien o mal | neither | bad | bad | The prosecutor repeats it as part of the charge |
| Antonio is charged with heresy and apostasy | «Heregia y Apostasia.» | Bien o mal | bad | neither | neither | The bare name of the charge on a cover |
| antonio de santa maria is a slave of the duke of maqueda | «Antonio esclabo del duque de maqueda» | Poder | asks_power | decides | decides | He is sending the prisoner that he holds |
| antonio de santa maria fled to Barbary | «se fue a Berueria huido» | Poder | owner | beside | owner | He writes as the master from whom he fled, and nothing says that he had given up or sold him |
| antonio de santa maria is called dog | «es gran perro» | Poder | owner | beside | owner | He writes as the master from whom he fled, and nothing says that he had given up or sold him |
| antonio de santa maria deceived his masters | «nos tubo engañados» | Poder | owner | beside | owner | He writes as the master from whom he fled, and nothing says that he had given up or sold him |
| antonio de santa maria was a catholic christian | «nunca fue Christiano cha tholico» | Poder | owner | beside | owner | He writes as the master from whom he fled, and nothing says that he had given up or sold him |
| antonio de santa maria is a baptised christian | «siendo christiano baptiçado» | Bien o mal | bad | neither | bad | The prosecutor repeats it as part of the charge |
| antonio de santa maria fled from don fernando de ojeda, his former master | «yo me fui huiendo de casa del d(ic)ho Don fer(nan)do de Ojeda mi amo» | Bien o mal | neither | good | good | The lawyer tells the flight in order to excuse it |
| antonio de santa maria fled with other fugitives, to strange kingdoms | «auiendome juntado con otros fugitiuos para irnos a reynos estraños» | Bien o mal | neither | good | good | The lawyer tells the flight in order to excuse it |
| antonio de santa maria denies and tells less than he knows | «esta negatiuo y diminuto» | Poder | tells | decides | decides | The secretary writes down the view of the judges, not his own |
| antonio de santa maria is very ill | «estoi mui malo de serta enfermidad» | Bien o mal | good | neither | good | The illness is the ground on which mercy is asked |
| fran(cis)ca de medina is a slave of benito de medina | «fue esclaua de benito de m(edin)a» | Poder | beside | tells | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Eleno de çespedes and fran(cis)ca de medina and Pero hernandez are Old Christians | «este y sus padres. cree son xpia nos Viejos» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| fran(cis)ca de medina was a slave | «su madre era esclaua» | Poder | beside | tells | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Eleno de çespedes deceived the ten men | «con este engaño. todos los d(ic)hos Diez hombres» | Bien o mal | neither | bad | neither | Eleno owns to the deed without blaming or excusing it |
| Eleno de çespedes was born a woman and a slave | «Aviendo la suso dicha nacido y sien do muger esclava cautiva» | Bien o mal | bad | neither | neither | It tells how somebody was born, and blames nobody for it |
| Eleno de çespedes is a baptised Christian | «es christiana bapt(iza)da» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| Doctor de la fuente and Doctor Villa lobos and liçen(cia)do Juan gomez know what they are saying | «los d(ic)hos medicos y cirujano no sauen lo que diçen» | Poder | under | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| Eleno de çespedes was ill, on the eve of Saint Barnabas | «no pareçio estar mala» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| two ruptured children are worse than before | «estan de presente peores que quando los començo a curar» | Poder | asks_power | decides | beside | The person spoken of is not on trial, and the words ask nothing about them |
| two ruptured children are worse than before | «estan de presente peores que quando los començo a curar» | Bien o mal | bad | neither | neither | It is told of the children, and the blame falls on who cured them |
| p(edr)o cabeça is still ill | «no esta sano de la enferme dad» | Bien o mal | good | neither | good | A complaint of harm done by a bad cure |
| alvaro lopez, portugues is unmarried and poor | «soltero pobre» | Poder | asks_power | decides | asks_power | He reports to the court that decides |
| a morisca of Ocaña is a witch | «questa morisca es hechicera» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| an honourable woman of Ocaña is an honourable woman | «una muger honrrada» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| the paper is suspicious | «paresciendome sospechosa la tome» | Bien o mal | neither | bad | bad | The word itself casts suspicion |
| Eleno de çespedes deceived with a trick | «sin yntervenir embus te ni otra fiction ni engaño» | Bien o mal | neither | good | good | A question of the defence, written to have the deceit denied |
| the talk is wickedness | «q(ue) es maldad» | Poder | self | beside | beside | It is about the talk of other people, not about the speaker |
| the talk is wickedness | «q(ue) es maldad» | Bien o mal | good | bad | bad | The talk is condemned |
| the talk is the wickedness of the world | «mira la maldad del mundo» | Bien o mal | good | bad | bad | The talk is condemned |
| Eleno de çespedes has no known witchcraft or wickedness: yta leaves it open | «si el no te nia algun hechizo E otra maldad» | Bien o mal | good | bad | bad | He leaves open the worst reading |
| the talk of the boys is a great evil | «ay tan gran mal» | Poder | self | beside | beside | It is about the talk of other people, not about the speaker |
| the talk of the boys is a great evil | «ay tan gran mal» | Bien o mal | good | bad | bad | The talk is condemned |
| Eleno de çespedes was ill then | «le pareçe a esta que deuia de estar malo» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| Eleno de çespedes deceived with a trick | «sin Interuenir Enbuste ni otra fiction ni en gaño» | Bien o mal | neither | good | good | A question of the defence, written to have the deceit denied |
| Eleno de çespedes deceived with a trick | «Sin ynterbenir embuste Ni Otra fiction Ni engaño» | Bien o mal | neither | good | good | A question of the defence, written to have the deceit denied |
| Eleno de çespedes deceived ten people of Yepes, with answers | «los engaño de manera» | Bien o mal | neither | bad | neither | Eleno owns to the deed without blaming or excusing it |
| Antonio Gonzalez is a renegade | «renegdo» | Poder | tells | decides | tells | Nobody says who wrote the cover |
| Antonio Gonzalez is a fugitive | «andaba fugitibo» | Bien o mal | neither | bad | bad | The word itself casts suspicion |
| Antonio Gonzalez is so poor that he eats of alms | «es tam probe q(ue) come de limosna» | Bien o mal | good | neither | neither | Bare poverty or illness, with nobody blamed |
| the Moors of the marques are Moorish slaves of the marquis | «los moros esclauos de su ex(celenci)a» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Antonio Gonzalez had no money when he came | «No traya. ningun dinero» | Bien o mal | neither | good | good | It denies the suspicion about the money |
| Antonio Gonzalez is a Christian | «es christiano» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Antonio Gonzalez is a renegade | «vn Renegado. q(ue) se llama Ant(oni)o Gonçalez» | Bien o mal | neither | bad | bad | The word itself casts suspicion |
| Antonio Gonzalez is so poor that he eats only of alms | «es tam pobre q(ue) no tiene q(ue) comer si no es de limosna» | Bien o mal | good | neither | neither | Bare poverty or illness, with nobody blamed |
| the contramaestre robs at sea with the ship | «sa lia a Robar. con el a la mar» | Poder | beside | tells | beside | The man who had power over him on the ship is only told of |
| the contramaestre robs at sea with the ship | «sa lia a Robar. con el a la mar» | Bien o mal | bad | neither | neither | He tells it of the man who set him free, and does not blame him |
| Francisco de Benavente fell ill a year and a half ago, with no fever | «aura año y medio q(ue) el d(ic)ho su marido cayo malo» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente is out of his mind | «esta demen tado y sin memoria» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente is worse than before | «no lo estaua sino Peor» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente is worse than before | «cada dia estaua Peor y desuariaua de noche» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente grows thinner, whatever is given him | «se a ydo enflaqueziendo» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente is worse than before | «desde que cura al d(ic)ho su marido la d(ic)ha y sauel de la Cruz esta muy malo» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente is worse than before | «esta muy malo y alborotado y furioso» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Francisco de Benavente has an ill stomach | «malo del estomago» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Catalina Sancho is poor, and was about to give birth | «es vna pobre muger que estaba en dias de parir» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Isabel de la Cruz is the equal of doña Francisca de Prado | «no ser persona que se ygualaba con esta» | Bien o mal | neither | bad | bad | She sets herself above her |
| Isabel de la Cruz is an ignorant woman | «Como muger ynorante» | Poder | asks_power | self | self | She says it of herself |
| ysabel de la peña would rather give the blows to dis and els, in revenge | «se los diera de mejor gana a sus amas en bengança del mal» | Bien o mal | neither | good | neither | A bare threat |
| ysabel de la peña would do the same to dis and els, in revenge | «lo mismo quisiera açer en sus amas para bengarse» | Bien o mal | neither | good | neither | A bare threat |
| ysabel de la peña would do the same to certain persons, in revenge | «lo mismo quisiera haçer en las dichas personas para bengança» | Bien o mal | neither | good | neither | A bare threat |
| ysabel is a good Christian | «yo de bue(n)a mora no buena cristiana» | Bien o mal | cannot_tell | good | cannot_tell | A merit denied, or pride in the other faith: the words allow both |
| some slave woman of the town is a good Christian | «como ha de ser buena cristiana» | Bien o mal | cannot_tell | good | cannot_tell | A merit denied, or pride in the other faith: the words allow both |
| ysabel is a good Christian | «de aqui adelante ella sera buena xp(ist)iana» | Bien o mal | good | neither | neither | A bare promise |
| ysabel is a good Christian | «de buena mora no podia ella ser buena xp(ist)iana» | Bien o mal | cannot_tell | good | cannot_tell | A merit denied, or pride in the other faith: the words allow both |
| ysabel is a good Christian | «en adelante ella seria buena xp(ist)iana» | Bien o mal | good | neither | neither | A bare promise |
| ysabel is stubborn and proud | «ella es Reçia de condi çion y presuntuo sa» | Bien o mal | bad | good | good | A plea that uses the fault: he asks for her to be relieved |
| di(eg)o de villa señor is tired from the road, without a penny and unwell | «vengo muy cansado de camynar y syn blanca y mal dis puesto» | Bien o mal | good | neither | neither | Bare poverty or illness, with nobody blamed |
| Fr. Joachin de S(an)ta theresa has a head that is not sound | «esta en opinion de que su Cabeza no esta assentada por varias experiencias que del tenemos» | Bien o mal | bad | good | good | The stigma is used to excuse him |
| Fr. Joachin de S(an)ta theresa has a head that is not sound | «que tiene la cabeza algo lisiada» | Bien o mal | bad | good | good | The stigma is used to excuse him |
| Fr. Miguel de la Soledad is a poor and ignorant student | «Yo soi un Pobre- colegial ê ignorante» | Bien o mal | good | neither | neither | A form of modesty |
| Fr. Joachin de S(an)ta theresa is formally mad | «no por loco formal» | Bien o mal | mixed | bad | bad | It takes away his excuse |
| Fr. Miguel de la Soledad has much inner liveliness | «tener vastante viveza interior» | Bien o mal | good | neither | neither | A merit granted only to be outweighed |
| Fr. Joachin de S(an)ta theresa is capable enough | «es de vastante Capazid(a)d.» | Bien o mal | good | neither | neither | A merit granted only to be outweighed |
| Fr. Joachin de S(an)ta theresa is of very short understanding | «es de tan cortos alcanzes» | Bien o mal | bad | good | good | The stigma is used to excuse him |
| Fr. Joachin de S(an)ta theresa is held to be somewhat short of judgement | «le Juzgaban algo falto de Juicio» | Bien o mal | bad | neither | bad | It closes a list of his faults |
| Juan Baptista, also Hazman is esclabo of the king in the mines | «llego Con Pretexto de Confesarse un esclabo llamado Juan Baptista» | Poder | decides | asks_power | asks_power | He takes the statements and writes, but Toledo decides, and the prisoner is held by others |
| Juan Baptista, also Hazman is ladino | «mui Ladino avisado» | Poder | decides | asks_power | asks_power | He takes the statements and writes, but Toledo decides, and the prisoner is held by others |
| Juan Baptista, also Hazman feigned a burst vein when he was handed over | «haber finjido tener una bena descabezada» | Poder | decides | asks_power | asks_power | He takes the statements and writes, but Toledo decides, and the prisoner is held by others |
| Juan Baptista, also Hazman is esclabo of the king in the mines | «esclabo de Su m(ajesta)d que Sirbe en estas minas» | Poder | decides | asks_power | asks_power | He takes the statements and writes, but Toledo decides, and the prisoner is held by others |
| Juan Baptista, also Hazman is ladino | «de buena Razon Ladino en nuestra Lengua» | Poder | decides | asks_power | asks_power | He takes the statements and writes, but Toledo decides, and the prisoner is held by others |
| Juan Baptista, also Hazman suffers so painful a work | «el trabajo tan Penoso que en d(ic)ha carcel padezia» | Bien o mal | good | neither | good | The words complain of the work |
| Juan Baptista, also Hazman is esclabo of the king in the mines | «esclauo de su Mag(esta)d» | Poder | tells | asks_power | tells | He copies what the book of the mine says |
| Juan Baptista, also Hazman is of good body, rather stout | «de buen cuerpo algo rezio» | Poder | tells | asks_power | tells | He copies what the book of the mine says |
| some moros deceived and sold him and five or six other boys to the English | «le engañaron ael declarante y a otros cinco o Seis muchachos» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Juan Baptista, also Hazman is restless by nature | «inquieto de natural» | Bien o mal | neither | bad | neither | A bare fact in an answer, with no blame or praise |
| Juan Baptista, also Hazman is christiano | «haora confiessa no ser xp(ist)iano» | Bien o mal | neither | bad | bad | The prosecutor turns it against him |
| some moros deceived and sold him to the English | «Unos Moros le engañaron, y le bendieron a unos Ingleses» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| Juan Baptista, also Hazman suffered many hardships and prison, because people knew he was esclabo | «avia passado Muchos trabajos y prision» | Bien o mal | good | neither | neither | Bare poverty or illness, with nobody blamed |
| Juan Baptista, also Hazman is christiano Baptizado | «el d(ic)ho esclavo es christiano Baptizado» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| Juan Baptista, also Hazman is of good body, strong, of quince colour, with irons on the nose | «de buen Cuerpo robusto y color amenbrillado» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Juan Baptista, also Hazman is used to live by his own will and not to work | «enseñado a bibir Sobre Su boluntad y no a trabajar» | Bien o mal | neither | bad | neither | A bare fact in an answer, with no blame or praise |
| Juan Baptista, also Hazman pretended that he was moro and not baptised | «fingiendo no est(ar) bautizado» | Bien o mal | bad | good | good | The deceit clears him of the graver charge |
| Juan de Herrera is poor | «q(ue)l es pobre» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Juan de Herrera gets drunk | «no es onbre q(ue) se toma de vino» | Bien o mal | bad | good | bad | It takes away his excuse |
| Juan de Herrera is poor | «es pobre» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Juan de Herrera gets a paper that says he is poor | «le de(n) mandamy(ent)o por pobre» | Bien o mal | neither | good | neither | A bare order |
| Juan de nigro ponte is a Christian | «nego s(er) ni(n) ab(er) sido xp(ist)iano» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| Juan de nigro ponte is a Christian | «era xp(ist)iano» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| Juan de nigro ponte is a Christian | «era xp(ist)iano» | Bien o mal | neither | good | good | He protests against the arrest, and says it to free him |
| Juan de nigro ponte is of sound mind | «p(ar)a lo q(ue) le cunple buen seso» | Poder | decides | asks_power | asks_power | The gaoler answers as a witness, and these words order nothing |
| Juan de nigro ponte is a Christian | «nego muchos dias estando enla d(ic)ha carçel ser xp(ist)iano» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| elbira albarez is ill, and has been bled | «la qual esta mala e sangrada» | Poder | asks_power | beside | beside | The person spoken of is not on trial, and the words ask nothing about them |
| juan albarez is possessed | «tiene por çierto que aquel honbre esta endemonyado» | Poder | beside | asks_power | beside | The person spoken of is not on trial, and the words ask nothing about them |
| ju° gallego cerbantes is a gentleman and regidor of mora | «de estado de los hijos dalgo y Regidor de esta villa» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Juan goncales said words that sound ill against our religion | «unas palabras mal sonantes contra la fe catolica que dijo vn pobre» | Bien o mal | neither | bad | neither | A question to a witness: «pobre» carries no blame |
| Juan goncales said words that sound ill against our religion | «çiertas palabras malsonantes que dijo vn pobre» | Bien o mal | neither | bad | neither | A question to a witness: «pobre» carries no blame |
| Juan goncales said words that sound ill against our religion | «unas palabras mal sonantes que dijo vn pobre» | Bien o mal | neither | bad | neither | A question to a witness: «pobre» carries no blame |
| Juan goncales is a foreigner, or a son of foreigners | «si fuese estranjero como flamenco Ingles, o fran ces o hijo de ellos» | Bien o mal | neither | bad | neither | A condition on which the judgement would hang, with no blame |
| Juan goncales is guilty | «si hera Culpado pedir penitencia» | Poder | asks_power | beside | asks_power | The advocate speaks for his client before the court |
| Juan is a Christian, baptised and confirmed | «era Xp(ist)iano Bautizado y Confirmado» | Bien o mal | neither | good | neither | A bare fact in an answer, with no blame or praise |
| El. Aurelio and aurelia were Catholics | «sus Padres q(ue) fueron chatolicos» | Poder | beside | tells | beside | The person spoken of is not on trial, and the words ask nothing about them |
| El. Aurelio and aurelia were Catholics | «sus Padres q(ue) fueron chatolicos» | Bien o mal | good | neither | neither | A bare fact in an answer, with no blame or praise |
| Juan is a Hungarian slave | «Vn esclabo Vngaro. que se llama Juan» | Poder | decides | asks_power | asks_power | He gives his opinion to the Council, which decides |
| Juan is able and good by nature | «pareçe abil y de buen natural» | Poder | decides | asks_power | asks_power | He gives his opinion to the Council, which decides |
| Juan meant to be chatolico Xp(ist)iano | «La Intençion tubo siempre de ser chatolico. Xp(ist)iano» | Poder | decides | asks_power | asks_power | He gives his opinion to the Council, which decides |
| Juan is a slave of a knight of San Juan | «esclauo de Vn caballero del auito de s(an) Joan» | Poder | decides | asks_power | asks_power | He gives his opinion to the Council, which decides |
| albali is xpiano viejo | «albali xpiano viejo» | Poder | beside | tells | beside | The person spoken of is not on trial, and the words ask nothing about them |
| doña mariana ferrer is muger cortesana | «la suso dicha es muger cortesana» | Bien o mal | neither | bad | neither | A bare fact in an answer, with no blame or praise |
| gabriel de lorençana is lame | «coxo que es hijo de una muger labandera» | Poder | asks_power | beside | beside | The person spoken of is not on trial, and the words ask nothing about them |
| di(eg)o de borJa is the master of fran(cis)co, esclavo | «vn esclavo de di(eg)o de borJa» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| manuel melendez is the master of cat(alin)a, esclaba | «cat(alin)a. esclaba de manuel melendez» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| di(eg)o de borJa is the master of fran(cis)co, esclavo | «fran(cis)co. esclabo de borJa» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| maria, muger de di(eg)o is an Old Christian | «vna xpi(sti)ana vieJa q(ue) es la muger del d(ic)ho di(eg)o» | Poder | beside | asks_power | asks_power | A witness on the person on trial, or on somebody who may be tried: a witness before those who decide is asks_power |
| whoever has the cap on is a Christian | «catame aqui xp(isti)ano» | Bien o mal | cannot_tell | neither | cannot_tell | Said in a game with the cap, in earnest or in mockery |
| the five accused enjoy the privileges, liberties and exemptions of Catholic Christians | «goza(n) do de los previlegios libertades y esençiones q(ue) los ca tholicos xpi(sti)anos puede(n) e deven gozar» | Bien o mal | bad | neither | bad | The prosecutor repeats it as part of the charge |

## What has no field yet

- **Whether a word is a set form of the court.** «Hereje, apóstata, perjuro, excomulgado» comes in nearly every accusation. It says more about how the court writes than about the person, and nothing marks it here.
- **A child, a mark or a blow told as a fact** may accuse somebody else than the person it is told of (the children worse after a cure). The judgement only sees the person spoken of.
