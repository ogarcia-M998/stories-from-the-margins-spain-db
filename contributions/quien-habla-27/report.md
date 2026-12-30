# Quién habla bien o mal, y bajo qué grupo va cada frase: ocho procesos de Toledo

- **Hecho por:** claude-opus-5-6, 30 de diciembre de 2026
- **De dónde sale:** de ocho procesos ya descompuestos: [Francisco de Córdoba](../toledo-francisco-de-cordoba-berberisco-1593-1597-01/report.md) (46 frases), [Gregoria de Alfonso Pata](../toledo-gregoria-de-alfonso-pata-1779-01/report.md) (30 frases), [Isabel María de Montoya](../toledo-isabel-maria-de-montoya-gitana-1671-01/report.md) (118 frases), [Isabel Martínez](../toledo-isabel-martinez-hechicera-madrid-1598-01/report.md) (77 frases), [Juan Francés, «Mesonero»](../toledo-juan-frances-mesonero-1560-01/report.md) (36 frases), [María de la Cruz](../toledo-maria-de-la-cruz-alcala-1631-01/report.md) (10 frases), [Nicolás de la Viña](../toledo-nicolas-de-la-vina-madrid-1643-01/report.md) (171 frases), [Tomé García](../toledo-tome-garcia-mendigo-1671-01/report.md) (250 frases). No se abrió ningún documento nuevo. Las voces ya venían en esos lotes
- **Las reglas** son las de [quien-habla-19](../quien-habla-19/report.md), [quien-habla-20](../quien-habla-20/report.md) y [quien-habla-25](../quien-habla-25/report.md)

## Lo que hay

- **738 frases juzgadas,** cada una por dos lecturas de inteligencia artificial, sin que una viera la otra. Coinciden en el poder en 726 y en bien o mal en 697. En 24 frases no pusieron los mismos nombres. Las dos son del mismo modelo, y por eso coinciden más de lo que coincidirían dos personas.
- **615 frases colocadas** bajo un grupo, en 925 filas. Las otras 123 hablan de testigos, amos, vecinos u oficiales, a quienes el papel no aparta.

## Lo que queda

- **Desde dónde hablan:** `self` 276, `asks_power` 242, `beside` 129, `decides` 41, `tells` 39, `under` 6, `not_stated` 4, `owner` 1.
- **Bien o mal:** `neither` 295, `bad` 264, `good` 179.
- **Bajo qué grupo:** `MOV.BEGGAR` 219, `DIS.SORCERY` 143, `ORI.MULATO` 133, `DIS.BLASPHEMY` 97, `COM.GITANO` 92, `POV.POOR` 44, `LEG.FOREIGNER` 34, `REL.HERETIC` 28, `ORI.BERBERISCO` 22, `LEG.PRISONER` 20, `LEG.ENSLAVED` 15, `HEA.SIMPLE` 15, `HEA.MADNESS` 10, `DIS.ALUMBRADO` 8, `REL.MUSLIM` 7, `OCC.HEALER` 6, `ORI.NEGRO` 4, `LEG.FREED` 3, `MOV.ITINERANT` 3, `MOV.FUGITIVE` 3, `HEA.DISABILITY` 3, `REL.PROTESTANT` 2, `DIS.REBEL` 2, `HEA.HOSPITALISED` 1, `OCC.LIVESTOCK_DEALER` 1, `REL.PENANCED` 1, `POV.ORPHAN` 1, `MOV.VAGRANT` 1, `OCC.SERVANT` 1, `LEG.BANISHED` 1, `HEA.BUBAS` 1, `OCC.SOLDIER` 1, `OCC.SALUDADOR` 1, `REL.RENEGADE` 1, `OCC.SHEPHERD` 1.

## Cómo se decidió el grupo

**No pone a nadie en ningún grupo.** Solo sirve para encontrar las frases.

- Cada frase va bajo los nombres con que su proceso aparta a la persona: mendigo, mulato, gitana, francés, berberisco, hechicera. Otro nombre se añade solo cuando la frase misma habla de ello.
- «Iluso» en la carpeta va también bajo los alumbrados y «ignorante» bajo la gente llamada simple. Los mareos y «malo el meollo de la cabeza» no van bajo la locura, porque nadie dice que perdiera el juicio. Los «frenesines», sí.
- «Contra la fe», en el proceso de Isabel María, va bajo la hechicería, de la que se la acusa. La palabra hereje no está en esas frases.
- «Le mandó guardar las yeguas» no lo hace pastor: guarda yeguas y no ganado.
- «Pecado nefando», dicho de otros presos de la cárcel, va solo bajo los presos cuando la frase habla de la prisión. El proceso no los aparta por eso.
- La clienta, el enfermo, el testigo y el vecino quedan sin grupo.

## De qué lado está cada voz

Los lotes daban un solo lado a cada voz. En 14 casos la voz habla de un grupo que no es el suyo, o es de un grupo que el lote no decía, y se anota aparte:

- **María Pérez**, sobre `COM.GITANO`: `other`. She is a witness and no paper calls her gitana.
- **María Pérez**, sobre `DIS.SORCERY`: `other`. She is a witness against the accused and is not on trial.
- **Isabel Pérez**, sobre `COM.GITANO`: `other`. She is a witness and no paper calls her gitana.
- **Isabel Pérez**, sobre `DIS.SORCERY`: `other`. She is a witness against the accused and is not on trial.
- **Teresa Suárez**, sobre `COM.GITANO`: `other`. She is a witness and no paper calls her gitana.
- **Teresa Suárez**, sobre `DIS.SORCERY`: `other`. She is a witness against the accused and is not on trial.
- **María Vázquez**, sobre `COM.GITANO`: `other`. She is a witness and no paper calls her gitana.
- **María Vázquez**, sobre `DIS.SORCERY`: `other`. She is a witness against the accused and is not on trial.
- **María de Vergara**, sobre `ORI.MULATO`: `other`. She speaks of her maid.
- **María de Vergara**, sobre `OCC.SERVANT`: `other`. She speaks of her maid.
- **Juana, the maid**, sobre `DIS.SORCERY`: `other`. She is a witness and is not on trial.
- **María Carrillo**, sobre `DIS.SORCERY`: `own`. She is arrested for the same spells.
- **Isabel Martínez**, sobre `HEA.BUBAS`: `other`. She speaks of the illness of another.
- **Thome Garcia**, sobre `HEA.DISABILITY`: `other`. He speaks of a woman he knew in the hospital.

## Con qué cuidado hay que leerlo

- **«Solo eran enredos»** se leyó como defensa (`good`) cuando Isabel María admite la trampa para negar la hechicería. «Todo era embuste», de Isabel Martínez, dice casi lo mismo sin «solo», y las dos lecturas pusieron `neither`. La diferencia es pequeña y conviene no apoyar nada en ella.
- **«Le engañó el diablo»** es malo para el diablo, y a la vez excusa a Francisco de Córdoba. Esas frases no van bajo ningún grupo.
- **Las blasfemias que un testigo repite** se juzgan como palabras de quien las dijo (`self`), no como ataque del testigo.
- **Una misma frase puede venir varias veces:** el testigo la declara, la ratifica y se lee después sin su nombre. Al contar, es el mismo testimonio.
- **Lo que se dice de una persona no se dice de su grupo.** Solo 11 frases hablan de un grupo entero.
- **El linaje de cristianos viejos,** dicho al responder a la pregunta de costumbre, es `neither`.

## Las 53 respuestas en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| the witness is false in all | «el testigo es falso En todo» | Poder | beside | asks_power | beside | The one spoken of is a witness and not on trial |
| the women harm the sick man | «no le hiçiesen. mas / mal Las mugeres» | Poder | tells | beside | beside | He speaks of the women of the place, over whom he has no power |
| Gregoria de Alfonso Pata, or Fernández Tardío is said to be the one who caused the spells | «se dice causadora delos Echizos» | Bien o mal | bad | neither | bad | The question repeats the charge against her |
| Sinforiano Gómez Manzano eats his nails until she is paid | «se ha de comer el que declara las uñas» | Bien o mal | bad | neither | bad | A threat full of scorn |
| Sinforiano Gómez Manzano and María González, wife of Sinforiano spent all they had on curing him | «hemos gastado lo que teniamos en curarlo» | Bien o mal | neither | good | neither | A bare fact on what the cure cost |
| Sinforiano Gómez Manzano eats his nails | «que se coma las uñas» | Bien o mal | bad | neither | bad | A threat full of scorn |
| María Pérez repeats the words about God and the souls in purgatory | «quando decia Cosas de dios y de llamar las animas de purgatorio lo decia» | Bien o mal | good | neither | good | She says it to clear herself: she only repeated the pious words |
| Ysabel Maria de Montoya has sinned  | «ella era la que lo auia pecado» | Bien o mal | bad | neither | bad | She calls what she did a sin |
| Teresa Suárez drags herself lower than the snake | «te beras mas arrastra da que la Culebra» | Bien o mal | neither | bad | bad | The image lowers the woman threatened |
| her family is of a lineage of Old Christians | «son de casta y generacion de christianos viexos» | Bien o mal | neither | good | neither | It answers the usual question on lineage |
| Ysabel Maria de Montoya did these tricks to earn four sad reales | «para ganar tristes quatro reales» | Bien o mal | neither | good | good | She gives her need as an excuse |
| Ysabel Maria de Montoya wanted only to take and fish something from the woman | «hera solo el quitar y pescar algo a la d(ic)ha Muger» | Bien o mal | neither | good | good | She admits the lesser fault to deny the greater, as in the other phrases with "solo" |
| Ysabel Maria de Montoya aims only at the money | «esta solo atirado a el dinero» | Bien o mal | neither | good | good | She admits the lesser fault to deny the greater, as in the other phrases with "solo" |
| María de Vergara and María Carrillo and Isabel Martínez slept together and cast a spell on a scapular | «dormido una noche con Ella y hecho un conJuro sobre un esca pulario» | Poder | under | beside | under | A maid speaks of the mistress she serves |
| María de Vergara and María Carrillo and Isabel Martínez slept together and cast a spell on a scapular | «dormido una noche con Ella y hecho un conJuro sobre un esca pulario» | Bien o mal | neither | bad | bad | It is the very deed that is charged, also when told outside the court |
| María de Vergara and María Carrillo and Isabel Martínez cast a spell on a scapular of the Trinidad | «auian conJurado un escapulario de la s(antisi)ma trenidad» | Poder | under | beside | under | A maid speaks of the mistress she serves |
| María de Vergara and María Carrillo and Isabel Martínez cast a spell on a scapular of the Trinidad | «auian conJurado un escapulario de la s(antisi)ma trenidad» | Bien o mal | neither | bad | bad | It is the very deed that is charged, also when told outside the court |
| María Carrillo casts lots with beans, alum and salt | «echaua suertes q(ue) Era El Ruydo» | Poder | under | beside | under | A maid speaks of the mistress she serves |
| María Carrillo casts lots with beans, alum and salt | «echaua suertes q(ue) Era El Ruydo» | Bien o mal | neither | bad | bad | It is the very deed that is charged, also when told outside the court |
| Isabel Martínez is hechicera | «grande hechizera» | Poder | beside | not_stated | not_stated | Nobody says who the people are that call her so |
| Leonor is hechizera | «huyda muchas Vezes por hechizera» | Bien o mal | neither | bad | bad | The word is given as the reason of her flight |
| María de Vergara is of Old Christian descent | «de casta y generaçion de xpianos biejos» | Bien o mal | neither | good | neither | It answers the usual question on lineage |
| the nail is given to the devil | «al diablo se daba aquel clauo» | Poder | tells | self | self | She tells the words of a spell in which she took part |
| Isabel Martínez is of Old Christian hidalgo descent, clean | «xpianos biejos limpios Hijos dalgo» | Bien o mal | neither | good | neither | It answers the usual question on lineage |
| Isabel de la Paz cast lots with beans, to find a thief | «echo Unas suertes con Unas hauas» | Bien o mal | neither | bad | neither | She adds that she heard no bad words in it |
| Isabel Martínez is hechicera | «gran hechiçera» | Poder | beside | not_stated | not_stated | Nobody says who the people are that call her so |
| Isabel Ruiz Román asked mcr and the widow of Villar to bewitch dca | «pidio a las d(ic)has Maria de la Cruz y viuda de villar Hechiçasen» | Bien o mal | neither | bad | bad | It is the very deed that is charged, also when told outside the court |
| Nicolás de Villa blasphemes  | «Blasfemo.» | Bien o mal | bad | neither | neither | A title on a cover, which only names the case |
| the soul that baptised him be cursed | «maldita sea el anima que me bautiço» | Poder | beside | not_stated | not_stated | The words curse whoever baptised him, and nobody says who it was |
| somebody has said a blasphemy | «alguna Palabra. o blas. femia» | Bien o mal | bad | neither | neither | The question names nobody |
| the soul that baptised him be cursed | «Maldita sea el Anima» | Poder | beside | not_stated | not_stated | The words curse whoever baptised him, and nobody says who it was |
| Fernando Gabasino meant to flee from the prison, with others | «se queria ir i hui(r)» | Poder | asks_power | beside | beside | The one spoken of is a witness and not on trial |
| Juan de Provencio, alfarero was sentenced to hang, for a death | «estaua sentenciado a orcar por una muerte» | Bien o mal | neither | bad | neither | A bare fact, told to explain an enmity |
| Thome Garcia is iluso | «su Causa de iluso ignorante» | Bien o mal | neither | bad | neither | A title on a cover, which only names the case |
| Thome Garcia is ignorant | «iluso ignorante» | Bien o mal | neither | bad | neither | A title on a cover, which only names the case |
| the crippled woman is healed of her lameness, if she drinks the water | «esta que sera de su tullicion sana» | Poder | beside | tells | beside | He speaks of a woman he knew in the hospital |
| Thome Garcia has sinned  | «actualm(en)te no tu biese pecado, de la vida pasada no le faltaria» | Bien o mal | neither | bad | neither | She only says that everybody has some past sin |
| the soul of María Pérez comes before everything | «es primero su alma que todo» | Bien o mal | neither | good | neither | A set form of oath |
| Thome Garcia is in anguish in the cell where he is shut | «se alla angus tiado en la carzel donde esta zerrado» | Bien o mal | good | neither | good | He tells his distress to be let out |
| García Paniagua, prosecutor accuses out of malice | «no la ponia de malizia» | Bien o mal | neither | good | neither | A set form of oath |
| Thome Garcia is Pobre Mendicante | «Accuso Criminalm(en)te. a thome Garcia Pobre Mendican te» | Bien o mal | bad | neither | bad | The words quoted accuse him |
| it comes to his head like frenzies, dreaming | «asi le a venido a la cabeza como frene sines soñando» | Bien o mal | good | neither | good | He gives the trouble of his head as his excuse |
| the frenzy comes to his head since he was eight | «se le benia ese frenesin a la ca beza desde hedad de ocho años» | Bien o mal | good | neither | good | He gives the trouble of his head as his excuse |
| his frenzies pursues Thome Garcia | «le perseguian y acosaban» | Bien o mal | good | neither | good | He gives the trouble of his head as his excuse |
| Thome Garcia has the marrow of his head very bad | «tengo mui malo el meollo de la cabeza» | Bien o mal | good | neither | good | He gives the trouble of his head as his excuse |
| some soldiers took she-asses from the lads who carried food to the farms | «unos solda dos avian tomado unas burras a unos zagales» | Bien o mal | neither | bad | bad | They took what was not theirs |
| the people in the mill asked him to commend them to God | «le dezian los que estaban alli que les encomendase a Dios» | Bien o mal | neither | good | neither | He only reports it |
| Thome Garcia asks Christ to decide the clothes that he wears | «siempre esta atenido a que n(uest)ro s(eño)r le gobier ne» | Bien o mal | neither | good | neither | He only reports it |
| the demon pursues Thome Garcia | «el demonio esta con el en los malos Consejos con que le persigue» | Bien o mal | good | neither | good | He lays the bad counsel on the demon, as an excuse |
| the demon pursues Thome Garcia | «muchas vezes le persiguen los demonios» | Bien o mal | good | neither | neither | He tells that they torment him and excuses nothing with it |
| the demons tormented Thome Garcia | «los de monios le tenian atormentado» | Bien o mal | good | neither | neither | He tells that they torment him and excuses nothing with it |
| Thome Garcia is ignorant | «ignorante y sin ma lizia» | Bien o mal | good | neither | good | The words clear him of malice or stubbornness |
| Thome Garcia shows ignorance without stubbornness | «muestra ignorancia sin pertinacia» | Bien o mal | good | neither | good | The words clear him of malice or stubbornness |

## Las 123 frases sin grupo

| De quién hablan | Palabras | Frase |
| --- | --- | --- |
| the law of God | «muy buena hera La ley de Dios» | `SC-403e57c2b8ed` |
| the law of God | «muy buena hera la ley de dios» | `SC-a3867be3b097` |
| the witness | «el testigo es falso En todo» | `SC-5dee38d475dd` |
| women | «las mugeres son preçipitadas E de su naturaleza mentirosas» | `SC-2c4b6bbd32b7` |
| every woman | «toda muger se presume ser mala» | `SC-88a933c15db4` |
| God | «dyos myseri cordyoso y piadoso» | `SC-cb3f8c0b0aa0` |
| the devils | «diablos fuera» | `SC-a2e36892b848` |
| the cleric | «si El clerigo. hera buen cristiano» | `SC-8fea943d9899` |
| the devil | «para Ello le Engaño El diablo» | `SC-6c1fdfb18da9` |
| the women | «no le hiçiesen. mas / mal Las mugeres» | `SC-4f8009688e51` |
| the devil | «le Engaño El diablo En poner En Las d(ic)has çedulillas a mahoma» | `SC-4fd04ae5c904` |
| the devil | «le Engaño El diablo, para poner Las d(ic)has çedulas» | `SC-60f6e48e3014` |
| the devil and don Alonso | «El diablo y don alonso le Engañaron» | `SC-590d3aeca8de` |
| the devil and don Alonso | «El diablo y don alonso me Engañaron» | `SC-5927144f8caa` |
| the devil and don Alonso | «El diablo y don alonso le Engañaron E dios les dara El pago» | `SC-9dee38c41190` |
| the devil and don Alonso | «El diablo y don alonso le Engañaron q(ue) nunca tal» | `SC-02c21b84c25d` |
| Lucía de Plasencia, his wife | «bio a esta con neçesidad» | `SC-910ab8658bd9` |
| Melchor de Vera, her father | «tengo a mi padre enfermo en una cama» | `SC-6ecc156330c8` |
| Lucía de Plasencia, his wife | «mi neçesydad q(ue) es estrema» | `SC-b2e27d9d7719` |
| Sinforiano Gómez Manzano | «eran mui gra(n)des los dolores de esto mago q(ue) havia padecido por el discurso de algunos años» | `SC-8a82e22f5179` |
| Sinforiano Gómez Manzano | «q(ue) estava echizado» | `SC-985613d47024` |
| Silvestre Díaz Huerta, judge | «por su sin gular notoria abilidad y conducta» | `SC-b630776f71e3` |
| fray Elías de San Joseph | «contra unas Mujeres, sobre malefizios supesti ziosos» | `SC-9f6831277c55` |
| Sinforiano Gómez Manzano | «lastimandose de los dolores q(ue) padezia» | `SC-cb3835b5344d` |
| Sinforiano Gómez Manzano | «la espresion de Pobrezito» | `SC-5f4f5a70f81f` |
| Sinforiano Gómez Manzano | «esta va echizado» | `SC-1ac500835b00` |
| Sinforiano Gómez Manzano | «estar echi zado» | `SC-9118c23931a1` |
| it | «pueda ser otra enfermedad» | `SC-f03cc10998b3` |
| Sinforiano Gómez Manzano | «a los cinco ō seis meses poco mas ō menos enfermo el declarante» | `SC-963c5ddbea5e` |
| Sinforiano Gómez Manzano | «se havia de acordar de ella» | `SC-5ff904ec8f8e` |
| Sinforiano Gómez Manzano | «se ha de comer el que declara las uñas» | `SC-74fd516cba02` |
| Silvestre Díaz Huerta, judge | «haverse indis puesto el S(eñ)or Juez» | `SC-3ea8be5cad61` |
| Sinforiano Gómez Manzano | «el mal de su Marido» | `SC-0fde91ac3779` |
| the illness | «si seran ōno, hechizos» | `SC-dd7e4935be19` |
| María González, wife of Sinforiano | «sin atreverse a ablarla mas claro en su sospecha» | `SC-61606bdfaa48` |
| Sinforiano Gómez Manzano and María González, wife of Sinforiano | «hemos gastado lo que teniamos en curarlo» | `SC-2a66ea4d3a0c` |
| Sinforiano Gómez Manzano | «que se coma las uñas» | `SC-81b0706593b8` |
| María González, wife of Sinforiano | «falta a la Verdad» | `SC-bcc95af032f3` |
| María González, wife of Sinforiano | «fal ta a la Verdad» | `SC-85e2760c6619` |
| Sinforiano Gómez Manzano | «no pudo hazerlo p(o)r la indisposi zion de su salud» | `SC-e67474b3ea50` |
| Sinforiano Gómez Manzano | «haverse in dispuesto en su salud Sinforiano» | `SC-bedaabb95661` |
| María Pérez | «haçiendo su labor que es debanar seda» | `SC-3f735a52a9b0` |
| María Pérez | «andaua estos dias muy desaçonado y de mala Condicion y que todo le cansaua y enfadaua y que no la podia Ver» | `SC-0fd8e39cfc34` |
| María Pérez | «quando decia Cosas de dios y de llamar las animas de purgatorio lo decia» | `SC-6e5bd3d6e415` |
| María Pérez | «llamar familiar Nunca quiso decirlo» | `SC-40e30ceb2df9` |
| María Pérez | «por el miedo que le dio dichas bolillas» | `SC-7a5e07af5e18` |
| María Pérez | «llamando a esta Desbenturada que no tenia animo de nada» | `SC-2b37dda9aa9f` |
| María Pérez | «me muero ya de escrupulos» | `SC-96dfa67dd18f` |
| María Pérez | «muger tan temerosa de dios y tan escrupulosa» | `SC-4c339f651f03` |
| María Pérez | «era tan escrupulosa» | `SC-560486b0d4ee` |
| María Pérez | «deseando amaneçiese El dia siguiente para yrse a Confesar a los Capuchinos» | `SC-b236501c91c1` |
| Teresa Suárez | «esta reçelandose ya de que era por mal camino» | `SC-325f33eed162` |
| Teresa Suárez | «entro en miedo» | `SC-c34767130539` |
| Teresa Suárez | «desde entonces no a tenido ora de salud» | `SC-4f1cd5797a79` |
| Teresa Suárez | «te beras mas arrastra da que la Culebra» | `SC-0e781098865e` |
| Teresa Suárez | «era muger de muy poco animo» | `SC-fdb3ca9d70c6` |
| Teresa Suárez | «si queria tenerle que ella haria de modo que esta tubiese tambien Como ella pacto Con El demonio» | `SC-f93e8f6defb9` |
| María Vázquez | «texiendo Colonias en Compañia de Theresa suarez» | `SC-45208f5ab949` |
| María Vázquez | «esta estaua llorando y porque lloraua porque la auia engañado» | `SC-4a2e5c4d3895` |
| María Vázquez | «su marido desta Con quien tiene muy poca» | `SC-69cf11a09ed1` |
| María Vázquez | «era vna Cuitada» | `SC-4b045a12b6fd` |
| María Vázquez | «para que temia el darselas» | `SC-c6611615255f` |
| María Vázquez | «maldita fuese su alma desta» | `SC-433707a6c218` |
| Teresa Suárez | «mala mug(e)r. donde as estado» | `SC-acab43d35ec8` |
| the husband of María Vázquez | «la daua mala vida» | `SC-4fe8e84f0371` |
| María Vázquez | «queri= ais matar a v(uest)ro. marido» | `SC-1ff70c7eed24` |
| the gaoler and the steward | «el Alcayde y despensero an vsado bi= en y fielmente sus officios» | `SC-20a3c6f24920` |
| María de Vergara and María Carrillo | «tiene por muy çierto. que no son xpianos» | `SC-ef58ea783ac0` |
| the ensign Ortiz and Diego de Carmona and Espinosa, called Barrantes and Ana la Rota | «Andubieron espiando la casa del d(ic)ho s(eñ)or. Inq(uisi)dor» | `SC-95d92b85b376` |
| Diego de Carmona and Espinosa, called Barrantes | «son todos fulleros conoçidos» | `SC-80b8d7d3ed91` |
| María de Vergara | «se lo auian de pagar los q(ue) la auian hecho prender» | `SC-abb3c36800cc` |
| María de Vergara and María Carrillo and the ensign Ortiz | «biuen como si no fuesen xpianos» | `SC-9673dc0dd658` |
| María de Vergara and María Carrillo | «tratan con onbres En diferentes una Vez con unos y otra Vez con otros En mala parte» | `SC-5682d52fafd4` |
| the Lame Devil and the great devil | «diablo coxuelo diablo manquillo, diablo menor, gran diablo de la peña» | `SC-a4afd30530d6` |
| María de Vergara and María Carrillo | «no Eran xpianos» | `SC-f19800eacb8d` |
| García Garavito de León | «pare cia mal A un onbre tan honRado» | `SC-09e256d76d85` |
| María de Vergara | «de casta y generaçion de xpianos biejos» | `SC-93beb646b8aa` |
| Juan de Ozeta, her husband | «su mari do fue hombre honrrado» | `SC-ed9fa3cacd3d` |
| the soul that baptised him | «maldita sea el anima que me bautiço» | `SC-6889d046a9a0` |
| somebody | «alguna Palabra. o blas. femia» | `SC-958393aedd5e` |
| Juan Godínez, antiguo escribano | «a este. Picaro» | `SC-50f4a625e61a` |
| Juan Vázquez Delgado, clérigo and Rodrigo Fuciños Noguerol | «Por honestas y Religiosas pers(on)as» | `SC-5fa359e9ff32` |
| Francisco de Olivares, comisario and Gabriel Muñoz, clérigo de Toledo | «Por onestas y Relijiosas Personas» | `SC-f76818ee0a65` |
| Gaspar de las Muelas | «siendo seglar di xo missa» | `SC-1bb7a66dc0cd` |
| the soul that baptised him | «Maldita sea el Anima» | `SC-9f0bd7a10adb` |
| don Gerónimo, his father | «su padre de este es caballero de hejecutoria» | `SC-0606e35f4797` |
| Juan Francisco Alfarano | «hurto a la madre de dios las joyas» | `SC-1232d32837b8` |
| Juan Francisco Alfarano | «Juraba y echaba botos y renie gos» | `SC-4856ae547a54` |
| Juan Francisco Alfarano | «a tomado odio con el y a delatado» | `SC-2216bd2f8602` |
| Juan Francisco Alfarano | «se puede sospechar qualquier maldad» | `SC-d57563f97738` |
| Cristóbal de Medina, capitán | «putado por el pecado nefando» | `SC-6be7180e10c9` |
| Juan Francisco Alfarano | «delitos grabes entre ellos el auer urtado las joias» | `SC-fa768dba2fb9` |
| Cristóbal de Medina, capitán | «honbre facinoroso» | `SC-09f8a21da48d` |
| Juan de Provencio, alfarero | «estaua sentenciado a orcar por una muerte» | `SC-b4d562490683` |
| Juan Francisco Alfarano | «honbre facino roso» | `SC-0a7607e89bbc` |
| Bernardo de Gabadi y Olaso | «un honbre facino roso y como a tal» | `SC-a802e212a54b` |
| Cristóbal de Chaves, keeper of the secret prison and the assistant of the keeper of the secret prison and the steward of the secret prison | «le an tra Tado muy uien» | `SC-66874972d98f` |
| fray Andrés de Santa Cruz | «para descargo de su conzienzia dize que vie ne a dar quenta de un caso» | `SC-efaf298e49cc` |
| doña Inés de Soto | «la tiene por una mug(er) de toda verdad y virtud» | `SC-07c19f1401ac` |
| doña Inés de Soto | «yendo a oyr misa, a el combento de los Descalzos» | `SC-80d25b71ce3a` |
| doña Inés de Soto | «estando esta testigo con escrupulo» | `SC-b0877ae7d16d` |
| Gabriela, who sells wine | «una Gabriela que vende vino en una taberna» | `SC-ec838f9d2f81` |
| the confessors | «los confesores querian que los regalasen» | `SC-d8ee69dea757` |
| doña Inés de Soto | «si queria confesarse que le llebaria don de le confesasen» | `SC-b9daf40de56d` |
| María Pérez | «a quien a compañ[a] las fiestas para salir de casa» | `SC-82d46fa10038` |
| doña Inés de Soto | «le llebaria a su confesor» | `SC-529ccbf1cb30` |
| doña Inés de Soto | «aquella señora le avia dicho la ver dad» | `SC-5852995dbc16` |
| doña Inés de Soto | «no le ymportava mas que la christiandad y el zelo de servir a Dios» | `SC-7c078c935284` |
| the soul of María Pérez | «es primero su alma que todo» | `SC-4c3de921092c` |
| doña Ana María Pantoja | «a misa a los franciscos descalços» | `SC-87698ce1bec8` |
| doña Inés de Soto | «comenzaron a hablar algunas cosas de virtud» | `SC-ec406244ccb4` |
| doña Ana María Pantoja | «con las penas y trabajos que tiene esta muy flaca de Memoria» | `SC-c6b439918cc8` |
| Antonia Rodríguez | «venia esta que declara de ver la procesion» | `SC-50bb0a32297a` |
| doña Inés de Soto | «ella se preçia de buena Christiana» | `SC-c56a0d285dc9` |
| charity | «la caridad la ocasionaba a darsele» | `SC-7ec57a547a35` |
| charity and the exaltation of the faith | «solo la muebe la caridad y la exalta cion de la s(an)ta Fe catolica» | `SC-42e4175a7a1b` |
| his father, Domingo de Vgallo | «de off(ici)o. labrador» | `SC-bb016ddf4da4` |
| García Paniagua, prosecutor | «no la ponia de malizia» | `SC-1690912efb01` |
| the confessors | «los confesores no quieren confesar sino es a quien les regala» | `SC-9dd31c33a064` |
| some soldiers | «unos solda dos avian tomado unas burras a unos zagales» | `SC-4f896f48984c` |
| the confessors | «los confesores querian que los regalasen» | `SC-7fa3e06e8fea` |
| doña Inés de Soto | «dicha persona queria enseñar la Ver dad a el reo» | `SC-052a78339a95` |
| the gaoler and the steward | «el Alcayde y despensero ha vsado bien y fiel= mente sus officios» | `SC-c5ec7734ad9b` |
