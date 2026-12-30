# Quién habla bien o mal, y bajo qué grupo va cada frase: dos procesos de Toledo

- **Hecho por:** claude-opus-5-6, 30 de diciembre de 2026
- **De dónde sale:** de dos procesos ya descompuestos (el segundo, en tres expedientes): [Manuel Gil](../toledo-manuel-gil-mercader-portugues-madrid-1633-01/report.md) (56 frases), [María Sánchez Rosa, Elena de Tordesillas y Juan Rubio](../toledo-maria-sanchez-rosa-elena-de-tordesillas-1699-01/report.md) (719 frases). No se abrió ningún documento nuevo. Las voces ya venían en esos lotes
- **Las reglas** son las de [quien-habla-19](../quien-habla-19/report.md), [quien-habla-20](../quien-habla-20/report.md) y [quien-habla-25](../quien-habla-25/report.md)

## Lo que hay

- **775 frases juzgadas,** cada una por dos lecturas de inteligencia artificial, sin que una viera la otra. Coinciden en el poder en 740 y en bien o mal en 745. En 43 frases no pusieron los mismos nombres. Las dos son del mismo modelo, y por eso coinciden más de lo que coincidirían dos personas.
- **586 frases colocadas** bajo un grupo, en 732 filas. Las otras 189 hablan de testigos, amos, vecinos u oficiales, a quienes el papel no aparta.

## Lo que queda

- **Desde dónde hablan:** `asks_power` 241, `beside` 209, `self` 180, `decides` 75, `tells` 44, `under` 14, `owner` 12.
- **Bien o mal:** `bad` 370, `neither` 229, `good` 176.
- **Bajo qué grupo:** `DIS.SORCERY` 411, `OCC.SERVANT` 98, `REL.CONVERSO` 31, `POV.POOR` 31, `GEN.PROCURESS` 29, `OCC.HEALER` 23, `REL.JUDAIZER` 22, `REL.PENANCED` 18, `DIS.BLASPHEMY` 16, `LEG.PRISONER` 14, `REL.JEW` 12, `MOV.FUGITIVE` 6, `HEA.MADNESS` 5, `REL.HERETIC` 5, `MOV.BEGGAR` 3, `LEG.BANISHED` 3, `MOV.VAGRANT` 2, `OCC.SEX_SELLER` 1, `HEA.DISABILITY` 1, `OCC.LAUNDRESS` 1.

## Cómo se decidió el grupo

**No pone a nadie en ningún grupo.** Solo sirve para encontrar las frases.

- Cada frase va bajo los nombres con que su proceso aparta a la persona: judaizante, cristiano nuevo, hechicera, curandera, alcahueta, criado. Otro nombre se añade solo cuando la frase misma habla de ello.
- «Heregia», dicho del delito de Manuel Gil, no lo pone bajo los llamados herejes: esa palabra se guarda para cuando se le llama así.
- «Perro judío», gritado contra el Inquisidor General, va bajo los judíos como grupo, porque el nombre se usa de insulto. Lo mismo «hechiceros», cuando se devuelve a los inquisidores. No dice nada de lo que eran. Las dos lecturas lo habían dejado sin grupo, con la duda escrita; se siguió la regla ya fijada para los insultos.
- Pedir limosna va bajo los pobres. Bajo los mendigos, solo cuando se dice que de eso vivían.
- Encerradas en una cueva por criados del duque no es estar presas: no va bajo los presos.
- «Es un santo», dicho de Juan Rubio, va bajo los criados, y no bajo la hechicería que con eso se niega.
- El capellán, Doña Ana, los testigos, los oficiales y las cosas quedan sin grupo.

## De qué lado está cada voz

Los lotes daban un solo lado a cada voz. En 39 casos la voz habla de un grupo que no es el suyo, o es de un grupo que el lote no decía, y se anota aparte:

- **the first witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **the first witness, not named**, sobre `POV.POOR`: `other`. A witness against the accused, who is not on trial.
- **the first witness, not named**, sobre `DIS.BLASPHEMY`: `other`. A witness against the accused, who is not on trial.
- **the first witness, not named**, sobre `OCC.SERVANT`: `other`. A witness against the accused, who is not on trial.
- **the second witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **the second witness, not named**, sobre `POV.POOR`: `other`. A witness against the accused, who is not on trial.
- **the third witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **the third witness, not named**, sobre `POV.POOR`: `other`. A witness against the accused, who is not on trial.
- **the fourth witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **the sixth witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **the seventh witness, not named**, sobre `DIS.SORCERY`: `other`. A witness against the accused, who is not on trial.
- **Elena de Tordesillas; Juan Rubio**, sobre `DIS.SORCERY`: `own`. The papers set them apart, whoever tells their words.
- **Elena de Tordesillas; Juan Rubio**, sobre `REL.PENANCED`: `own`. The papers set them apart, whoever tells their words.
- **María Sánchez Rosa**, sobre `DIS.SORCERY`: `own`. The papers set her apart, whoever tells her words.
- **María de Tordesillas Alderete**, sobre `DIS.SORCERY`: `own`. Child of a woman whom the papers set apart.
- **María de Tordesillas, her other daughter**, sobre `DIS.SORCERY`: `own`. Child of a woman whom the papers set apart.
- **María de Tordesillas, her other daughter**, sobre `POV.POOR`: `own`. Child of a woman whom the papers set apart.
- **Elena de Tordesillas**, sobre `OCC.SERVANT`: `other`. She speaks of others, or throws the name at others.
- **Elena de Tordesillas**, sobre `DIS.BLASPHEMY`: `other`. She speaks of others, or throws the name at others.
- **Elena de Tordesillas**, sobre `REL.JEW`: `other`. She speaks of others, or throws the name at others.
- **Elena de Tordesillas**, sobre `MOV.BEGGAR`: `other`. She speaks of others, or throws the name at others.
- **Elena de Tordesillas**, sobre `DIS.SORCERY`: `own`. The papers set her apart, whoever tells her words.
- **Elena de Tordesillas**, sobre `OCC.HEALER`: `own`. The papers set her apart, whoever tells her words.
- **María Sánchez de la Rosa; Elena de Tordesillas**, sobre `DIS.SORCERY`: `own`. The papers set them apart, whoever tells their words.
- **María Sánchez de la Rosa; Elena de Tordesillas**, sobre `OCC.HEALER`: `own`. The papers set them apart, whoever tells their words.
- **María Sánchez de la Rosa**, sobre `OCC.SEX_SELLER`: `other`. She speaks of others.
- **María Sánchez de la Rosa**, sobre `DIS.BLASPHEMY`: `other`. She speaks of others.
- **Elena de Tordesillas**, sobre `DIS.SORCERY`: `own`. The papers set her apart, whoever tells her words.
- **Juan Rubio**, sobre `DIS.SORCERY`: `own`. The papers set him apart, whoever tells his words.
- **Juan Rubio**, sobre `OCC.SERVANT`: `own`. The papers set him apart, whoever tells his words.
- **Juan Rubio**, sobre `DIS.BLASPHEMY`: `own`. The papers set him apart, whoever tells his words.
- **Juan Rubio; Elena de Tordesillas**, sobre `DIS.SORCERY`: `own`. The papers set them apart, whoever tells their words.
- **Juan Rubio; Elena de Tordesillas**, sobre `OCC.SERVANT`: `own`. The papers set them apart, whoever tells their words.
- **María Sánchez Rosa; Elena de Tordesillas**, sobre `DIS.SORCERY`: `own`. The papers set them apart, whoever tells their words.
- **Juan Rubio**, sobre `REL.JEW`: `other`. The name is thrown at the inquisitors, and no paper calls the speaker so.
- **Elena de Tordesillas**, sobre `REL.JEW`: `other`. The name is thrown at the inquisitors, and no paper calls the speaker so.
- **Elena de Tordesillas; Juan Rubio**, sobre `REL.JEW`: `other`. The name is thrown at the inquisitors, and no paper calls the speaker so.
- **Juan Rubio; Elena de Tordesillas**, sobre `REL.JEW`: `other`. The name is thrown at the inquisitors, and no paper calls the speaker so.
- **Manuel Gil**, sobre `HEA.MADNESS`: `other`. He speaks of the witnesses.

## Con qué cuidado hay que leerlo

- **Lo que gritaron Elena y Juan Rubio lo cuentan sus acusadores.** Es su voz en boca de otros. Elena niega los insultos ante el tribunal.
- **«Está hechizada por…»** es bueno para Doña Ana, a quien muestra dañada, y malo para quien se nombra. La lista solo guarda lo primero.
- **Los ofrecimientos de María de matar maridos** los cuenta quien declara contra ella. Se leyeron como un plan, sin alabanza ni reproche.
- **«Todos son contra mí»** se juzga como queja de María, y no como ataque a los demás.
- **Una misma frase puede venir varias veces:** el testigo la declara, la ratifica y se lee después sin su nombre. Al contar, es el mismo testimonio.
- **Lo que se dice de una persona no se dice de su grupo.** Solo 14 frases hablan de un grupo entero.
- **El linaje de cristianos viejos,** dicho al responder a la pregunta de costumbre, es `neither`.

## Las 65 respuestas en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| his father, Francisco Gil has confessed to judaísmo | «Confitente de Judaismo» | Bien o mal | neither | bad | neither | It only names the state of his case |
| all his kin are honest people and good Christians | «todos ellos es jente honrada y buenos xpianos» | Poder | beside | self | beside | He speaks of his kin, over whom he has no power |
| his cousin Antonio Rodríguez killed doña Juana de Silva | «es el q(ue) mato a d(oñ)a Ju(an)a de silba» | Bien o mal | bad | neither | bad | It lays a killing on him |
| the gaoler and the steward treated him very well | «le an tratado muy bien» | Poder | asks_power | under | under | They held him, or her, in the gaol |
| the women at the window is bagamundas | «no saue donde Uiuen que Heran bagamundas» | Poder | beside | asks_power | beside | The one spoken of is not on trial |
| Doña Ana Sanz de la Barrera helps Elena with what she can | «la socorriese Como Con efecto lo Hazia Con aquello que podia» | Bien o mal | good | neither | good | She tells of help given |
| Theresa of the tender eyes is bagamunda | «que Hera bagamunda y se llamaua tere sa» | Poder | beside | asks_power | beside | The one spoken of is not on trial |
| Doña Catalina de Ochoa and Doña Ana Sanz de la Barrera help them with what they can | «se la socorria Con lo que se podia» | Bien o mal | good | neither | good | She tells of help given |
| Diego de Burgos, silversmith was a prisoner as a blasphemer | «p(or) blasfemo es tubo preso en la Ynq(uisici)on el d(ic)ho Diego de bur gos» | Bien o mal | bad | neither | neither | A bare fact, told only because it is asked |
| Manuel Fernández Leal, apprentice speaks the truth | «no le Hauian allado Jamas palabra de uerdad en la boca» | Poder | beside | owner | owner | A master speaks of his apprentice |
| Manuel Fernández Leal, apprentice is a rogue and a liar | «Hera Un picaro enbustero» | Poder | beside | owner | owner | A master speaks of his apprentice |
| Manuel Fernández Leal, apprentice asked for money from acquaintances, in the name of his master | «en su nombre pedidoles dinero Y dadoselo» | Poder | beside | owner | owner | A master speaks of his apprentice |
| María Sánchez Rosa is hechicera | «Hechicera Malefica» | Bien o mal | bad | neither | neither | A title on a cover, which only names the case |
| María Sánchez Rosa is a maker of evil | «Hechicera Malefica» | Bien o mal | bad | neither | neither | A title on a cover, which only names the case |
| Elena de Tordesillas is of good birth | «dijo ser prinzipal de sangre» | Poder | asks_power | under | under | He is the servant of the woman he speaks of |
| Elena de Tordesillas is in great need, with two children | «se allaua en estrema nezesidad» | Poder | asks_power | under | under | He is the servant of the woman he speaks of |
| María Sánchez Rosa was given two hundred lashes | «la habian dado duzientos azotes» | Poder | asks_power | beside | beside | She says it to the priest, who decides nothing |
| María Sánchez Rosa was the victim of false testimony | «por vn testimonio que le habian lebanttado» | Poder | asks_power | beside | beside | She says it to the priest, who decides nothing |
| Doña Ana Sanz has been bewitched by Elena | «la tiene echi sada en tanta forma q(ue) no ha tenido ora de salud» | Bien o mal | good | neither | good | The words show her as wronged by somebody |
| fray Francisco Cerdeño told the two women all that was said of them, though it was a secret | «participaua todo, quanto se decian de sus accidentes» | Poder | asks_power | beside | beside | The one spoken of is not on trial |
| what the friar says is a chimera and a trick | «por quimera, y embuste» | Poder | asks_power | beside | beside | The one spoken of is not on trial |
| María Sánchez Rosa is hechicera | «su madre no era echisera» | Poder | beside | under | under | The servant is named first of the two, and serves her house |
| Elena de Tordesillas is a lady with many duties and two children, perishing of want | «estaba peresiendo» | Poder | asks_power | under | under | He is the servant of the woman he speaks of |
| Doña Ana Sanz is bewitched by Juan Rubio | «estaba echiçada por su Criado Juan rubio» | Bien o mal | good | neither | good | The words show her as wronged by somebody |
| fray Francisco Cerdeño came to see ana, with a cloak of charity | «Vino a uerla con Capa de Caridad» | Poder | asks_power | beside | beside | The one spoken of is not on trial |
| María Sánchez Rosa was given two hundred lashes, and put in the galera | «se le dieron Ducientos asotes y la echaron a la Galera» | Bien o mal | bad | neither | bad | A witness who accuses her tells it against her |
| Dominga Peláez is her neighbour, and poor | «por ser su bezina y pobre» | Bien o mal | neither | good | neither | A bare fact: she is a neighbour and poor |
| María Sánchez Rosa was the victim of false testimony | «le aui an lebantado Un testimonio falso» | Poder | beside | under | under | The servant is named first of the two, and serves her house |
| María Sánchez Rosa and Elena de Tordesillas are perishing of want | «estaban peresiendo» | Bien o mal | good | neither | good | Want is given as the excuse for not paying |
| everybody is against her | «todos son contra mi» | Poder | beside | self | self | She speaks of what is done to her |
| everybody is against her | «todos son contra mi» | Bien o mal | bad | good | good | She complains of being persecuted |
| María Sánchez Rosa makes a widow of her, soon and easily | «que eso presto lo aria» | Bien o mal | neither | good | neither | A plan, told without praise or blame |
| a lay brother of San Gil caused her arrest | «Presume ha sido por su culpa» | Poder | asks_power | beside | beside | The one spoken of is not on trial |
| the tailor, husband of María Froquela looks for his wife, to kill her | «su Marido la an daba buscando para Matarla» | Bien o mal | neither | bad | bad | He is said to be looking for her to kill her |
| María Sánchez Rosa keeps her in her house | «la Guardaba En su Casa» | Bien o mal | good | neither | neither | A bare fact |
| Doña Ana Sanz is bewitched with great malice | «esta echisada y muy malisiosamente» | Bien o mal | good | neither | good | The words show her as wronged by somebody |
| the household threatens María Sánchez Rosa and Elena de Tordesillas | «amenazarlas para que diesen mo do» | Bien o mal | neither | bad | neither | The threat is told, and nobody is judged in it |
| María Sánchez Rosa is hechicera embustera | «por enbustera echizera» | Bien o mal | bad | neither | neither | He only repeats the ground of the arrest |
| the case has something of sorcery and superstition | «pue de hauer alguna Cosa que toque a echi zerias» | Bien o mal | bad | neither | bad | He sees sorcery in it |
| the sick woman cries out for justice to God, for on earth it is not done | «esta Clamando a boces pi diendo a Dios justicia» | Poder | asks_power | beside | beside | The one spoken of is not on trial |
| Elena de Tordesillas is noble, of good birth, a widow, in extreme need with two children | «era prin cipal noble y Viuda» | Poder | asks_power | under | under | He is the servant of the woman he speaks of |
| María Sánchez Rosa was the victim of false testimony | «Un testimonio falso q(ue) la auian lebantado» | Poder | asks_power | beside | beside | She says it to the priest, who decides nothing |
| everybody is against her | «todos eran contra ella» | Poder | beside | self | self | She speaks of what is done to her |
| everybody is against her | «todos eran contra ella» | Bien o mal | bad | good | good | She complains of being persecuted |
| María Sánchez Rosa makes a widow of her easily | «con facilidad lo dispondria» | Bien o mal | neither | good | neither | A plan, told without praise or blame |
| number 20 is powder of raw antimony, used in medicine, very harmful if taken by the mouth | «podian Ser muy dañossos a qual quiera Perssona» | Bien o mal | bad | neither | neither | An expert describes a medicine |
| most of the things are useful in medicine, as the apothecary says | «sean vtiles en la medicina para fines medicinales» | Bien o mal | good | neither | good | The things of the women are called useful |
| she was the devil in the shape of a woman, as they thought | «no podia ser sino el demonio en figura de mujer» | Bien o mal | bad | neither | neither | They tell what they thought they saw |
| two persons saw on the way a demon in the shape of a woman | «Vieron en el camino un De monio en figura de muger» | Bien o mal | bad | neither | neither | They tell what they thought they saw |
| María Sánchez Rosa was arrested by the Inquisition, as a healer | «pressa por el s(an)to off(ici)o en Madrid» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| María Sánchez Rosa was given two hundred lashes through the streets | «fue Castigada dando le ducientos azotes por las Calles» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| María Sánchez Rosa cures the French disease and other pains with horse fat and ointment | «tenia alg(un)os remedios p(ar)a Curar a alg(un)as personas de humores galicos» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| Elena de Tordesillas was charged with tricks and sorcery | «le ymputaron algunos embustes y echicerias» | Bien o mal | bad | neither | neither | The witness says that others laid it on her |
| María de la Concepción makes many cures | «sabian hacia muchas Curas» | Bien o mal | neither | good | good | She is named as somebody who can cure |
| the gaoler and the steward do their work well and faithfully | «han Ussado bien y fielm(en)te sus of(ici)os» | Poder | under | asks_power | under | They held him, or her, in the gaol |
| Doña Ana Sanz de la Barrera and Don Juan de Ochoa Butrón y Múxica gave them what they could | «la davan lo que podian» | Poder | decides | tells | tells | The question only sets the scene: nothing is decided on the person spoken of |
| María Sánchez Rosa was very ill and out of her mind in the galera | «por allarse muy enferma Y privada del Juizio» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| Doña Ana Sanz de la Barrera fell ill from that day | «la d(ic)ha Doña Ana Sanz Cayo mala Con muchos» | Poder | decides | tells | tells | The question only sets the scene: nothing is decided on the person spoken of |
| María Sánchez Rosa made with them many cures, before the Inquisition arrested her | «a echo muchas Curas antes de ser presa» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| María Sánchez Rosa made with them many cures, before the Inquisition arrested her | «a echo muchas Curas antes de ser presa» | Bien o mal | neither | good | good | She is named as somebody who can cure |
| Doña Ana Sanz de la Barrera walked about well, and fell in pain again when Elena spoke in anger | «se Cayo En el suelo la d(ic)ha Doña Ana Sanz» | Poder | decides | tells | tells | The question only sets the scene: nothing is decided on the person spoken of |
| Dominga Peláez de Castro had the lumps again when she told them not to come and see her | «la bolbieron a salir d(ic)hos Bultos» | Poder | decides | tells | tells | The question only sets the scene: nothing is decided on the person spoken of |
| María Sánchez Rosa cured a chaplain of Santa Cruz | «Curo a Vn capellan» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| Christóbal de León came with friends to breakfast and play cards, lawfully | «esto Era licitam(en)te» | Poder | asks_power | beside | asks_power | She testifies before the judge or the court, which decides |
| Diego de Burgos was taken to the Inquisition as a blasphemer and swearer | «le llevaron a la Ynqq(uisici)on por Blasfemo y Jurador» | Bien o mal | bad | neither | neither | A bare fact, told only because it is asked |

## Las 189 frases sin grupo

| De quién hablan | Palabras | Frase |
| --- | --- | --- |
| the translation | «esta bien y fielmente» | `SC-b987bd8e9287` |
| Pedro de Moraes | «con el celo que tiene de el serbicio de dios» | `SC-c579aa26465f` |
| Luis Vaz de Oliveira | «estamos enfadados porque an preso a Manuel gil» | `SC-f5cb070430c9` |
| doña Juana de Silva | «aquel demonio de muger» | `SC-b5256005c578` |
| Manuel Fernández Laínez | «es este mercader» | `SC-58c58c8d3102` |
| Manuel Fernández Laínez | «me ha hecho andar bariando y negando la verd(ad)» | `SC-1a8befb66bd6` |
| Manuel Fernández Laínez | «yo no entendi q(ue) en todo esto q(ue) hiçe cometia ningun delito» | `SC-0d57ffb8ff1c` |
| the inquisitors | «vse con migo de misericor dia por las cinco llagas» | `SC-61b70abb2b1a` |
| Antonio Rodríguez Gradia | «se temia le hiçiesse algun daño» | `SC-79897181a224` |
| Francisco Rodríguez Méndez | «temia le prendiesen a el en lugar de su hermano» | `SC-faaef0e0486f` |
| Manuel Fernández Laínez | «la encubria en mu chas partes» | `SC-a6236e22ea1e` |
| the witnesses | «todo es testimonio y se lo lebantan» | `SC-b7495541253e` |
| his enemies | «por odio y falsam(en)te. abran jurado contra mi» | `SC-5483b4817030` |
| Antonio Pérez | «honbre de tan buen seso» | `SC-36c8f4ab9e71` |
| the gaoler and the steward | «le an tratado muy bien» | `SC-0dd433773752` |
| Doña Ana Sanz de la Barrera | «se allaua Con muchos dolores y muy postrada» | `SC-86cca2613b77` |
| Doña Ana Sanz de la Barrera | «estubo muy apretada de Calidad que se entendio Hubiese muerto» | `SC-2671ab91388f` |
| Doña Ana Sanz de la Barrera | «se estaua muriendo sin Remedio» | `SC-a3061b6e1bd5` |
| Doña Ana Sanz de la Barrera | «paso muy mala noche» | `SC-75579eb7d140` |
| Doña Ana Sanz de la Barrera and Juan de Ochoa, chaplain and Manuel de Mauleón, student | «estubieron muy malos» | `SC-f5c7d089c3b3` |
| Dominga Peláez | «teniendo la t(estig)o Casa de posadas en la Calle de los maxa deritos» | `SC-44513d877a1e` |
| Dominga Peláez | «la salieron Unos bultos muy Grandes en la Caueza y en el pecho» | `SC-83091f0c83b2` |
| Dominga Peláez | «allandose la testigo aflixida p(or) estar el d(ic)ho su marido ausente» | `SC-d513fc477d65` |
| Dominga Peláez | «la boluieron a salir los mesmos bultos» | `SC-958d9a826ee0` |
| Dominga Peláez | «la t(estig)o tenia muy poco Caudal para Curarla» | `SC-ed4065720bee` |
| Dominga Peláez | «que Hera muy delica da Y escrupulosa» | `SC-f509e03ec112` |
| Doña Ana Sanz de la Barrera | «la socorriese Como Con efecto lo Hazia Con aquello que podia» | `SC-9f2741b10724` |
| Doña Ana Sanz de la Barrera and Juan de Ochoa, chaplain and Doña Catalina de Ochoa | «se quedaron todos atemorizados» | `SC-1a87fe6ccc1c` |
| Doña Ana Sanz de la Barrera | «la empezo a dar a la t(estig)o Una gran sed Dolor de Caueza» | `SC-cf7197be5d10` |
| Juan de Ochoa, chaplain | «dijo Jesus Haziendo la señal de la Cruz» | `SC-7f10eabed87c` |
| others | «lo que pue de la maliçia porque estamos aqui no sotras dizen que Ya Usted esta buena» | `SC-77798db522c4` |
| Doña Catalina de Ochoa and Doña Ana Sanz de la Barrera | «se la socorria Con lo que se podia» | `SC-e2220dd2ceac` |
| Doña Ana Sanz de la Barrera | «la d(ic)ha Doña Ana Sanz Cayo mala dandola muchos dolores» | `SC-4b1e430249b0` |
| Doña Ana Sanz de la Barrera and Juan de Ochoa, chaplain and Doña Catalina de Ochoa | «quedaron todos muy atemorizados» | `SC-6de57e9f60fe` |
| Doña Ana Sanz de la Barrera | «se moria de Dolores Y de sed» | `SC-7ea98440ef3b` |
| others | «lo que podia la malizia que porque ellas esta uan alli dezian que Ya estaba buena» | `SC-5beedab877ae` |
| a friar of San Gil | «Un Relixioso de S(a)n Jil que este a bisto muchas Uezes las lleuaua Alguna limosna» | `SC-4daf63bc5870` |
| a friar of San Gil | «Un Relixioso de S(a)n Jil que este la traia Alguna limosna de pan» | `SC-4c8fb89bfe03` |
| a friar of San Gil | «las Socorria Con Alguna limosna de pan Un Relixioso de S(a)n Jil» | `SC-b022f7ee7a6c` |
| a cat as big as a ram | «se les aparezio en el marco de Una bentana de ella Un Gato de el tamaño de Un Carnero» | `SC-1e5cf861ecdb` |
| Juan de Ochoa, chaplain | «la Hauia echo Algunos agasajos dandola de Comer» | `SC-41e4f197bef5` |
| Juan de Ochoa, chaplain | «Hera muy buen Sazerdote» | `SC-a8743c37a757` |
| Doña Ana Sanz de la Barrera | «Una Gran Sed dolor de Caueza» | `SC-ddcbaa39c4c8` |
| Juan de Ochoa, chaplain | «Casa Ha ziendo la desecha agasajando a la Confesan te» | `SC-c5b176f82eab` |
| Juan de Ochoa, chaplain | «de Venganza desto la a echo prender» | `SC-1e3970c930ea` |
| Juan de Ochoa, chaplain | «fomentado las estos testim(oni)os» | `SC-e1ed67008757` |
| the household | «Conjurarla por si tenia los malos en el Cuerpo» | `SC-4aafef558dc7` |
| Juan de Ochoa, chaplain | «por bengarse de la Confesante Y su Hija» | `SC-3173105946e2` |
| Juan de Ochoa, chaplain | «todos son testim(oni)os que la a le bantado el d(ic)ho Don Ju(an) de ochoa» | `SC-b6374c2310cd` |
| Diego de Burgos, silversmith | «Usa ua de ellos su Yerno Diego de burgos que Hera platero» | `SC-05fa5caf0d3a` |
| Dominga Peláez | «La boluio a dar los mesmos accidentes» | `SC-0e420a6ae7c5` |
| Manuel Fernández Leal, apprentice | «no le Hauian allado Jamas palabra de uerdad en la boca» | `SC-205e9ea60fa2` |
| Manuel Fernández Leal, apprentice | «Hera Un picaro enbustero» | `SC-f2edd7416df5` |
| Manuel Fernández Leal, apprentice | «en su nombre pedidoles dinero Y dadoselo» | `SC-8a1f825d1164` |
| Juan de Armunia, apothecary | «Persona de toda abilidad y Conciencia» | `SC-a4e9c7a18edf` |
| Doña Ana Sanz | «en ferma de Cuidado, de hechizos» | `SC-bd76498d34ca` |
| Juan de Ochoa, priest | «me allo mue rto» | `SC-248e7a3bfe98` |
| the household | «lo hizieron por algunos dias» | `SC-4a8f0d43c87e` |
| Juan de Ochoa, priest | «con lo que pudo la socorrio» | `SC-1c448f9f6e31` |
| Doña Ana Sanz | «se enpezo a senttir de mala disposizion» | `SC-9a3e6165492f` |
| Juan de Ochoa, priest | «le Causaron grandes dolores de vien ttre» | `SC-cd67cac09a85` |
| the witnesses against María | «los testigos que habian dicho Conttra ella se lo habian de pagar» | `SC-ed57bc953cfb` |
| Christóbal de León, surgeon | «se ausento de esta Corte y andubo en el Andalucia» | `SC-46a989c99655` |
| Doña Ana Sanz | «la tiene echi sada en tanta forma q(ue) no ha tenido ora de salud» | `SC-e41eb6e64110` |
| Doña Ana Sanz | «se ba secando» | `SC-790b8de9016a` |
| Juan de Ochoa, priest and Doña Ana Sanz | «an sentido muchos dolores Con gran beemençia» | `SC-8519d3499a67` |
| she | «no podia ser sino el demonio» | `SC-60b16f3c2707` |
| Doña Ana Sanz | «asta quedarse sin sentido ni pulsos» | `SC-7b8d2516b1d4` |
| Juan de Ochoa, priest | «de su mal proçeder» | `SC-9bd0d496caa6` |
| Juan de Ochoa, priest | «cerca de Vn mes por modo de limosna» | `SC-ee6aec47282a` |
| Doña Ana Sanz | «biendole. se quedo desmayada» | `SC-2c404ef8923b` |
| Juan de Ochoa, priest | «diciendo Jesus repetidas beces» | `SC-7519e9385673` |
| Juan de Ochoa, priest and Doña Ana Sanz and Doña Catalina de Ochoa | «con gran pauor Y miedo» | `SC-ab5b5092a153` |
| Juan de Ochoa, priest and Doña Ana Sanz and Doña Catalina de Ochoa | «que estan asustados» | `SC-482d6450312d` |
| Doña Ana Sanz | «estaua echiçada» | `SC-4e749ea89dbd` |
| Christóbal de León, surgeon | «se Vyo de esta Villa» | `SC-75fe5653d596` |
| the Inquisitor General | «metido en los Yn fiernos» | `SC-6e50d23f62b3` |
| the false witnesses | «se lo auian de Pagar los testigos falsos» | `SC-22f21bad84cc` |
| fray Francisco Cerdeño | «participaua todo, quanto se decian de sus accidentes» | `SC-ab28a5241183` |
| what the friar says | «por quimera, y embuste» | `SC-054c6492fa6f` |
| Doña Ana Sanz | «en serbicio y Compañia de D(o)n Ju(an) de ochoa» | `SC-8645bbe28e23` |
| Juan de Ochoa, priest | «lo hisa muy larga mente» | `SC-76476683ef40` |
| Juan de Ochoa, priest and Doña Catalina de Ochoa and Doña Ana Sanz | «dexo a los tres casi sin aliento» | `SC-f682fa9a5d52` |
| the demon | «arredro bayas de Monio» | `SC-3c1442771956` |
| Doña Ana Sanz and Juan de Ochoa, priest and Doña Catalina de Ochoa | «se las abia de pagar» | `SC-d5612435221e` |
| Doña Ana Sanz | «todo su cuerpo estremese» | `SC-ecb3576b319a` |
| Doña Ana Sanz | «estaua echiçada» | `SC-0fd29b4fde86` |
| the household | «por auer dado de Comer» | `SC-2b1eedf4d5af` |
| Doña Ana Sanz | «Con bi ba fee En su dibina Mag(esta)d» | `SC-9bae8d2650da` |
| Doña Ana Sanz | «se la hauia de pagar» | `SC-0ec2784ecc65` |
| the inquisitors and officers | «Vn atto de ladrones» | `SC-48a923da76f7` |
| Doña Ana Sanz | «la ocasionaron Vna Gran Congoxa» | `SC-c8c6ce58e449` |
| Juan de Ochoa, priest | «su Hermano executo muy larga mente» | `SC-2a4577a2cca8` |
| all who swore against María | «se lo abian de pagar» | `SC-16c4c6e45ded` |
| Doña Ana Sanz | «padesiendo de echisos lo q(ue) no es Creyble» | `SC-5e5d70891a86` |
| Doña Ana Sanz | «luego al punto la bolvieron los dolores mas ecçesiuos» | `SC-5f12e404f7c1` |
| Doña Ana Sanz | «estaba echiçada por su Criado Juan rubio» | `SC-ddbabb537d1e` |
| Juan de Ochoa, priest and Doña Ana Sanz and Doña Catalina de Ochoa | «Vstedes nos an echo mucho bien» | `SC-8b5cfd943ed1` |
| Doña Ana Sanz | «la dio Vn acçidente» | `SC-d60415543296` |
| the inquisitors and officers | «Vn ato de ladrones» | `SC-26cf86c1a549` |
| the witnesses against María | «Contra d(ic)ha Rosa su ama eran falssos» | `SC-80f6bcbf9138` |
| fray Francisco Cerdeño | «Vino a uerla con Capa de Caridad» | `SC-71e217a68807` |
| Dominga Peláez | «benian a su Cassa los agasagaba» | `SC-efa548433647` |
| the officers of justice | «le llebaron mas de quarenta Ducados» | `SC-4e6ae2b660c1` |
| Dominga Peláez | «le sobrebini eron Unos dolores y baydos de Cabesa» | `SC-ccafe4c10116` |
| Dominga Peláez | «fue presiso desacomo darse como al presente lo esta» | `SC-11b7526b8983` |
| Dominga Peláez | «por ser su bezina y pobre» | `SC-99bdcc0f336d` |
| all who spoke against María | «se la abian de pagar luego q(ue) saliera de la Galera» | `SC-fbcdb14d02ae` |
| all who swore and pursued | «se las abian de pagar en saliendo de la Galera» | `SC-24877f336067` |
| Dominga Peláez | «buscar mi bida honrrada mente» | `SC-af7f7fd7c40f` |
| Dominga Peláez | «aunq(ue) fuera contra la madre q(ue) me pario» | `SC-74dc01af0076` |
| a lay brother of San Gil | «Presume ha sido por su culpa» | `SC-3823ddc50303` |
| the tailor, husband of María Froquela | «su Marido la an daba buscando para Matarla» | `SC-c2fbf18c395e` |
| Doña Ana Sanz | «esta echisada y muy malisiosamente» | `SC-ecb0c6ef9f00` |
| Dominga Peláez | «tocada de maleficios» | `SC-3a88278600d1` |
| Dominga Peláez | «me estoy muriendo» | `SC-0aa22ac40059` |
| Doña Ana Sanz | «contaminado de m(ucho)s asidentes y dolores» | `SC-a9f32f5bdc7e` |
| Doña Ana Sanz | «si no esta echisada nos parese q(ue) lo esta» | `SC-5cdd5f92a110` |
| Eufrasio Diego de Aumada, clerk | «oficial, de la pluma» | `SC-b5922ab06f0d` |
| Doña Ana Sanz | «padece excesibos dolores» | `SC-62d4fc5c8c68` |
| the woman | «sera el enemigo en figura de muger» | `SC-e461419d4932` |
| Francisco Gil, clerk | «oficial de la Pluma en el oficio de Anttonio de Mendoza» | `SC-e631f6200032` |
| Fernando Ximénez, lackey | «Lacayo, q(ue) dixo s(e)r Del Duque de Osuna» | `SC-09bc6682f610` |
| Doña Ana Sanz | «parecia se moria» | `SC-c4be1946ea18` |
| Fernando Ximénez, lackey | «por Ver si las suso d(ic)has continuauan sus embustes» | `SC-44cf5923d6d7` |
| Doña Ana Sanz | «se moria sin remedio» | `SC-05c3f0984ee3` |
| the house of Ochoa | «p(ar)a algunas limosnas que alli se la izieron» | `SC-e890f7306148` |
| María de Tordesillas, her other daughter | «se de satisfazion de mi credito» | `SC-789199a6cbd7` |
| Juan de Ochoa, priest | «solia hazer algunas limosnas» | `SC-915c7eeda0a4` |
| the sister of Ochoa | «Caio enferma la herm(an)a» | `SC-5f26e686d210` |
| Juan de Ochoa, priest and Doña Catalina de Ochoa | «se la auian de pagar» | `SC-620372b66daa` |
| a person of his house | «se alla hechizada en la cama» | `SC-2082f294b73d` |
| Juan de Ochoa, priest | «con un poco de in dustria las a, atraido a su cassa» | `SC-1b5318bc7caf` |
| Juan de Ochoa, priest and Doña Ana Sanz and Doña Catalina de Ochoa | «se juz gaban por muertos» | `SC-be93cf57f8e1` |
| Juan de Ochoa, priest | «allo muerto de ses perado» | `SC-d39397461617` |
| Juan de Ochoa, priest | «no allar justicia» | `SC-6e362e63780c` |
| the sick woman | «esta Clamando a boces pi diendo a Dios justicia» | `SC-009d3cfb6ea1` |
| Domingo Pernas, inquisitor | «sse con padez ca deste pobre sacer dote» | `SC-30eadc12af1d` |
| Juan de Ochoa, priest | «la socorrio con lo que pudo» | `SC-2b78fed72c4f` |
| Doña Ana Sanz | «llego a hallarse mortal» | `SC-277b4bfbd2f1` |
| Juan de Ochoa, priest | «grandes dolores de Vientre» | `SC-9f774c5a4fa9` |
| one of the sick women | «se halla seca como Un palo» | `SC-07125446895b` |
| the witnesses against María, and some others, | «se lo auian de pagar» | `SC-7ac23735b29d` |
| the cat | «es claramente echo majico, diabolico prestijioso» | `SC-dd245d2901bc` |
| number 20 | «podian Ser muy dañossos a qual quiera Perssona» | `SC-6bf7654285d2` |
| Dominga Peláez | «temiendo otros maiores» | `SC-4c61fd2f3b28` |
| Juan de Ochoa, priest and Doña Ana Sanz and Doña Catalina de Ochoa | «padecido mui grandes dolores tres personas» | `SC-7221413171b8` |
| the sick woman | «la puso casi a pique de morirse» | `SC-f09de7444927` |
| she | «no podia ser sino el demonio en figura de mujer» | `SC-212e912637c0` |
| Dominga Peláez | «le ha ocasionado todos sus daños y trauaxos» | `SC-d97390d6b9d9` |
| the illness | «el mal que tenia d(ic)ha enferma era un Canzer» | `SC-755faeb1c290` |
| Baltasar de Aris, lawyer | «bien Y fielm(en)te Y con todo cuidado» | `SC-20d2e5ac7e78` |
| the sick | «se aumentaron los dolores» | `SC-249c017fa2b5` |
| certain persons | «les causo orror y miedo» | `SC-9cb0155f07f2` |
| two persons | «Vieron en el camino un De monio en figura de muger» | `SC-bc7d8d9c9808` |
| the sick woman | «se le auian aumentado los dolores» | `SC-3ec556e6d71f` |
| all who swore against María | «se la pagarian quantos testigos Juraron» | `SC-9ced168cb75f` |
| the illness of Doña Catalina | «la calidad de la enfermedad q(ue) era vn cancro» | `SC-1cc8055c4f46` |
| Simón de Andrade | «Solo lleba dos Camisas I Cal zonzillos» | `SC-f2fdcc199397` |
| the churchman | «la Socorrio Con lo que pudo» | `SC-a6f23588f29f` |
| Don Juan de Ochoa Butrón y Múxica | «algun falso testim(oni)o» | `SC-7f73d7ae33e5` |
| a churchman | «la socorrio, y continuo por m(ucho)s dias» | `SC-63c4e8f40867` |
| the Inquisition | «el S(an)to off(ici)o castigava con razon, y piedad» | `SC-c41963b3c7fa` |
| the three persons | «casi sin aliento» | `SC-86f4e49dc726` |
| Don Juan de Ochoa Butrón y Múxica | «es su enemigo» | `SC-2afaab10688a` |
| Baltasar de Aris, lawyer | «vien y fielm(en)te y con todo cuidado y dilix(enci)a defendera» | `SC-6c9450b28b93` |
| the sick woman | «se empezo a sentir de mala disposicion» | `SC-7be3392fa54b` |
| the people of the house | «atemorizo a los de la cassa» | `SC-4e79cffff570` |
| the judges | «moderar con equi– dad y misericordia» | `SC-6f2231620c84` |
| the gaoler and the steward | «han Ussado bien y fielm(en)te sus of(ici)os» | `SC-2ce4613cf8fe` |
| María de Tordesillas Alderete | «padeze dandola alg(uno)s, Valdones» | `SC-91e3290c3505` |
| those who taunt her | «personas poco temerosas de Dios» | `SC-a85013f53c1e` |
| Doña Ana Sanz de la Barrera and Don Juan de Ochoa Butrón y Múxica | «la davan lo que podian» | `SC-dd3325a41ee9` |
| Doña Ana Sanz de la Barrera | «la d(ic)ha Doña Ana Sanz Cayo mala Con muchos» | `SC-c1d1b81bba57` |
| Doña Ana Sanz de la Barrera | «la bio Con muy mala Color» | `SC-69efcb52e007` |
| Don Juan de Ochoa Butrón y Múxica | «fulano soraña por tener le En mala opinion» | `SC-6cecabe64d45` |
| Doña Ana Sanz de la Barrera | «se allava Con Vna purgaz(io)n por atras y por delante» | `SC-90b1c64d2062` |
| two men | «salieron de la Cozina Dos Hombres Cada Vno Con Vn Alcabuz» | `SC-4179729a45a6` |
| Don Juan de Ochoa Butrón y Múxica | «Haz(ien)do la desecha» | `SC-78a8c70e376c` |
| Don Juan de Ochoa Butrón y Múxica | «por Ven ganza de esto» | `SC-bf244176133e` |
| Don Juan de Ochoa Butrón y Múxica | «los testim(oni)o[s]. Y falsedades» | `SC-6639a2c7d4e7` |
| Doña Ana Sanz de la Barrera | «se Cayo En el suelo la d(ic)ha Doña Ana Sanz» | `SC-82809baf5134` |
| Doña Catalina de Ochoa | «dio diferentes puñadas a la Confesante Y a su madre» | `SC-3957de608dd6` |
| Doña Catalina de Ochoa | «ella mesma se matara Con d(ic)ho Alcabuz» | `SC-6a3758ed6683` |
| Juan de Tordesillas Alderete | «su Padre era tan curiosso que qualquiera Cosa sentaba» | `SC-3a214b5433af` |
| Dominga Peláez de Castro | «la bolbieron a salir d(ic)hos Bultos» | `SC-10bb74feae39` |
| Christóbal de León | «esto Era licitam(en)te» | `SC-b1e42f1f7300` |
| Diego de Burgos | «la consumio y gasto muchas Can(tidad)es» | `SC-b5449bc80410` |
| Diego de Burgos | «sin querer travaJar» | `SC-770c491f9069` |
