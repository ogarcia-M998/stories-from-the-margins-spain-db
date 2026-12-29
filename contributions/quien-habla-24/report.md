# Quién habla bien o mal, y bajo qué grupo va cada frase: cuatro procesos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de cuatro procesos ya descompuestos: [Juan de la Comba](../toledo-juan-de-la-comba-herbolario-madrid-1636-01/report.md) (71 frases), [Juan Gómez](../toledo-juan-gomez-cestero-tamborilero-1570-01/report.md) (65 frases), [Antonio de Vendeza](../toledo-antonio-vendeca-amolador-1569-01/report.md) (36 frases), [Juan Sánchez Holgado](../toledo-juan-sanchez-danzante-1637-01/report.md) (23 frases). No se abrió ningún documento nuevo. Las voces ya venían en esos lotes
- **Las reglas** son las de [quien-habla-20](../quien-habla-20/report.md) y [quien-habla-23](../quien-habla-23/report.md)

## Lo que hay

- **195 frases juzgadas,** cada una por dos lecturas de inteligencia artificial, sin que una viera la otra. Coinciden en el poder en 194 y en bien o mal en 191. Las dos son del mismo modelo, y por eso coinciden más de lo que coincidirían dos personas.
- **164 frases colocadas** bajo un grupo, en 326 filas. Las otras 31 hablan de vecinos, testigos o cirujanos, a quienes el papel no aparta.
- **7 lados** para un grupo que no es el de quien habla, o que sí lo es y no constaba.

## Lo que queda

- **Desde dónde hablan:** `asks_power` 74, `self` 45, `beside` 34, `decides` 30, `tells` 12.
- **Bien o mal:** `bad` 84, `neither` 81, `good` 30.
- **Bajo qué grupo:** `LEG.FOREIGNER` 95, `DIS.SORCERY` 66, `OCC.PLAYER` 60, `GEN.BIGAMY` 54, `DIS.BLASPHEMY` 43, `POV.POOR` 5, `GEN.CONCUBINAGE` 2, `REL.PROTESTANT` 1.

## Cómo se decidió el grupo

**No pone a nadie en ningún grupo.** Solo sirve para encontrar las frases.

- Todas las frases sobre una persona van bajo los nombres con que **su proceso** la aparta. Juan Gómez va como tamborilero y como casado dos veces, también cuando se habla solo de sus bodas.
- Las dos lecturas eligieron los mismos grupos en 135 de 195 frases. En casi todas las demás, una puso el nombre solo donde la frase lo dice. Esa diferencia se resuelve con la regla de arriba, que es la de [frases-colocadas-01](../frases-colocadas-01/report.md).
- Cestero y amolador no tienen grupo propio en la base. No se han puesto bajo otro parecido.
- El destierro de Juan de la Comba y la herejía de que le acusa el fiscal quedan en las palabras. No son el nombre por el que se le aparta.

## Con qué cuidado hay que leerlo

- **Lo que se dice de una persona no se dice del grupo.** Solo las dos frases sobre casarse dos veces hablan de todos.
- **Las blasfemias que otros le oyen a Antonio de Vendeza** son `self` y `neither`: son sus gritos de enfado. Las mismas palabras, contadas como delito, son `bad`.
- **La sentencia y la publicación de testigos repiten** lo que ya se dijo. Al contar, es la misma queja dos veces.
- A María del Álamo la culpan los vecinos de vivir «deshonesta mente». El papel no le da ningún nombre de grupo, y no se le ha puesto.

## Los lados

| Quién habla | Sobre | Lado | Por qué |
| --- | --- | --- | --- |
| Cristóbal Rodríguez, astrologer | `DIS.SORCERY` | own | He is accused of the same conjurations in his own trial |
| Juan Leones, hatter | `DIS.SORCERY` | own | He is held and accused of the same conjurations |
| Juan Leones, hatter | `LEG.FOREIGNER` | own | The trial calls him French too |
| ana de la cruz | `GEN.BIGAMY` | other | She denounces him for marrying again, and nobody accuses her of it |
| ana de la cruz | `OCC.PLAYER` | other | She is not said to play |
| Juana de Pliego, his wife | `DIS.BLASPHEMY` | other | She reproaches him for his words, and is not accused |
| Juana de Pliego, his wife | `LEG.FOREIGNER` | other | The trial does not call her French |

## Las 5 frases en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| juan de la comba has offended God | «si hubiese offendido. a Dios» | Bien o mal | good | neither | neither | He only supposes that he may have offended God; the plea for pardon is in other words |
| juan de madrid has anything to eat in the gaol | «el no tiene q(ue) comer en la carcel» | Bien o mal | good | neither | good | His hunger is the reason given for asking haste |
| juan de madrid has offended God | «si en ello ha ofendido a dios» | Bien o mal | good | neither | neither | He only supposes that he may have offended God; the plea for mercy is in other words |
| juan de madrid is tamborilero | «çestero y tamborilero» | Poder | tells | decides | tells | The secretary names him; the judges say nothing of his trade |
| people say that the man has bad dealings with her | «se mormura que trata En mala p(ar)te» | Bien o mal | bad | neither | bad | She repeats the gossip as true |

## Las 31 frases sin grupo

| De quién hablan | Palabras | Frase |
| --- | --- | --- |
| Alonso Gómez Rendón | «tuve un sueño muy malo, y me dio tanta tristesa y melancolia que luego otro dia me puse en camino» | `SC-c0430577d559` |
| the wife of Alonso Gómez Rendón | «a mi muger la halle muy mala de un braço» | `SC-302691b0030e` |
| the surgeons of Salamanca | «los sirujanos le da ñan cada dia mas el braço» | `SC-e442287ad644` |
| a woman with a bad nose | «una muger q(ue) tenia la naris muy mala» | `SC-c9ec96cb1e88` |
| Gil de Gois Silvera | «Gil de gois silvera Portugues» | `SC-d44bb38a52fb` |
| juan or diego del cerro | «era buen onbre por sus manos» | `SC-913053abf835` |
| the familiar and his men | «somos labradores y Estamos ocupados En nuestra semen tera» | `SC-9ec28e3f6c16` |
| the scribe | «sea xp(ist)iano viejo fiel y legal En su off(ici)o» | `SC-b273e36f1e49` |
| mari delgada | «era muger alta de buena disposicio(n) y bie(n) agestada» | `SC-f6738d82f141` |
| mari delgada | «agestada» | `SC-ebe96fde3c5b` |
| mari delgada | «de buena dispusiçion y de buen gesto» | `SC-f2852b4ab19d` |
| mari delgada | «todo se lo avia Robado y llevado» | `SC-9a5845f9dc0f` |
| mari delgada | «de buena dispusiçio(n) y de bue(n) gesto» | `SC-79eeb444e380` |
| mari delgada | «q(ue) se le avia huydo» | `SC-8ce8479d7274` |
| mari delgada | «se le avia ydo y huydo de su con pania con un diego del cerro» | `SC-837d32c1effc` |
| Juana de Pliego, his wife | «no dize la verdad» | `SC-54f0287f28cc` |
| maria del alamo | «Vivia deshonesta mente» | `SC-99541578e329` |
| maria del alamo | «la tal Viuia deshonesta m(en)te» | `SC-854e4cde67a4` |
| maria del alamo | «Vibia desonesta mente» | `SC-4f613224f9bc` |
| people | «se mormura que trata En mala p(ar)te» | `SC-bb80d22f5d71` |
| María de Ayala | «por encu brir la falta de su hiJa» | `SC-ef6180f9e4cf` |
| maria del alamo | «era muy honrrada» | `SC-ad7196a34010` |
| María de Ayala | «Con buen çelo y por ybitar Alguna desgracia» | `SC-12d6410348ff` |
| maria del alamo | «era muy honrrada» | `SC-3bd26e8d0c99` |
| maria del alamo | «ella era mala muJer» | `SC-7f920b079ce8` |
| maria del alamo | «la abian herido por bivir mal» | `SC-1e760f2a24ec` |
| maria del alamo | «no es por que cre o que bives mal» | `SC-45e55d030c50` |
| maria del alamo | «le dezian vivia mal» | `SC-f2958165244c` |
| the neighbours | «o perras» | `SC-9f39c7930d16` |
| maria del alamo | «no Abia niña mas on Rrada» | `SC-e260250ca1b0` |
| maria del alamo | «le decian mal» | `SC-6b35697b8410` |
