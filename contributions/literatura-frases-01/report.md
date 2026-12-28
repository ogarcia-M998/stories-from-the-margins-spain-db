# Las frases sueltas con una idea, en siete obras

- **Hecho por:** claude-opus-5-6, 28 de diciembre de 2026
- **Qué hay:** en `sayings.json`, los juicios de las frases del *Lazarillo* y de *El Buscón*. Los de las otras cinco obras están en el `sayings.json` de cada una, porque todavía no han salido en ninguna versión de la base.
- **De dónde salen las palabras:** de los pasajes que ya estaban copiados. No se ha abierto ningún documento nuevo.
- **Confianza:** 80. Los dos lectores son el mismo modelo de IA, así que coincidir prueba poco.

Cuando se desmonta un texto, muchas frases dicen de alguien de un grupo que es honrado, ladrón, pobre o astuto. A esas frases les faltaba lo que ya llevan los retratos: qué poder tiene quien habla sobre aquellos de quienes habla, y si habla a favor o en contra.

## Cuántas son

| Obra | Frases | Con las lecturas de un retrato igual | Juicios en que coinciden los dos lectores |
| --- | --- | --- | --- |
| Lazarillo de Tormes | 37 | 2 | 61 de 70 |
| El Buscón | 31 | 2 | 52 de 58 |
| La Celestina | 56 | 12 | 82 de 88 |
| Guzmán de Alfarache, primera parte | 55 | 7 | 87 de 96 |
| Guzmán de Alfarache, segunda parte | 50 | 8 | 80 de 84 |
| La lozana andaluza | 77 | 13 | 110 de 128 |
| Los baños de Argel | 92 | 26 | 118 de 132 |

Cuando un retrato tiene las mismas palabras, la frase toma sus dos lecturas y lo que se resolvió allí. Las otras 328 se leyeron de nuevo. El segundo lector, en el hilo del análisis del discurso, las leyó sin ver la primera respuesta.

## En qué no coincidieron, y qué se decidió

Se decidió por las reglas y no por quién leyó primero. En una frase («tal perra vieja como yo», de Celestina) no se siguió a ninguno de los dos.

| Obra | Frase | Qué se juzga | Primero | Segundo | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| banos-de-argel | «tuuo por cautiua a vna christiana» | poder | `owner` | `beside` | `beside` | Her father was the owner, and she speaks of the woman who brought her up. |
| banos-de-argel | «me enseñò todo el christianesco» | poder | `owner` | `beside` | `beside` | Her father was the owner, and she speaks of the woman who brought her up. |
| banos-de-argel | «y leer y escriuir, que esta es mi letra» | a favor o en contra | `neither` | `good` | `neither` | A plain fact, said as proof that the letter is hers. |
| banos-de-argel | «que es el morir confessando / al Christo que ellos adoran» | a favor o en contra | `good` | `neither` | `good` | She tells the death as a confession of the faith that she shares. |
| banos-de-argel | «selo yo, sin ser esclaua» | a favor o en contra | `good` | `neither` | `good` | The words say that a husband keeps his wife unfree, which is a wrong done to her. Settled in the same way in the portrayal. |
| banos-de-argel | «se dexaron hazer pieças» | a favor o en contra | `good` | `neither` | `neither` | He only asks which story is meant. The old man is the one who holds them up as a model. |
| banos-de-argel | «si veis que se endereça / de Mahoma la torpeza / a procurar su cayda» | poder | `under` | `beside` | `under` | He is held captive by those whose faith he speaks of. |
| banos-de-argel | «Mora en la incredulidad» | a favor o en contra | `mixed` | `neither` | `neither` | Her unbelief is granted only as a step to her goodness. |
| banos-de-argel | «y christiana en la bondad» | a favor o en contra | `mixed` | `good` | `good` | It is the side for which the sentence is said. |
| banos-de-argel | «los mismos diablos son» | a favor o en contra | `mixed` | `good` | `good` | The insult is meant as wonder: «son para todo». |
| banos-de-argel | «hecho retrato de Christo» | poder | `self` | `beside` | `self` | The speaker is a captive too, as settled for the portrayals of this play. |
| banos-de-argel | «el que pretende ser rey / de Fez, moro muy famoso» | poder | `tells` | `beside` | `beside` | He is a captive in the city where the bridegroom is awaited, and not a narrator from outside. |
| banos-de-argel | «su secta y mala ley» | poder | `tells` | `under` | `under` | He is held captive by those whose law he speaks of. |
| banos-de-argel | «Yo he dado mi palabra / de no hurtarles cosa» | a favor o en contra | `good` | `neither` | `neither` | He tells of a promise, and says at once that he may not keep it. |
| buscon | «me dio dos libras de porraços sobre los hombros con las pesas» | a favor o en contra | `bad` | `neither` | `bad` | The blow is told as a wrong that the landlord did to him. |
| buscon | «daua paz cada noche a vn cabron en el ojo que no tiene niña» | poder | `beside` | `not_stated` | `not_stated` | The speaker reports what people say, and the text does not say who they are. |
| buscon | «vna daga con mas rejas, que vn locutorio de Monjas» | a favor o en contra | `bad` | `neither` | `bad` | The comparison makes fun of him, like the whole portrait. |
| buscon | «bruxa» | poder | `tells` | `decides` | `decides` | They are arresting her. |
| buscon | «dauanle cuenta a el, y todo lo guardaua» | a favor o en contra | `bad` | `neither` | `bad` | He is shown keeping what children beg for him. |
| buscon | «me ha parecido hermosa» | poder | `tells` | `beside` | `beside` | He wants to deal with her, and speaks as one of the company. |
| celestina | «esta buena dueña» | a favor o en contra | `good` | `bad` | `bad` | «Buena» is mockery: her six trades follow at once. |
| celestina | «tal perra vieja como yo» | a favor o en contra | `good` | `bad` | `neither` | She laughs at herself and boasts of her cunning in the same insult. |
| celestina | «conoce mucho en yeruas» | a favor o en contra | `good` | `neither` | `neither` | It is one item in a list of her trades, neither praised nor blamed by itself. |
| celestina | «con falsos testigos, y rezios tormentos, la hizieron aquella vez confessar lo que no era» | poder | `beside` | `not_stated` | `not_stated` | The speaker reports what people say, and the text does not say who they are. |
| celestina | «el cruel verdugo» | poder | `tells` | `beside` | `beside` | He saw the execution in the square. He is no narrator. |
| celestina | «aquella que me regalaua, aquella que me encubria» | poder | `under` | `beside` | `under` | She depended on her: «me regalaua», «me encubria». |
| guzman | «para el tratamiento que me hizo el nombre basta» | poder | `tells` | `under` | `under` | In his story the renegade had bought him. |
| guzman | «los pobres se te caen muertos a la puerta de flacos» | poder | `tells` | `self` | `self` | He is poor himself when he says it, and says that the sermon speaks to him too. |
| guzman | «Es el pobre moneda que no corre» | poder | `tells` | `self` | `self` | He is poor himself when he says it. |
| guzman | «escoria del pueblo, barreduras de la plaça» | poder | `tells` | `self` | `self` | He is poor himself when he says it. |
| guzman | «asno del rico» | poder | `tells` | `self` | `self` | He is poor himself when he says it. |
| guzman | «vltrajado de muchos, y aborrecido de todos» | poder | `tells` | `self` | `self` | He is poor himself when he says it. |
| guzman | «si haze milagros, que es hechizero» | poder | `beside` | `not_stated` | `not_stated` | The speaker reports what people say, and the text does not say who they are. |
| guzman | «si virtuoso, que engaña» | poder | `beside` | `not_stated` | `not_stated` | The speaker reports what people say, and the text does not say who they are. |
| guzman | «el necessitado: Yo sano, el enfermo; yo admitido, y el despreciado» | a favor o en contra | `good` | `neither` | `good` | The knight says that nothing but chance divides him from the beggar. |
| guzman | «Quien vio nunca que pobre honrrado, buen oficial de su oficio, ni aun razonable, tuuiesse quando mucho mas de hasta seys o siete marauedis» | poder | `tells` | `self` | `self` | He is a beggar of the trade, and judges as one of them. |
| guzman | «que por aqui passa cada dia como vna Reyna, con vna saya oy, otra mañana» | a favor o en contra | `neither` | `good` | `neither` | She envies her clothes. The words neither praise nor blame the woman. |
| guzman | «aunque muy astuta» | a favor o en contra | `bad` | `neither` | `neither` | It grants her cunning only to say how well he deceived her. |
| guzman | «vino a enflaquecer de manera, que lo puso en breues dias en los mismos huessos» | a favor o en contra | `cannot_tell` | `neither` | `cannot_tell` | The tale can be read against the man or against the office of the inquisitor, as settled for the portrayal. |
| lazarillo | «ciertas sangrias mal hechas en los costales» | a favor o en contra | `bad` | `neither` | `neither` | He says that it was charged to his father, and leaves it there. |
| lazarillo | «padecio persecucion por justicia» | a favor o en contra | `cannot_tell` | `good` | `cannot_tell` | The words of the gospel may defend his father or laugh at him. |
| lazarillo | «coco» | poder | `under` | `beside` | `beside` | A small child in the same house, speaking in fear to his mother. |
| lazarillo | «hurtaua» | poder | `decides` | `asks_power` | `asks_power` | They inquire and report to the steward, who decides. |
| lazarillo | «las bestias desherraua» | poder | `decides` | `asks_power` | `asks_power` | They inquire and report to the steward, who decides. |
| lazarillo | «pobre esclavo» | a favor o en contra | `neither` | `good` | `good` | He excuses the theft: it was love that drove him, while others steal with less cause. |
| lazarillo | «era huerfano» | poder | `asks_power` | `beside` | `asks_power` | She pleads for her son before the man who will be his master. |
| lazarillo | «auariento ciego» | poder | `tells` | `beside` | `tells` | He tells it long afterwards, as settled for a narrator who once lived among them. |
| lazarillo | «aqueste es de auer manzilla» | a favor o en contra | `neither` | `good` | `good` | The words ask for pity for him, and set him apart from the two who deserve no love. |
| lozana | «tiene greñimon» | a favor o en contra | `neither` | `bad` | `bad` | The question is a suspicion of disease, said in front of others. |
| lozana | «para todos tiene salida» | a favor o en contra | `cannot_tell` | `good` | `cannot_tell` | It may praise her skill or say that nobody can trust her, and the text does not settle it. |
| lozana | «siempre roban más que ganan» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «aquí son esclavas» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «catorce mill buenas» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «es servida de esclavas como una reina» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «ansí roban cuanto pueden» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «afirmar la mentira con ingenio, por sacar la verdad» | a favor o en contra | `good` | `neither` | `neither` | She owns to the lie and gives its reason in the same words. |
| lozana | «afirmar la mentira con ingenio» | a favor o en contra | `mixed` | `neither` | `neither` | She owns to the lie without blaming herself or boasting. |
| lozana | «unas rotos sus brazos» | a favor o en contra | `neither` | `good` | `good` | She tells the harm as an unpaid debt of the city: «¿qué mérito les dan?» |
| lozana | «otras señaladas y con dolores» | a favor o en contra | `neither` | `good` | `good` | She tells the harm as an unpaid debt of the city: «¿qué mérito les dan?» |
| lozana | «otras paridas y desmamparadas» | a favor o en contra | `neither` | `good` | `good` | She tells the harm as an unpaid debt of the city: «¿qué mérito les dan?» |
| lozana | «tuvo dineros más que no quiso» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «vesla allí asentada demandando limosna á los que pasan» | poder | `tells` | `beside` | `beside` | The speaker lives or deals among them and has no office over them. |
| lozana | «en dinero y en riquezas me pueden llevar» | poder | `self` | `beside` | `beside` | He speaks of a woman of the trade of his mistress, and not of himself. |
| lozana | «en dinero y en riquezas me pueden llevar» | a favor o en contra | `good` | `neither` | `neither` | That the other is richer is granted only to say that Lozana has the better blood. |
| lozana | «toda la noche no hizo sino contalle sus deudas que tenía» | a favor o en contra | `bad` | `neither` | `bad` | The tale laughs at him, and he is good for nothing but eating. |
| lozana | «me habeis llevado de las manos más de seis personas que yo curaba» | a favor o en contra | `mixed` | `bad` | `bad` | It is a complaint against her, though it gives the doctors away. |

## Reglas que se siguieron en todas

- **Quien narra mucho después** de gente con la que vivió, solo cuenta (`tells`). Si es todavía uno de ellos cuando lo dice, habla de los suyos (`self`). Así, Guzmán habla de los pobres siendo pobre.
- **Un personaje que habla dentro de la escena** de gente con la que trata está a su lado (`beside`), aunque solo la describa.
- **«Dicen» y «todos decían»**: no se sabe quién habla, y el poder queda sin decir (`not_stated`).
- **Lo que se concede para decir lo contrario** no cuenta como alabanza ni como culpa.

## Lo que no tiene campo todavía

Nada nuevo. Las ideas de estas frases ya estaban puestas al desmontar los textos.

## Lo que no se ha hecho

- No se han vuelto a mirar las imágenes: las palabras son las de los pasajes ya copiados.
- Las ideas de los rasgos de estas siete obras (`trait_ideas`) las pone el hilo del análisis del discurso.
