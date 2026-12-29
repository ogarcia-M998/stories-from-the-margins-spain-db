# Quién habla bien o mal, y bajo qué grupo va cada frase: diez procesos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de diez procesos ya descompuestos: [Alonso Moreno](../toledo-alonso-moreno-horro-1550-01/report.md) (7 frases), [Antonia Vicencia](../toledo-antonia-vicencia-yepes-1596-01/report.md) (82 frases), [Catalina, gitana](../toledo-catalina-gitana-mejorada-1562-01/report.md) (26 frases), [Francisco de Gales](../toledo-francisco-de-gales-gitano-malagon-1559-01/report.md) (15 frases), [Juan Bautista, ciego](../toledo-juan-bautista-ciego-guadalupe-1600-01/report.md) (39 frases), [Juan de Azamor](../toledo-juan-de-azamor-madrid-1542-01/report.md) (110 frases), [Juan de Portillo](../toledo-juan-de-portillo-molinero-1548-01/report.md) (58 frases), [Juan García](../toledo-juan-garcia-esquilador-1605-01/report.md) (13 frases), [Ludovico de Pino](../toledo-ludovico-de-pino-aguardiente-1592-01/report.md) (18 frases), [Manuel de León](../toledo-manuel-de-leon-oropesa-1700-01/report.md) (25 frases). No se abrió ningún documento nuevo. Las voces ya venían en esos lotes
- **Las reglas** son las de [quien-habla-19](../quien-habla-19/report.md), [quien-habla-20](../quien-habla-20/report.md) y [quien-habla-25](../quien-habla-25/report.md)

## Lo que hay

- **393 frases juzgadas,** cada una por dos lecturas de inteligencia artificial, sin que una viera la otra. Coinciden en el poder en 388 y en bien o mal en 384. En 20 frases no pusieron los mismos nombres. Las dos son del mismo modelo, y por eso coinciden más de lo que coincidirían dos personas.
- **363 frases colocadas** bajo un grupo, en 658 filas. Las otras 30 hablan de testigos, amos, vecinos u oficiales, a quienes el papel no aparta.

## Lo que queda

- **Desde dónde hablan:** `asks_power` 153, `self` 118, `decides` 46, `beside` 32, `tells` 28, `owner` 15, `under` 1.
- **Bien o mal:** `neither` 172, `bad` 137, `good` 84.
- **Bajo qué grupo:** `DIS.BLASPHEMY` 127, `REL.MORISCO` 106, `LEG.ENSLAVED` 91, `LEG.FREED` 75, `ORI.LORO` 53, `COM.GITANO` 37, `MOV.BEGGAR` 33, `HEA.DISABILITY` 32, `REL.HERETIC` 31, `REL.JUDAIZER` 19, `LEG.FOREIGNER` 16, `OCC.DAY_LABOURER` 12, `MOV.FUGITIVE` 7, `REL.PROTESTANT` 5, `ORI.MULATO` 3, `MOV.ITINERANT` 2, `POV.POOR` 2, `LEG.BANISHED` 2, `REL.MUSLIM` 1, `LEG.PRISONER` 1, `OCC.LAUNDRESS` 1, `ORI.NEGRO` 1, `REL.DESCENDANT_OF_PENANCED` 1.

## Cómo se decidió el grupo

**No pone a nadie en ningún grupo.** Solo sirve para encontrar las frases.

- Cada frase va bajo los nombres con que su proceso aparta a la persona: esclava, liberto, gitana, ciego que pide limosna, loro, morisco, jornalero, forastero, judaizante. Otro nombre se añade solo cuando la frase misma habla de ello.
- «Estaba borracho», en el proceso de Juan de Portillo, va también bajo la blasfemia, porque habla de cómo dijo las palabras. Una lectura lo puso y la otra no.
- «Pasa neçesidad» y «no vale quatro reales lo que trae» se quedan sin el nombre de pobre: el papel cuenta una necesidad y no usa la palabra.
- «Con falso nombre de christianos» se queda bajo moriscos. No se añadió el nombre de musulmán en secreto, porque no está en esas palabras.
- El destierro se añade cuando la frase es la sentencia que lo ordena, aunque la persona no viva aún desterrada.

## Con qué cuidado hay que leerlo

- **Un daño contado por quien lo sufrió.** Cuando Antonia dice que el capitán la trajo o que su ama la persigue, la frase va bajo su nombre, porque la idea habla de ella. Cuando la idea habla de otro («vnos moços vellacos», «se lo lebanta su ama»), la frase no va bajo ningún grupo.
- **Lo que se dice de una persona no se dice de su grupo.** Solo 2 frases hablan de un grupo entero.
- **Una misma frase puede venir varias veces:** el testigo la declara, la ratifica y se lee después sin su nombre. Al contar, es el mismo testimonio.
- **«No a sido esclabo sino horro»** se leyó como defensa (`good`), porque Portillo niega un nombre que lo rebaja. Una de las lecturas lo vio como un dato sin más.
- **Las portadas del archivo** que solo nombran el delito son `neither`.

## Las 14 respuestas en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| doña Eufemia de Chaves, her mistress bears false witness against her about the image | «se lo lebanta su ama» | Poder | self | under | under | She speaks of the mistress who holds her |
| doña Eufemia de Chaves, her mistress bears false witness against her about the image | «se lo lebanta su ama» | Bien o mal | good | bad | bad | The words accuse the mistress |
| antonia vicencia is rebuked  | «sea Reprehendida» | Bien o mal | bad | neither | neither | The order names no fault here |
| some lads chased and stoned her, until she lost her wits | «vnos moços vellacos fueron a la perseguir y molestar y le tiravan con piedras» | Poder | self | beside | beside | She speaks of the lads who chased her |
| some lads chased and stoned her, until she lost her wits | «vnos moços vellacos fueron a la perseguir y molestar y le tiravan con piedras» | Bien o mal | good | bad | bad | The words accuse the lads |
| a french prisoner is french | «el preso frances» | Poder | decides | tells | tells | He only tells where the mule comes from |
| a poor familiar tired himself and spent his money on a journey for the faith | «el pobre se canso i gasto sus dineros» | Bien o mal | neither | good | good | He pities the man and tells his trouble as a merit |
| Juan de Azamor came for the love of his wife | «por a mor de mi muger venir aqui» | Bien o mal | good | neither | neither | He only gives the reason of his journey |
| those who come from outside harm the dark people of toledo | «los q(ue) venya(n) de fuera dañavan a los morenos de t(oled)o» | Poder | beside | asks_power | asks_power | He says it to the tribunal |
| Catalina, once slave of Cobos was going to look for her husband | «yva a buscar a su marydo» | Bien o mal | good | neither | good | It clears her of going to be a Moor |
| juan de portillo is a slave | «no a sido esclabo» | Bien o mal | good | neither | good | He denies a name that lowers him |
| juan de portillo is free | «sino horro» | Bien o mal | good | neither | good | He denies a name that lowers him |
| Mari Mansa, his mother is a slave | «no fue esclaba» | Bien o mal | good | neither | good | He denies a name that lowers his mother |
| Francisco Manso, his father and Mari Mansa, his mother are old christians | «si eran xpianos viejos» | Poder | tells | decides | decides | The judge asks it in the hearing |

## Las 30 frases sin grupo

| De quién hablan | Palabras | Frase |
| --- | --- | --- |
| Catalina Hernández, his wife | «catalina hernandes labradora» | `SC-e797fcc8e9d3` |
| Catalina Hernández, his wife | «q(ue) mentia» | `SC-034241eea213` |
| Damasio Marco the son | «el estaba muy malo En la cama» | `SC-749cfb385e7c` |
| doña Eufemia de Chaves, her mistress | «se lo lebanta su ama» | `SC-1050a5333fb2` |
| the people of the town | «soys todos los deste lugar vnos perros moros» | `SC-3d7738b3f88b` |
| some lads | «vnos moços vellacos fueron a la perseguir y molestar y le tiravan con piedras» | `SC-b633889841d4` |
| Bartolomé Álvarez, familiar | «es honbre rico i lo puede hazer» | `SC-0b9111613d6a` |
| a poor familiar | «el uno es mui pobre» | `SC-e803eb39bfbf` |
| a poor familiar | «el pobre se canso i gasto sus dineros» | `SC-bcbe5cbe5d51` |
| the notary | «otro que sea christiano viejo pudiendo ser avido» | `SC-c3ddee0c8234` |
| the two friars or priests who are present | «christianos viejos» | `SC-fd0e79f1b2a0` |
| the wife of the carpenter | «la tenya muy byen vestyda e byen atavyada» | `SC-05d6412fee0a` |
| the priest of San Isidro and Ximón Álvarez, gatekeeper | «tiene la culpa de ello el cura de santisidro e ximon alvarez» | `SC-cc7e06b30d1d` |
| the second witness | «lo demas q(ue) el t(estig)o dize q(ue) no es verdad» | `SC-6e09bb2fe8c8` |
| Pedro de Molina, chaplain and Juanes de Abalibide | «presente[s] por personas honestas e rreligiosas» | `SC-12a8b6108c0b` |
| Hernando Navarro, steward | «mentis» | `SC-b9719da22953` |
| Francisco Manso, his father and Mari Mansa, his mother | «si eran xpianos viejos» | `SC-3ca94e96dfe6` |
| Francisco Manso, his father | «su padre era labrador xpiano viejo» | `SC-92f7ff8a46f3` |
| a certain person | «dixo mentis» | `SC-cf20501fdc55` |
| the constables who accuse him | «los alguaçiles que le acusan se alargan» | `SC-5203c3915ac8` |
| Esteban Sánchez | «Un labrador que se llama estevan sanchez» | `SC-d0f80772eb5f` |
| Mariano Bonaiuto | «haçeos Santo Agora» | `SC-3ae4b25e4a15` |
| Esteban Sánchez | «su offiçio es travajador» | `SC-828161aa5433` |
| Gabriel Fernández and Mariano Bonaiuto | «tan rruyn gente» | `SC-954a337dc3d4` |
| the witnesses | «los testigos an depuesto por meterle en mal» | `SC-c20af4937a88` |
| a witness, not named to him | «la cierta persona que el testigo dice mintio» | `SC-ee4f0385c537` |
| a witness, not named to him | «miente en decir» | `SC-916b2c02710e` |
| a witness, not named to him | «es testimonio que le lebanta el testigo» | `SC-8f3e547f7da7` |
| what the witness says | «es mentira y lo niega» | `SC-9245fbda9ea5` |
| the witnesses | «las personas q(ue) le testifican lo ha zen por hazerle mal» | `SC-ef368eb6a06d` |
