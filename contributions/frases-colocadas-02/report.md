# De quién habla cada frase que nombra un grupo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de textos ya descompuestos en otros lotes, en la versión 6.0.91. No se abrió ningún documento
- **Qué corrige:** cuando las palabras nombran el grupo («Ju(an) Perez su esclavo»), la vista `v_words_said` decía que hablan del grupo (`about: group`) sin que nadie lo hubiera juzgado. La mayoría habla de una persona o de unas pocas. Contarlas como dichas del grupo daba, por ejemplo, el hurto de un hombre por algo que se dice de todos los quincalleros

**Lo que se dice de una persona no se dice del grupo.** Ninguna fila cambia bajo qué grupo se enseña la frase: solo de quién habla.

## Lo que hay

5119 frases, leídas por el sujeto de cada afirmación dentro de su papel (3668 sujetos):

| | Del grupo | De varias personas | De una persona |
| --- | --- | --- | --- |
| Documentos | 895 | 958 | 1860 |
| Literatura | 530 | 144 | 732 |

- `group`: el grupo entero, una clase de personas («los que huyen», «un gitano» por cualquiera) o lo que está atado a todo el grupo.
- `these`: varias personas concretas, con nombre o sin él.
- `person`: una persona o un personaje, o algo suyo.
- **Una lectura de todo y una segunda, sin ver la primera, de 1832 sujetos.** Coinciden en 1802 (98 %). Los 35 casos en que difieren, o en que un lector no supo decidir, están abajo.

## Con qué cuidado hay que leerlo

- Se leyó el sujeto con lo que se dice de él y las demás afirmaciones del papel, y no el papel entero.
- **El nombre del grupo, usado contra una sola persona, también dice algo de cómo se ve al grupo.** `about` no lo borra: deja separar las dos cosas.
- Los lotes nuevos necesitan estas filas: sin ellas, la vista vuelve a decir `group` por defecto.

## Por grupo

| Grupo | Del grupo | De varias | De una |
| --- | --- | --- | --- |
| `OCC.QUINCALLERO` | 11 | 332 | 603 |
| `COM.GITANO` | 153 | 129 | 164 |
| `REL.MORISCO` | 172 | 65 | 112 |
| `LEG.ENSLAVED` | 38 | 17 | 211 |
| `LEG.PRISONER` | 12 | 58 | 134 |
| `ORI.NEGRO` | 42 | 44 | 112 |
| `LEG.CAPTIVE` | 24 | 70 | 75 |
| `REL.MUSLIM` | 74 | 17 | 52 |
| `REL.JEW` | 42 | 16 | 70 |
| `REL.JUDAIZER` | 7 | 24 | 89 |
| `POV.POOR` | 65 | 17 | 36 |
| `OCC.SEX_SELLER` | 49 | 20 | 44 |
| `DIS.ALUMBRADO` | 75 | 10 | 12 |
| `DIS.BANDIT` | 23 | 20 | 51 |
| `HEA.DISABILITY` | 25 | 25 | 42 |
| `OCC.SERVANT` | 23 | 5 | 55 |
| `COM.AGOTE` | 36 | 11 | 25 |
| `HEA.MADNESS` | 21 | 4 | 47 |
| `ORI.OTHER` | 31 | 12 | 28 |
| `LEG.GALLEY_CONVICT` | 6 | 21 | 42 |
| `OCC.TINSMITH` | 0 | 23 | 41 |
| `LEG.FOREIGNER` | 17 | 17 | 28 |
| `DIS.SORCERY` | 24 | 2 | 34 |
| `COM.VAQUEIRO` | 52 | 3 | 2 |
| `COM.XUETA` | 29 | 6 | 19 |
| `OCC.PEDLAR` | 10 | 9 | 35 |
| `HEA.LEPROSY` | 18 | 8 | 27 |
| `LEG.FOUNDLING` | 30 | 4 | 18 |
| `MOV.BEGGAR` | 21 | 6 | 23 |
| `MOV.VAGRANT` | 30 | 7 | 11 |
| `REL.MUDEJAR` | 36 | 3 | 7 |
| `OCC.PLAYER` | 7 | 5 | 29 |
| `ORI.MULATO` | 9 | 3 | 27 |
| `REL.CONVERSO` | 16 | 7 | 15 |
| `OCC.DAY_LABOURER` | 16 | 10 | 8 |
| `DIS.AGERMANADO` | 18 | 4 | 12 |
| `COM.PASIEGO` | 30 | 0 | 1 |
| `DIS.COMUNERO` | 6 | 6 | 18 |
| `REL.HERETIC` | 15 | 2 | 10 |
| `REL.RENEGADE` | 2 | 0 | 24 |
| `ORI.CANARIAN` | 17 | 0 | 9 |
| `OCC.SOLDIER` | 13 | 6 | 6 |
| `LEG.FREED` | 7 | 1 | 16 |
| `OCC.SHEPHERD` | 3 | 7 | 13 |
| `LEG.BANISHED` | 12 | 1 | 8 |
| `OCC.HEALER` | 1 | 1 | 18 |
| `HEA.SIMPLE` | 3 | 0 | 17 |
| `REL.PENANCED` | 4 | 6 | 9 |
| `GEN.CONCUBINAGE` | 0 | 1 | 18 |
| `OCC.COPPERSMITH` | 3 | 3 | 9 |
| `MOV.ITINERANT` | 0 | 4 | 10 |
| `ORI.TURCO` | 4 | 4 | 6 |
| `OCC.LIVESTOCK_DEALER` | 0 | 8 | 5 |
| `GEN.PROCURESS` | 3 | 1 | 7 |
| `ORI.LORO` | 0 | 2 | 8 |
| `POV.ORPHAN` | 4 | 0 | 6 |
| `HEA.HOSPITALISED` | 3 | 1 | 3 |
| `MOV.FUGITIVE` | 1 | 0 | 6 |
| `GEN.BIGAMY` | 0 | 3 | 4 |
| `ORI.INDIGENOUS` | 5 | 2 | 0 |
| `DIS.REBEL` | 6 | 1 | 0 |
| `OCC.EXECUTIONER` | 2 | 1 | 3 |
| `REL.SECRET_MUSLIM` | 0 | 0 | 5 |
| `OCC.SALUDADOR` | 4 | 0 | 1 |
| `OCC.TANNER` | 4 | 0 | 1 |
| `DIS.BLASPHEMY` | 0 | 0 | 4 |
| `LEG.WARD` | 1 | 3 | 0 |
| `GEN.ILLEGITIMATE` | 4 | 0 | 0 |
| `REL.PROTESTANT` | 2 | 0 | 2 |
| `COM.BAD_BLOOD` | 1 | 1 | 1 |
| `REL.DESCENDANT_OF_PENANCED` | 0 | 2 | 1 |
| `ORI.BERBERISCO` | 2 | 1 | 0 |
| `GEN.SODOMY` | 1 | 0 | 1 |
| `HEA.BUBAS` | 0 | 0 | 2 |

## Los casos dudosos

| Grupo | De quién habla | Palabras | Lector 1 | Lector 2 | Queda |
| --- | --- | --- | --- | --- | --- |
| `ORI.NEGRO` | those with scabies | «se pusieron en un departamento separado del presidio, donde se han curado con esmero» | del grupo | de varias personas | de varias personas |
| `OCC.SEX_SELLER` | the women in that house | «nemini prejudicium nec gravamen est quod meretrices in illa dominicula maneant» | del grupo | de varias personas | de varias personas |
| `OCC.SERVANT` | the maid who sighs | «quitate de ai tonta» | del grupo | de una persona | de una persona |
| `REL.MORISCO` | the last moriscos | «los últimos Moriscos que todavía quedaron rebelados en las Sierras deste Reyno, y Muela de Cortes» | del grupo | de varias personas | del grupo |
| `COM.GITANO` | the gitanos of the mountains | «llenando de terror á todos estos Pueblos con prevencion de Armas» | de varias personas | del grupo | del grupo |
| `OCC.DAY_LABOURER` | some seasonal workers | «algunos obreros temporeros que huyen cuando cobran los jornales sin pagar en la tienda» | de varias personas | del grupo | del grupo |
| `COM.GITANO` | they | «lur pauperrima e mis(er)able vida» | no se sabe | no se sabe | de varias personas |
| `HEA.LEPROSY` | they | «sy fallardes questan tocados de la dicha enfermedad» | no se sabe | no la leyó | del grupo |
| `REL.MORISCO` | their being there | «es en utilidad de la republica» | no se sabe | no la leyó | de varias personas |
| `REL.CONVERSO` | the descendants | «de donde y como tienen La dha raza» | no se sabe | no la leyó | del grupo |
| `HEA.MADNESS` | the mad man at home | «En el seno de las familias el alienado es inobediente» | no se sabe | no la leyó | del grupo |
| `COM.GITANO` | their forebears | «por miedo ó temor del gran Turco» | del grupo | de varias personas | del grupo |
| `COM.GITANO` | they | «por ser gente estrangera, y andar como pelegrinos en aquella manera» | del grupo | de varias personas | del grupo |
| `DIS.BANDIT` | those deeds | «si no estuvieran manchadas de crímenes horrorosos» | del grupo | no se sabe | del grupo |
| `DIS.AGERMANADO` | the merchant | «Pelea el mercader» | de una persona | del grupo | del grupo |
| `DIS.AGERMANADO` | the names | «de hidalgos no son» | de varias personas | no se sabe | de varias personas |
| `DIS.AGERMANADO` | the worm | «el gusano, Que con desprecio ultrajaste, Socava el cimiento vano» | del grupo | no se sabe | del grupo |
| `ORI.NEGRO` | a black man | «¿Negro... y desinteresado?» | de una persona | del grupo | del grupo |
| `ORI.MULATO` | a mulatto | «¡Hermoso un mulato!» | de una persona | del grupo | del grupo |
| `REL.JEW` | the Maccabees | «se dexaron hazer pieças» | de varias personas | del grupo | de varias personas |
| `REL.JEW` | the voices that are heard | «aquestas vozes que oys, las dan iudios de miedo» | del grupo | de varias personas | de varias personas |
| `LEG.CAPTIVE` | some captives | «vnos cautiuos, que tambien lo deuian de ser falsos como nosotros agora» | de varias personas | del grupo | de varias personas |
| `ORI.OTHER` | the barbarians of the island | «aquellos que para ser sus verdugos le lleuauan» | del grupo | de varias personas | de varias personas |
| `LEG.GALLEY_CONVICT` | the change | «transformacion triste y dolorosa» | no se sabe | de una persona | de una persona |
| `DIS.REBEL` | the ship | «de vna isla rebelada contra Inglaterra» | de varias personas | del grupo | de varias personas |
| `ORI.OTHER` | the son | «sin respetar el hijo al padre» | de una persona | no se sabe | del grupo |
| `OCC.SEX_SELLER` | these women | «su humilde trato» | de varias personas | no se sabe | de varias personas |
| `COM.PASIEGO` | his wife | «mi mujercita es un milagro» | de una persona | no se sabe | de una persona |
| `REL.MUSLIM` | the Moorish women of the Levant | «las moras de Levante me vezaron engañar bobas» | de varias personas | del grupo | del grupo |
| `GEN.SODOMY` | the curse of Sodom and Gomorrah | «Véngale luégo á deshora la tan grande maldicion de Sodoma y de Gomorra y de Datam y Abiron» | del grupo | de una persona | de una persona |
| `DIS.COMUNERO` | those who died | «Libres vivieron; libres espiraron» | de varias personas | no se sabe | de varias personas |
| `ORI.MULATO` | the mulatica | «Aquí está la mulatica Más sabrosa y sandunguera Que tiene la Habana entera» | de una persona | del grupo | de una persona |
| `ORI.NEGRO` | they | «Cautivan los corazones» | no se sabe | del grupo | del grupo |
| `OCC.PLAYER` | the players | «auia renegado» | del grupo | no se sabe | del grupo |
| `POV.POOR` | the poor hidalgo | «mas es lazerado» | de una persona | no se sabe | de una persona |
