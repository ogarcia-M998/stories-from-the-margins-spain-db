# Bajo qué grupo se enseña cada frase que no nombra ninguno

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de textos ya descompuestos en otros lotes, en la versión 6.0.91. No se abrió ningún documento
- **Para qué sirve:** 3107 frases de los documentos, con su idea, no nombran ningún grupo («es muy buen official de cerero»), y la vista `v_words_said` no las enseñaba en ninguno. Entre ellas estaban todas las de los procesos de Toledo. Así no entraban en ninguna página ni en ninguna cuenta

**No pone a nadie en ningún grupo.** Cómo llama cada papel a cada persona está en las afirmaciones (`claims`). Esto solo sirve para enseñar y encontrar las frases.

## Lo que hay

- **2125 frases colocadas,** en 4132 filas, porque una persona puede estar en varios grupos: 3663 filas hablan de una persona, 308 de varias y 161 del grupo.
- **982 frases sin colocar:** hablan de otra gente, como testigos, jueces o vecinos, o el papel no dice de qué grupo es la persona. Están al final.
- **15 voces con su lado** para un grupo que no es el suyo, o que sí lo es y no constaba.

## Cómo se decidió

- Se leyó por personas: todas las frases de un papel sobre la misma persona van juntas, con lo que ese papel dice de ella.
- Un grupo solo vale si **ese papel** llama así a la persona. Un apellido, un oficio o una calle no bastan.
- Quien tiene varios nombres en el papel está bajo todos los que lo apartan. Flora Valentín está bajo hechicería, libertas y berberiscos.
- **Una lectura de todo, y una segunda, hecha sin ver la primera, de 556 de las 1634 personas y papeles.** Coinciden del todo en 523 (94 %). Las otras 33 están abajo con lo que queda. Las que solo se leyeron una vez pueden tener la misma parte de casos dudosos.

## Con qué cuidado hay que leerlo

- **Lo que se dice de una persona no se dice del grupo.** Al contar lo que se dice de un grupo, hay que apartar las filas con `about: person`.
- Una frase bajo tres grupos es una sola frase. Al sumar grupos se contaría tres veces.
- Quién dice cada frase, desde qué poder y si habla bien o mal está en [quien-habla-23](../quien-habla-23/report.md) para las que no lo tenían.

## Frases por grupo

| Grupo | Frases |
| --- | --- |
| `LEG.ENSLAVED` | 573 |
| `LEG.FREED` | 442 |
| `DIS.SORCERY` | 441 |
| `ORI.BERBERISCO` | 249 |
| `REL.MORISCO` | 246 |
| `MOV.BEGGAR` | 154 |
| `COM.GITANO` | 146 |
| `POV.POOR` | 146 |
| `DIS.BLASPHEMY` | 140 |
| `REL.RENEGADE` | 139 |
| `REL.MUSLIM` | 139 |
| `ORI.MULATO` | 126 |
| `ORI.NEGRO` | 115 |
| `HEA.MADNESS` | 106 |
| `REL.HERETIC` | 85 |
| `COM.XUETA` | 79 |
| `LEG.CAPTIVE` | 70 |
| `REL.JEW` | 68 |
| `ORI.INDIGENOUS` | 59 |
| `MOV.FUGITIVE` | 43 |
| `OCC.PLAYER` | 39 |
| `MOV.VAGRANT` | 37 |
| `LEG.FOREIGNER` | 35 |
| `OCC.HEALER` | 34 |
| `REL.CONVERSO` | 34 |
| `GEN.BIGAMY` | 27 |
| `OCC.QUINCALLERO` | 24 |
| `COM.AGOTE` | 22 |
| `LEG.PRISONER` | 17 |
| `REL.JUDAIZER` | 16 |
| `OCC.SERVANT` | 16 |
| `OCC.SOLDIER` | 15 |
| `MOV.ITINERANT` | 15 |
| `REL.PENANCED` | 13 |
| `HEA.DISABILITY` | 13 |
| `ORI.LORO` | 13 |
| `HEA.LEPROSY` | 12 |
| `LEG.GALLEY_CONVICT` | 11 |
| `OCC.SALUDADOR` | 10 |
| `ORI.TURCO` | 10 |
| `HEA.SIMPLE` | 10 |
| `OCC.SEX_SELLER` | 9 |
| `COM.BAD_BLOOD` | 9 |
| `LEG.BANISHED` | 8 |
| `GEN.PROCURESS` | 8 |
| `LEG.FOUNDLING` | 7 |
| `OCC.PEDLAR` | 7 |
| `POV.ORPHAN` | 7 |
| `COM.OTHER` | 7 |
| `DIS.BANDIT` | 7 |
| `DIS.REBEL` | 7 |
| `OCC.COPPERSMITH` | 6 |
| `OCC.HOSPITAL_KEEPER` | 6 |
| `OCC.DAY_LABOURER` | 5 |
| `REL.DESCENDANT_OF_PENANCED` | 5 |
| `ORI.OTHER` | 5 |
| `COM.VAQUEIRO` | 5 |
| `REL.MUDEJAR` | 4 |
| `DIS.COMUNERO` | 4 |
| `HEA.HOSPITALISED` | 4 |
| `LEG.NOT_VECINO` | 3 |
| `LEG.WARD` | 3 |
| `REL.EMPAREDADA` | 2 |
| `HEA.BUBAS` | 2 |
| `GEN.SODOMY` | 2 |
| `DIS.PROPOSITIONS` | 2 |
| `OCC.SHEPHERD` | 2 |
| `DIS.AGERMANADO` | 2 |
| `OCC.MIDWIFE` | 1 |
| `OCC.LIVESTOCK_DEALER` | 1 |
| `OCC.TANNER` | 1 |
| `OCC.LAUNDRESS` | 1 |
| `OCC.EXECUTIONER` | 1 |

## El lado de quince voces

| Quién habla | Sobre | Lado | Por qué |
| --- | --- | --- | --- |
| flora valentin | `COM.GITANO` | other | She speaks of a gitana she met in the street |
| flora valentin | `OCC.SERVANT` | other | She is the mistress and speaks to her servant |
| diego de herrera, herreruela | `OCC.SERVANT` | other | He speaks of the servants of the house where he is |
| loçoya | `ORI.NEGRO` | other | He insults a woman whom the trial calls negra; the trial calls him loro, not negro |
| Juan de tunez | `HEA.MADNESS` | other | He tells of a sick man, and is not the sick man |
| Antonio Gonzalez | `ORI.TURCO` | other | He tells of a Turk with whom he went to sea |
| Eleno de çespedes | `ORI.NEGRO` | other | The words are about Francisca de Medina and her mother |
| pedro, esclavo | `REL.MUSLIM` | unclear | The trial calls him enslaved and morisco, and does not say here that he is a Muslim |
| Josef Orbeas, boatswain | `DIS.REBEL` | other | He tells how the insurgents boarded the ship he served on |
| the contramaestre | `ORI.TURCO` | own | He is the Turk of whom the trial speaks, and speaks of himself |
| Symuel corrales | `REL.JEW` | own | The trial calls him a Jew; he speaks of another man placed under the same group |
| the printed sheet | `DIS.SORCERY` | own | The sheet is the performer’s own advertisement |
| the printed sheet | `OCC.PLAYER` | own | The sheet is the performer’s own advertisement |
| Ju(an) diaz suelto, lawyer | `OCC.SERVANT` | other | He defends the accused woman, and attacks the word of a maid who testified against her |
| Yzuf | `REL.RENEGADE` | own | In the play he left Christianity for Islam, and is one of those the word names |

## Donde no coinciden las dos lecturas

| De quién | Primera | Segunda | Queda |
| --- | --- | --- | --- |
| antonia martinez | `OCC.SERVANT` | `DIS.SORCERY` | `DIS.SORCERY` |
| esperança de torres | ninguno | `DIS.SORCERY` | `DIS.SORCERY` |
| other women | ninguno | `DIS.SORCERY` | `DIS.SORCERY` |
| other animals found with them | `COM.GITANO` | ninguno | ninguno |
| Juanes de Echeverría | `COM.AGOTE` `LEG.FOUNDLING` | `COM.AGOTE` | `COM.AGOTE` `LEG.FOUNDLING` |
| Pedro de Campos | `LEG.GALLEY_CONVICT` | ninguno | ninguno |
| some people | `MOV.VAGRANT` | `LEG.FOREIGNER` `MOV.VAGRANT` | `MOV.VAGRANT` |
| Esteban | `LEG.BANISHED` | ninguno | ninguno |
| Esteban, with another constable and a clerk, | `LEG.BANISHED` | ninguno | ninguno |
| Casamico | `LEG.ENSLAVED` `MOV.FUGITIVE` `REL.MUSLIM` | `LEG.ENSLAVED` `REL.MUSLIM` | `LEG.ENSLAVED` `MOV.FUGITIVE` `REL.MUSLIM` |
| Pedro and Teresa, black, | `LEG.ENSLAVED` `ORI.NEGRO` | `LEG.ENSLAVED` `LEG.FREED` `ORI.NEGRO` | `LEG.ENSLAVED` `LEG.FREED` `ORI.NEGRO` |
| the paper | `OCC.PLAYER` | `DIS.SORCERY` `OCC.PLAYER` | `DIS.SORCERY` `OCC.PLAYER` |
| Andrés de Alcázar | `LEG.BANISHED` | ninguno | ninguno |
| Miguel Reinal | `MOV.VAGRANT` `OCC.SOLDIER` | `MOV.VAGRANT` | `MOV.VAGRANT` `OCC.SOLDIER` |
| the unwary women | ninguno | `OCC.SEX_SELLER` | ninguno |
| the women | ninguno | `OCC.SEX_SELLER` | ninguno |
| Catalina Tarongí | ninguno | `COM.XUETA` | ninguno |
| Onofre Aguiló, Francisco Tarongí and Miguel Cortés | ninguno | `COM.XUETA` | ninguno |
| foreigners, Jews, Moors, agotes, new Christians, converts and those who are not hidalgos | `COM.AGOTE` `LEG.FOREIGNER` `REL.JEW` | `COM.AGOTE` `REL.JEW` `REL.MUSLIM` | `COM.AGOTE` `REL.JEW` `REL.MUSLIM` |
| Mahoma | ninguno | `REL.MUSLIM` | ninguno |
| slavery in Puerto Rico | `LEG.ENSLAVED` `LEG.FREED` | `LEG.ENSLAVED` | `LEG.ENSLAVED` |
| Antonio de Aguilar | `LEG.ENSLAVED` `LEG.FREED` `ORI.LORO` | `LEG.FREED` `ORI.LORO` | `LEG.FREED` `ORI.LORO` |
| Magdalena de la Cruz | `LEG.ENSLAVED` `LEG.FREED` `ORI.NEGRO` | `LEG.ENSLAVED` `ORI.NEGRO` | `LEG.ENSLAVED` `LEG.FREED` `ORI.NEGRO` |
| Úrsula Forteza | `LEG.PRISONER` | ninguno | ninguno |
| women | `OCC.DAY_LABOURER` | ninguno | ninguno |
| Agustín Cortés, the elder | `COM.XUETA` `REL.JEW` | `REL.JEW` | `REL.JEW` |
| Fausto Maldonado | `OCC.SHEPHERD` | ninguno | `OCC.SHEPHERD` |
| antonio de santa maria | `LEG.ENSLAVED` `REL.RENEGADE` | `LEG.ENSLAVED` `REL.MORISCO` `REL.RENEGADE` | `LEG.ENSLAVED` `REL.RENEGADE` |
| Gabriel Cortés | `COM.XUETA` `MOV.FUGITIVE` | `COM.XUETA` | `COM.XUETA` |
| the Indians of those provinces | `DIS.REBEL` `ORI.INDIGENOUS` | `ORI.INDIGENOUS` | `DIS.REBEL` `ORI.INDIGENOUS` |
| widows, orphans and wretched people | ninguno | `POV.ORPHAN` | `POV.ORPHAN` |
| her mother, an african | `LEG.ENSLAVED` `LEG.FREED` `ORI.OTHER` | `LEG.ENSLAVED` `ORI.OTHER` | `LEG.ENSLAVED` `ORI.OTHER` |
| the head of the Chinese | `ORI.OTHER` | ninguno | ninguno |

Además, al revisar, se quitó un grupo que el papel no da a la persona en cuatro casos, y se completaron los de Eleno de Céspedes.

## Las que se quedan sin colocar

| De quién hablan | Frases |
| --- | --- |
| Joan Vidal, merchant, | «Itaque amodo sitis, dicamini et reputemini civis honoratus dicte civitatis» (`SC-4463b9e3cfcb`) |
| anybody | «no gos ni presomescha comprar de nengun catiu o catiua» (`SC-ff6a6370b9ec`) |
| the widow of Alcocer | «por husurpar el dicho su hijo lo abia enbiado a la villa de medina del canpo» (`SC-678e22b61b00`) |
| the owners | «se den las gracias en su nombre á los expresados señores» (`SC-67548459967e`) |
| the court | «hurto de una cerda» (`SC-b9e5fc1a06df`) |
| the nurses | «ya aumentándolas su retribucion, hoy harto mezquina» (`SC-ea894d2977e0`) |
| the court | «robos en despoblado» (`SC-79167a5573aa`) |
| two mares | «Señas de las caballerías robadas» (`SC-f372d434f007`) |
| Francisco Lazcano | «Mal tra to de Palabra y obra al Piloto Ma yor» (`SC-d5c9cabac0f5`) |
| Francisca de la Iglesia and Felipa Díez Barreña | «serán declaradas rebeldes» (`SC-1b20c1bdd104`); «hurto de pañuelos de seda en el comercio de D» (`SC-3b957d639825`) |
| Joan Mateo Macil, her husband, | «dela dilapidacio(n) y mal gouierno quel dicho su marido ha fecho» (`SC-354c1544cf0b`) |
| Émile Violard | «He sido robado como pudiera haberlo sido en la calle de la Lyre» (`SC-29b1af75278d`) |
| Ramón Santa María and Pedro Iglesias | «será declarado rebelde» (`SC-69ffde0f0784`) |
| the count of Salazar | «arrancar de quajo la cizaña y gramen, que sembro por los angulos de la Catholica España» (`SC-d05e91701524`); «entendio en purificar la tierra» (`SC-f2685de6cdfc`) |
| the court | «robo de dinero á Pascual Araguas de esta ciudad» (`SC-a1484730329a`) |
| Consuelo Pardo Moreno | «será declarada rebelde» (`SC-01aa2ea10984`); «hurto» (`SC-696f5d02576b`) |
| Agustín Treviño | «por ser el dicho agustin de treviño persona poderosa» (`SC-03bae5d74e74`); «por bejar e molestar a su parte e porque no pudiese seguir el dicho pleito» (`SC-9281c9563421`) |
| anybody | «no resulta c» (`SC-399e52497def`) |
| the parents and grandparents of Jacinta | «son Christianos Viejos» (`SC-7f7c6ec532d3`) |
| the court | «estafa á varios vecinos de esta poblacion» (`SC-38413b0aa2b0`) |
| the illness | «que el mal se habia presentado en algun otro punto de la poblacion» (`SC-f7a48618714f`) |
| three unknown men | «robo de dos caballerías de la propiedad de Ramón y Victoriano Martín» (`SC-96b902ed5e0b`); «serán declarados rebeldes» (`SC-bb91a73e8626`) |
| the court | «hurto» (`SC-a51850bf0b3c`) |
| the court | «hurto de un caballo de la pertenencia de D» (`SC-40af3587610a`) |
| José Virosta | «sustracción de una yegua de la propiedad de Froilán Fernández» (`SC-0fe43a74e6fe`); «será declarado rebelde» (`SC-8ddf48a48645`) |
| María Hernández | «por hurto de caballerías se instruye en este Juzgado contra María Hernández» (`SC-ce7f62d97a24`) |
| Laurens Arboucau | «apres auoir receu les sacrements» (`SC-9f30e6360303`) |
| the islanders | «peligrosos de Incursiones delos moros dela dicha barberia» (`SC-a88e42ab1d5e`) |
| Alemanda and others | «por hauer seduzido a hun fijo suyo mancebo de poca hedat» (`SC-87f8b9cf2814`) |
| the friars of San Francisco | «los frayles recib(en) en dello muy grand escandalo» (`SC-7cc30e1ffa49`) |
| the court | «hurto» (`SC-618cce8d8726`) |
| Bernat Martí | «mouido co(n) zelo del seruicio de dios y n(uest)ro» (`SC-bd475d27d56c`) |
| Joan Conrador | «catholich e bon xp(ist)ia segons se afferma» (`SC-95215841538d`) |
| the town | «ynfestados en grande opresion. de los caribes» (`SC-8c9347f13397`) |
| the brawls of before | «se han evitado las riñas y disgustos que antes solian ocurrir» (`SC-b4baa482947a`) |
| the wet nurse | «de arreglada y probable conducta» (`SC-22f18e507ac8`) |
| the judge José Miguel Henares | «por el celo y actividad con que ha sustanciado treinta y siete causas de vagos» (`SC-8b9887c30fd6`) |
| Francisco González Lasarre | «la causa qu e se sigue contra Francisco González Lasarre sobre tentativa é® robo y lesiones» (`SC-5c66fea1cdb2`) |
| Gómez Fajardo | «li tenia hun sclau negre contra sa voluntat» (`SC-d57710d8be06`) |
| God | «p(ar)a de [sic] q(ue) me sirve, sino puedo usar de mi libertad» (`SC-b222cdfd33cb`) |
| the witnesses, prisoners for grave crimes, | «observaron q(ue) hablaban en las declaraciones con moderacion, verdad, y pureza al parecer» (`SC-513ec0346605`) |
| the court | «robo de vasos sagrados en la iglesia parroquial de Contamina» (`SC-296a4abb7492`) |
| Ruperto Prieto, priest, María de Celis and Esteban Aparicio | «de los asesinatos de D. Ruperto Prieto, Cura de Belbimbre» (`SC-9f6b26136393`) |
| José Moreno Sanz and Félix Ortega García | «serán declarados rebeldes» (`SC-2848a4d8a95e`); «robo» (`SC-8ac23a810561`) |
| the creditors | «le molestarian a el» (`SC-5eaa61fdb691`) |
| Juana and her children | «la muger Juana, y los hijos se pueden llamar sin padre» (`SC-2fbac1c81c95`) |
| the other horse doctors | «presume le avian acusado falsam(en)te» (`SC-0496b4da388b`) |
| the king | «piadosa justificacion de S. M.» (`SC-40a121caa59e`) |
| Fr. Juan de la Cruz | «religioso observante, de buen porte, y de exemplares costumbres» (`SC-9f64b61f2e19`) |
| Fr. Miguel de la Soledad | «tener vastante viveza interior» (`SC-534916fcd2f2`); «Yo soi un Pobre- colegial ê ignorante» (`SC-57aece5e20bf`); «es sujeto fide digno» (`SC-76a6855a1f65`); «de vastante Capazid(a)d. Razon y Compostura» (`SC-e88fba6f0df7`) |
| her husband | «habiendo sido el marido declarado rico en otro incidente igual» (`SC-d9ce9b3cd675`) |
| those present | «quedando todos admirados y complacidos al mismo tiempo de la rápida instruccion» (`SC-3ced9f32772a`) |
| Roque González Moreno, Ramón Leganés Sanz and Bernabea Moreno Ortega | «serán declarados rebeldes» (`SC-57f88884508c`); «expendición de moneda falsa» (`SC-9c65feb5d7f4`) |
| Rosa Maurel | «personas que la abonen» (`SC-24438a735d89`) |
| Agustín Pardo Moreno | «se le declarará rebelde» (`SC-aa5896e6965d`); «hurto de telas y otros géneros» (`SC-fa5be73afeca`) |
| Florencio Salgado | «ha concedido generosamente la libertad á su esclava Dolores» (`SC-e623b4fc042d`) |
| the court | «robo de las caballerías en la noche anterior» (`SC-b7f8a3b917d6`) |
| Mari Hernández and the husband | «ella y el dicho su marido fueron conquistadores desa dicha Nueva España» (`SC-2b25c273ac5e`) |
| the court | «hurto de tres jumentos de la propiedad de Ildefonso Rubio Martín y otros» (`SC-c2854f913256`) |
| Tomás Rodrigo, el Cabezón, and others | «sobre hurto de una cartera» (`SC-487e0fd6fd99`) |
| ruffians and their friends | «mulieres per vim rapiunt percuciendo et vulnerando eas» (`SC-962f87eff1f2`) |
| the court | «robo de reses lanares á Manuel Clemente Estuñiga» (`SC-fba8e8e53b03`) |
| many towns of Castile | «dellos se aprovechavan muchos pueblos en Castilla de carnes para matar, y de quesos e manteca» (`SC-25deb5046345`) |
| the court | «tentativa de hurto» (`SC-608b5ae075ee`) |
| Joan Aymeric | «haueu Impetrades dela Magestat del Rey n(ost)re senyor surreptitiae et obreptitiae certes letres» (`SC-b0ada9fb14eb`) |
| whoever uses children, the mad or cripples to beg | «da siempre al que lo realiza el carácter de maleante» (`SC-41382f3b891a`) |
| the court | «hurto de un bolsillo con 23 escudos á la Cárdenas» (`SC-da2be0259159`) |
| the court | «robo al mismo» (`SC-7ee52202a0fd`) |
| Antonio Martínez | «será declarado rebelde» (`SC-3afe7686ea27`); «estafa de 45 pesetas á Ramón Martínez Ruescas» (`SC-b5fcb299b34a`) |
| women of the tobacco factory | «los nombres de las muertas en la catástrofe ocurrida el 3 del actual en la fábrica de cigarros» (`SC-c2aaf6dd310a`) |
| the court | «robo de vasos sagrados en la única iglesia de Morales de Campo» (`SC-cdbf052c7006`) |
| the owners | «se den las gracias en su Real nombre á los expresados señores» (`SC-dd0335f7cdf6`) |
| Catalina Vaguer | «fue por miedo q(ue) la dec(laran)te le tenia, y amenazas» (`SC-1d91c0ee9dfb`) |
| María Caballero | «personas que la abonen» (`SC-8779c041023a`) |
| Juan Martínez Antón, Félix Moreno Sanz, Felipe Collado Navarro and Segundo Collado Cruz | «por haberles ocupado llaves ganzuas el día 29 de Mayo de 1882» (`SC-fba39eb35538`) |
| God | «Dios no es Padre de misericordia» (`SC-27f92e932251`) |
| her being a woman | «atendida la fragilidad del sexo» (`SC-ca548bc8a98a`) |
| Bautista | «vendía en su botica escamonía falsa e almizque mesclado» (`SC-622621479741`) |
| Doctor Julián Gutiérrez, chief physician, | «el dicho dotor le tiene grande enemiga e le procura todo el mal que puede» (`SC-af0b0f8ce3ea`) |
| what Bautista did | «dinas de puniçión e castigo» (`SC-ea5e4084a038`) |
| Inés de Iniesta | «syendo ella e el dicho su marido fidalgos de solar conosçido» (`SC-91261bf54bad`) |
| the women who went with her | «çiertas mugeres onrradas» (`SC-2ccbb5a7d439`) |
| the law of the Christians | «la ley de los Xp(is)tianos es toda vna» (`SC-6132101126ec`) |
| the surgeon | «hizo Juicio que el Zirujano habia Cooperado en este vrto» (`SC-676066f2763b`) |
| whoever has cross and baptism | «en teniendo Cruz y bautismo son Xp(is)tianos» (`SC-0e2208422054`) |
| a mule of Pascual García | «sobre robo de un macho á Pascual García» (`SC-9ad57231f841`) |
| Isabel Cortés | «era christiana de todo coraçon» (`SC-5cb91122704f`) |
| the court | «hurto» (`SC-4483ec6578f9`) |
| the court | «robo do caballerías» (`SC-c14c7ff78e8b`) |
| the king | «el tierno ánimo de S. M. puede tolerar cuando se trata de hacer bien á sus desgraciados vasallos» (`SC-434a433ceb2a`) |
| the grandfather of the prosecutor Milià | «hera honrrado honbre» (`SC-5f3c7a0dc0b5`) |
| the sister of Miquel Gual | «la qual hizo degollar en una heredad que tenia» (`SC-7a6e4a534e3d`) |
| Colonel Keene | «la otra mitad fue renunciada voluntariamente por este en favor de Kessel» (`SC-cf6cf090c159`) |
| the court | «robo de dos machos de labranza en el pueblo de Palacios de Campos» (`SC-5dd0fbdc4212`) |
| Agustín Tulla | «le sobrebinieron tales accidentes q(ue) no pudo bibir» (`SC-6d04422842d1`) |
| the physician's wife and children | «por temor dela pestylençia» (`SC-73d69b8a601e`) |
| Francisco | «e la trata mal echandola de casa e tomandola toda la hasienda» (`SC-fcc86a4aa49c`) |
| Francisco de Cárdenas | «tomo por mançeba a vna Fran(cis)ca muger casada» (`SC-35632fac0a0a`) |
| Isabel | «la ha de matar» (`SC-fa916f1ad443`) |
| Isabel | «ha dado de comer ael y asu muger y fijos mucho tiempo» (`SC-69a2a2296e82`) |
| Bartolomé Jiménez Dubal, the Lame | «por delitos de doble homicidio, disparos y lesiones» (`SC-dad9ad580be1`) |
| Pere Grenon | «el dicho pere grenon touo Justa causa dela matar» (`SC-3eef26df021f`) |
| Pere Grenon, her husband, | «estando ella ala muerte confessada e comulgada el dicho pere grenon le dio d(e) punyaladas» (`SC-4a1a556bacd1`) |
| ruffians and bad people | «rufiani ribaldi mali p(er)soni damnificareli» (`SC-eb39f56c540a`) |
| the three women | «quien las recibió con el mayor agasajo y ternura» (`SC-ea07d17e740f`) |
| the king | «evidencian el paternal amor del Rey á todos sus vasallos» (`SC-8a83fd09d0ac`) |
| the court | «hurto de dinero» (`SC-5b19ad6237c3`) |
| Fernando de Hoyo | «podays tener e tengays el dicho / esclavo» (`SC-5f1a0aa5d407`) |
| that he bought Isabel for his mother | «era cautela el querer dezir que no la avia conprado para juana rodriguez su madre» (`SC-b15d471ff5c9`) |
| Antonio Poza Rodríguez | «expendicion de monedas falsas» (`SC-ed08d7af4544`) |
| Garcia | «ab los Jornals e treballs del dit sclau» (`SC-7f8098fabd7d`) |
| the captain and his mother | «personas rricas y poderosas en la dicha villa» (`SC-ed2e45b7c70f`) |
| Juana Juárez, José Torres Carrillo and Diego Torres Juárez | «hurto de» (`SC-ac7cfe32fb29`); «se les declarará rebeldes» (`SC-cf650b9ff24a`) |
| the lord | «haver a vuestras manos los dichos malfechores y aquellos tengays bien guardados» (`SC-2aaba26e7225`); «algunos delos malfechores se Recogen en vuestra casa» (`SC-4909d48c792d`) |
| the court | «robowle una mula á Rufo Flores» (`SC-6353f5929de1`) |
| the inquisitors | «estos leones infernales» (`SC-5584930b0de9`) |
| the owners | «se den las gracias en su Real nombre á los expresados señores» (`SC-592d7bb73c97`) |
| the women | «ser casadas honradas» (`SC-c0d7e2915d1c`) |
| the Spanish crew | «resolvieron salvar á los pobres moros ó perecer junto con ellos» (`SC-5ede3197ff59`) |
| albali | «albali xpiano viejo» (`SC-40cc5bbfa2da`) |
| Sabina Simón | «personas que la abonen» (`SC-8ed50a60e881`) |
| Pere Caldés | «ab sa Industria ha augmentada e redreçada la moreria» (`SC-7f139da0147b`) |
| the villages | «stan tan dirruydos y perdidos» (`SC-ebf5a6f4d4f6`) |
| Matilde Solís Sánchez | «por hurto contra Matilde Solís Sánchez» (`SC-eeb248aa466d`) |
| Antonio Cabrillana Jiménez | «hurto de sombreros y bacalao» (`SC-386a477854dd`) |
| Antonio Cortés Zamora | «será declarado rebelde» (`SC-3190092c76e2`); «hurto de mineral» (`SC-e2eeafe62d5e`) |
| the court | «hurto de cerdos á Sinforiano Herrero» (`SC-e412fd09d53d`) |
| Beatriu | «aufugit et se recepit In domum illius et bona quedam mobilia» (`SC-cf358081b0ec`) |
| Francesc Sirvent | «persuasione prava ac suggestione pessima Induxit dictam beatricem» (`SC-0b8dd73fcb2e`) |
| the court | «robo de una yegua á D» (`SC-95397f66439e`) |
| the court | «hurto de dinero á Cármen Colomina» (`SC-0c2a79a948db`) |
| Francisca Rodríguez Amador and Juan Rodríguez Amador | «hurto á Fernando Samper» (`SC-55da8df2cae1`) |
| José Heredia Cortés | «será declarado rebelde» (`SC-cb99d6d0e7d9`) |
| Juan de Junco | «hijodalgo de buena vida e fama» (`SC-42f68d3f0e89`) |
| elbira albarez | «la qual esta mala e sangrada» (`SC-cc94965a9815`) |
| Gerónimo Coronas | «Geronimo Coronas sirvio los años que refiere» (`SC-0311717109ce`) |
| the widow | «con extrema necessidad y sin poder dar estado a las hijas» (`SC-a81e0e90438a`) |
| women who lose their husbands | «en perdiendo las d(ic)has mugeres a sus maridos perdían con ellos sus haciendas» (`SC-38fc223f9933`) |
| Francisco Pardo Moreno | «robo de dos yeguas á Lorenzo Muñoz» (`SC-95f08912262c`); «se les declarará rebeldes» (`SC-df629ad1bf62`) |
| the court | «robo» (`SC-1ea95213b8fa`) |
| José Merino | «Con fin, y intention, q.e los suso dhos regalas- sen al Confessante» (`SC-322ee11afe88`) |
| the licentiate | «le llevastes de cohecho quatro ducados» (`SC-9a138b70dbaa`) |
| Vergara and his Spaniards | «los malos tratamyentos que hazian alos d(ic)hos naturales della» (`SC-bdcc6b003f2a`); «malos tratamyentos que hazia El d(ic)ho capitan Vergara y sus soldados» (`SC-cc210aa5e767`) |
| to throw Vergara out | «fue serviçio de dios n(uest)ro señor y de su magestad» (`SC-8ce5d853c063`) |
| people sent to mend their ways | «95 personas de las que destina el Gobierno por tiempo limitado para enmienda ó correccion de sus costumbres» (`SC-3690bf0b7d87`) |
| the common people | «los delinquentes, que el Vulgo tiene p.r Heroès» (`SC-83dd0702d84c`) |
| the authorities | «Las Autoridades harán desaparecer las tapias que separan los cementerios civiles de los confesionales» (`SC-95e89834856e`) |
| the municipal cemeteries | «Los cementerios municipales serán comunes a todos los ciudadanos, sin diferencias fundadas en motivos confesionales» (`SC-c2a7d94bdb41`) |
| Joan, if justice finds it so, | «restituyr e pagar aquell / o lo Just preu» (`SC-fed7c24a6874`) |
| Bartolomé Martí Marco | «hurto dedos conejos» (`SC-47440b4d6809`) |
| her father's line | «de parte de su padre son españoles y christianos biejos» (`SC-6f44b9509d38`) |
| the Inquisition of Toledo | «declare la dicha Luysa Nuñez aver sido Hereje» (`SC-94221d683c1a`) |
| Andrés | «os asoluieron de la ynst(anci)a y os mandaron soltar» (`SC-5c9362a6624e`); «vna comadre le diese alg(uno)s bebediços» (`SC-9b2ce2ad52c1`) |
| other animals found with them | «en unión de otras substraídas el día anterior en el Cortijo “Las Monjas”» (`SC-1d298b7e885d`) |
| maestre Alonso | «como maestro en el dicho arte e çurujano e deseoso del bien comun» (`SC-e6c3a22ca8fd`) |
| Petra Ortega Fuentenegro and others | «sobre expendición de moneda falsa contra Fetra Ortega Fuentenegro» (`SC-40d091d4808d`) |
| León de Iturralde, his father, and Joseph, his uncle | «siruio el ofizio de Rexidor» (`SC-e5b46b2a2ae4`) |
| María de Echeverría, mother of Juanes | «siendo hija dalga nottorio de Sangre» (`SC-13a69d8aba95`) |
| Pedro de Campos | «vendiades en v(uest)ra tien da el falso» (`SC-36e6d5e416ba`) |
| Cristino López | «robada á Cristino López una burra» (`SC-3f650d51d3d4`) |
| Juan Francisco Hernández y Jiménez | «recayendo sospechas de que el autor de dicho robo lo haya sido Juan Francisco Hernández y Jiménez» (`SC-d7a409bf4b07`) |
| a mule and a hinny | «sustraídos la noche del 28 de Diciembre último» (`SC-e9721ce1e98a`) |
| Juan Sabas, Dolores Pons and María Ballester | «serán declarados rebeldes» (`SC-51b7e30843c9`); «hurto Juan Sabas» (`SC-9b817422a335`) |
| the owners | «se den las gracias en su nombre á los expresados señores» (`SC-ee2b60201ba8`) |
| the owners of the list | «los propietarios de esclavos comprendidos en la siguiente relacion han manumitido á los siervos que la misma indica» (`SC-63125f37cfc6`) |
| Beatriz Guiera | «lugar honesto e seguro donde este en su libertad e se pueda saber la verdad» (`SC-b68d8c0b565e`) |
| Julián García Mas, Bibiano Moreno and Juan Moreno Mas | «declarados rebeldes» (`SC-48c37e2e6fc2`) |
| the court | «robo de géneros de comercio á Pedro de Dios Cardaba» (`SC-5cbaf83a3632`) |
| the honest women | «p(er) llur conuersacio e vicinitat no puguen rebre algun dany e mal costum» (`SC-09637bc0669b`) |
| the officer Francesc Franc | «en vestir lo com stigues despullat e fahent lo curar com se hagues trencat lo bras» (`SC-3514d1c99229`) |
| the town | «per que bolossa que los christians agossan lor cimiteri prop l'autre de la vila» (`SC-a71c5e427f16`) |
| the court | «expendión de billetes del Banea de España falsos» (`SC-7139119f3085`) |
| Gaspar Marco | «atendiendo à mi total indigencia» (`SC-9c6af24d5ce3`) |
| the lands of the colony | «en aquellas tierras idólatras» (`SC-831744d37ada`) |
| the court | «hurto de un burro de la propiedad de Pablo Barrihuete en término de Seseña» (`SC-52bfb1a28c35`) |
| the witnesses | «heran menores de cinco y seis años que no tenian entendimiento ni rracon» (`SC-964342e5c46f`) |
| the court | «hurto» (`SC-861bfcd3ac4a`) |
| Saubat de Harosteguy and six others | «Receus a participer aux charges municipalles et honneurs de l’églize comme les autres habitans» (`SC-e6ca63e5ac21`) |
| Hilario Cabrero and José Iglesias | «será declarado rebelde» (`SC-ffb5e6f6694e`) |
| many people of bad life | «tambien muchas personas de mal vivir» (`SC-67f5687538c4`) |
| Joan | «por obedecer los mandami(en)tos reales huuo de embiar su muger con seys hijos» (`SC-6cbfaf0bfd02`); «queda destruydo y sin remedio ni facultad» (`SC-8bed79be5a8e`) |
| Antonio Martí | «en causa contra el mismo sobre hurto de aquellos efectos» (`SC-0bb008b03aa4`) |
| Ju(an) de paredes | «es forastero» (`SC-0d3e17500be3`) |
| miguel gutierrez | «miguel gutierrez esta malo» (`SC-b499f02913a1`) |
| Pablo Virosta Fernández and Antonia Altivérez Mena | «expendición de moneda» (`SC-67917c8a8282`) |
| Manuel de Abajo | «Manuel de Abajo autor de la muerte dada a dho marido» (`SC-3260cf17d0a4`) |
| Joaquín Rubio Ojeda | «será declarado rebelde» (`SC-449cdc3783ac`); «hurto de una burra de la propiedad de Pedro García Parra» (`SC-9ad07d36560f`) |
| the widow | «qe no me qerya ber pyntado en una pared» (`SC-2963a020f3ac`) |
| the court | «hurto» (`SC-ea597dc16425`) |
| some leading men of the council | «porque les dan e sirven con potros e bacas» (`SC-13c1db9fa0bf`) |
| Isabel Pomar | «procuraba bender sus bienes para haser fuga» (`SC-463443d7a204`) |
| the sisters | «por la codicia de vender sus bienes harian instancias con el» (`SC-7e14c5b23bb5`) |
| Esteban | «con esta ocassion La sacastes Un corte de damasco» (`SC-bf04bb2cd855`) |
| Esteban, with another constable and a clerk, | «diciendo llevavades orden de don Ant(oni)o Chumacero» (`SC-bdd16696ad66`) |
| Luis Garrido | «sustracción de varias varas de paño á Garlos Sáinz» (`SC-1363fbd0106e`) |
| Antonio Rodríguez | «le mataron un caballo y un negro que valian mas de ochoçientos pesos» (`SC-43f195cfe2e0`); «benian muy perdidos» (`SC-91e0442f69d5`) |
| the court | «hurto dé una muía de la propiedad de Ramón Collado Fernández» (`SC-029e335afafb`) |
| the illness of Juan Mateos | «cierto es q(ue) son echizos» (`SC-3fda6ca666b4`) |
| the sons of Gabriela Díaz | «tenian en la republica empleos honorificos» (`SC-a9856fa69eb4`) |
| some barons | «hanc opp(re)ssionem et Iniquitatem com(m)itti» (`SC-ad912cccb9d6`) |
| the court | «robo de géneros y de una caballería menor» (`SC-b0ff1abb68c7`) |
| the court | «hurto de una yegua de la propiedad de Cirilo Jiménez» (`SC-b44ffd9e8827`) |
| Andrea de Grimaldi, merchant of Genoa, | «Andree de grimaldis mercatoris Januensis persubventus humanitate precio Centum et octuaginta ducatorum» (`SC-e69a8ec39bcf`) |
| Diego de Mirade, a merchant, | «charitate trecentis sexaginta(?) ducatis precio» (`SC-7fdf5eeda017`) |
| D(o)n Miguel de unda | «yndispuesto En la Cama» (`SC-02c1347741ce`) |
| D(o)n Pedro Marjalizo Pizarro, commissary | «Confiamos de su inteligencia el acierto» (`SC-800a422468a5`) |
| D(on) Pedro Fernandez Del Poço, notary | «un sacerdote christiano biejo» (`SC-27560450bf1f`) |
| Juan del Villar sabariego, notary | «enfermo Por asi haberlo significado» (`SC-1d2cc094a12a`) |
| the Juan of the entry | «dende niño mal iclinado, y ladron» (`SC-d5993757963e`) |
| Pere de Verí | «quandam ancillam nomine peretam habet que In possessione erat et est ut asseritur servitutis» (`SC-88be376ec9fe`) |
| Manuela Fernández | «y la abonarán» (`SC-6f664413f665`) |
| Valentina Cipriana Cabezudo Fernández and María Agustina Moreno Sánchez | «hurto de pañuelos de seda» (`SC-25a0bc3c584f`) |
| the court | «hurto de caballerías» (`SC-de8d859756ce`) |
| those of the villages | «engañado los de la Aldea a creer» (`SC-47c6bd567ff1`) |
| the guards | «se pusy/eron a mucho peligro» (`SC-d7a4e56639ee`) |
| Juan Antonio González | «el Montañez se emborrachaba Con frequençia» (`SC-b69e41484b44`) |
| the Navarrese | «pourveu qu'il ayent des Certificatz Comme ilz ne sortent point de race ny de mélange» (`SC-9f63e8f0f8ec`); «passent tous pour Nobles» (`SC-ea98ee72d10d`) |
| the people of the kingdom | «deviendroient tous suspectz de sortir de leur race ou d'y Etre melés» (`SC-2754b829ac5a`); «se rendroient le mépris et L'aversion de L'espaigne» (`SC-55d5ebed4329`) |
| doctor don francisco de balderama y haro, oidor | «como juez de los comediantes da liçençia al dicho Juan roge para que use de sus abilidades» (`SC-0b6e4d1888fd`) |
| people | «la octaua marauilla de el mundo» (`SC-79c1fac8d28c`) |
| the count of villaunbrosa | «el dicho Juan roge sus abilidades. en el coral de la mon teria de sebilla» (`SC-4cf031d55a8e`) |
| Narciso Vicén | «sobre robo y n muerte» (`SC-8cdc2da0adaf`) |
| the court | «sustraccion de un cajon» (`SC-7e320738609d`) |
| the court | «hurto de dinero á Silvia de la 9eña» (`SC-a74066166bc0`) |
| José de Elbo | «El artista D. José de Elvo ha cedido para que se rife en el Liceo» (`SC-610d88f76147`) |
| the people of Zazuar | «a ningunos xitanos bagamundos en juntas ni conpañias» (`SC-352af00655c5`) |
| Alonso Cascales de Guadalajara | «la enfermedad e yndispusiçion que tenya hera una fistola antigua» (`SC-26c615a8bb4d`) |
| Andrés de Alcázar | «con cudiçia de ynterese que pretendia aber» (`SC-ecb5220edcd9`) |
| the witnesses of Miguel Rodríguez | «testigos fidedignos y mayores de toda exçeçion y xpianos viejos» (`SC-63b729d2ca47`) |
| all people | «todos los honbres nacen libres» (`SC-ee53bdcb206f`) |
| Francisco Salgado | «aberlos preso y maltratado de Palabra» (`SC-3933640583c0`); «por aver exçedido de la tasaçion y cobrar mas Vna gallina» (`SC-648ea1ae783a`) |
| unknown men | «robo de caballerías á Consolación Pedrajas» (`SC-df823f3442de`) |
| the daughter | «conbiene que sea apartada de la dicha su madre» (`SC-2aa197409328`) |
| Llorenç | «Jatsesia p(er) lo dit sponent li fos feta bona conpanyia» (`SC-170586b8bcd1`) |
| the court | «hurto de caballerías» (`SC-69b2752fadab`) |
| the court | «hurto de un macho y una muía á Cristóbal Sánchez Abril» vecino de» (`SC-f12c44ec8eff`) |
| the three men | «por hurto de caballerías» (`SC-e17c9f50f6b3`) |
| Juan de los Llanos and his family | «diziendo que eran traydor(e)s» (`SC-efafcf98beb7`) |
| the court | «estafa de varios géneros de comercio» (`SC-ea6983e3b7c7`) |
| the court | «hurto de caballerías» (`SC-2f7e8f8cb054`) |
| Francisco Aragón and Cipriano Fuentes | «sustraccion de una burra» (`SC-f17f8531171e`) |
| Salvador Menero and Juan María Fernández | «á la busca y captura de dichos penados» (`SC-dc8004abc548`) |
| Vicente Gabri Broto and Esteban Navarlaz García | «ser declarado rebelde» (`SC-9813b7f6ac39`); «hurto» (`SC-d787b075646d`) |
| the governor | «condolido de su situacion, los socorrió» (`SC-afa61c8fb931`) |
| the lawyer | «Alfaquino dictorum agarenorum procedendo» (`SC-6b307205c5e5`) |
| the unwary women | «los crímenes que la desesperacion hacia cometer á las incautas víctimas» (`SC-b457f08cb0b1`) |
| the women | «impreso en su frente el anatema público por el primer desliz que cometieran» (`SC-4857e0516898`) |
| the creditors | «la molta congoxa en que los de la part forana estan a causa de la vexacio» (`SC-714877f4da3b`) |
| the people | «los poblats son venguts en molta inopia e necessitat» (`SC-51ef23165b57`) |
| the master | «le heriria y mataria si ubiese de yr a su poder» (`SC-a3935760adb8`) |
| healthy people | «cuidarán de inculcar el riesgo que en su salud corren las personas sanas cuando se unen en matrimonio con las contaminadas del mal» (`SC-89f43e0b5e01`) |
| the court | «homicidio» (`SC-5ad6e27e3cbb`) |
| Catalina Tarongí | «siendo tan enemiga de los Christianos, y tan Amiga de los Judios» (`SC-1716d2c54002`) |
| the country | «es por sí sola bastante á librarnos de algunos miles de patriotas» (`SC-74bc3baa3dc8`) |
| labriego | «rústico labriego» (`SC-267e02063bb1`) |
| Manuel Cao Nieto | «será declarado rebelde» (`SC-87e9e4913f54`); «hurto Manuel Cao Nieto» (`SC-9f16b0606f09`) |
| Onofre Aguiló, Francisco Tarongí and Miguel Cortés | «porque se preciavan de mas sabios de dha ley» (`SC-436c77dcc3fe`) |
| Antonio López García | «hurto» (`SC-d24f4b401999`) |
| Baltasar Aránguez Berzal | «hurto de un pollino» (`SC-caaab3abea93`) |
| the court | «hurto de caballerías» (`SC-ff8fb2912649`) |
| some children come into the world with | «seres en cuya frente habia estampado la marca de la reprobacion y la deshonra» (`SC-e37e851ac5f9`) |
| the Christians of Santa Marta | «por quytarles e tomarles el oro les cortavan las orejas e las narizes» (`SC-8c5b8ccc7f29`) |
| Andrés de Loydi | «ansi solo obiera seydo con animo de le ynjuriar el dicho libelo» (`SC-db564497bd0b`) |
| the court | «hurto de una cubierta para aparejo» (`SC-75bdcc71395a`) |
| a cause of freedom | «mayormente en causa favorable e tan faborable como hera la libertad» (`SC-962cbddbe4a3`) |
| many children of his age | «muchos de hedad del dicho su menor solian tener discreçion» (`SC-ef7139b9f168`) |
| the author of the ballad | «le juzgan por sospechoso de vehementi in fide» (`SC-eb8108a4abab`) |
| the ballads | «son de mucho escandalo â las q(ue) los leen» (`SC-abe87d914dd0`) |
| the neighbours of "Venagallas" | «por aver desconfiado de S. M. por la falta de agua» (`SC-6551b7164dbc`) |
| those who write such ballads | «compuestos por personas ignorantes de lo mismo, q(ue) explican» (`SC-d7e68cda5ec0`) |
| Manuel de Valdivieso | «no lo es del declar(an)te sino es de q(uie)n le engaño» (`SC-008b472d43fb`) |
| Dionisio Blanco and Manuel Puentenueva, of Burgos | «Dionisio Blanco y Manuel Puentenueva, vecinos de Burgos, por hurto de dichas caballerías» (`SC-cc915cf0ef98`) |
| the court | «robo de caballerías del vecino de Villanueva de Rogas» (`SC-bfa7ee026953`) |
| Ana de la Iglesia, Josefa Albín Francisca and Genoveva Sansegundo | «serán declaradas rebeldes» (`SC-33503ab47128`); «expendición de moneda falsa» (`SC-b07c0c818f58`) |
| the court | «homicidio á Francisco Pettozelli» (`SC-b3a4c63bb377`) |
| Yolans | «sue viduitatis pretextu» (`SC-a05dff934e8f`) |
| many undevout Christians | «los son fets diuersos scarns e enuigs» (`SC-227384e29d9a`) |
| Bernardo Hernando Barrio | «desacato» (`SC-7d03c9bc3156`) |
| Isabel and Pascual | «se ausentaron a essos reynos» (`SC-4de1b38c8bcd`) |
| Joan Bou, merchant, | «Joannes bou mercator barchinone pro eo de suo(?) solvit» (`SC-d46ddf8422e6`) |
| the owner of the book | «a truq(ue) de una esclaba / llamada catalina» (`SC-f687e43dc8ea`) |
| the court | «homicidio de Juan Escribano é Higuera y lesiones á su hermano Francisco» (`SC-3428128316f7`) |
| the bishops | «que los Obispos aprouaren, ser buenos y fieles Christianos» (`SC-d5b590548fa7`) |
| the affairs of the kingdom | «tomando buen asiento» (`SC-98f5f5b4da8d`) |
| Manuel Díaz | «como presunto autor del asesinato de Antonia Paz» (`SC-5fcf0c63887a`) |
| Antonio Amat | «los distinguidos meritos y servicios contraidos» (`SC-06b46d3e2094`); «personas sediciosas y perjudiciales del orden publico» (`SC-9a4f12ed44a6`); «persecucion y arresto de vandidos, salteadores, contrabandistas, bagos» (`SC-b7afb58d6b53`) |
| the king of Champa | «el d(ic)ho rrey de chanpan es grandisimo cosario» (`SC-86fb93cc92a4`) |
| Rafael Virosta Fernández | «estafa de 43 escudos á Catalina Santiago» (`SC-5ba826a0373f`) |
| the court | «robo y lesiones al referido» (`SC-07833338ab9c`) |
| God | «q(ue) le servia Dios sino tenia quatro pesetas en su faltriquera» (`SC-4e01673f089a`) |
| the court | «expendición de moneda falsa» (`SC-135498461708`) |
| Pedro Echepare Urrutia | «ser declarado rebelde» (`SC-16954fee3eb9`) |
| the Casino Gaditano | «costea el Casino Gaditano con la suscripcion» (`SC-8d4368c44aed`) |
| the bishop | «con su acostumbrada caridad costeó quanto fue necesario para la manutencion y decencia» (`SC-2a5ec5533acb`) |
| Federico Tébar Moreno | «por robo de varios efectos contra Federico Tébar Moreno» (`SC-71028bb9e308`) |
| the court | «tentativa de expendicion de moneda falsa» (`SC-655f107c16f3`) |
| the court | «robo de una cesta con objetos de quincalla» (`SC-992f34447de0`) |
| Joan Colteller | «per vim et violentiam carnaliter cognoscere volebat Leonorem domicellam» (`SC-736914558b49`) |
| her family | «todos an sido Christianos Bautizados, y confirmados» (`SC-8b3c36923a67`) |
| Catholics | «talia verba nunquam catholici pronuntiant» (`SC-f93afd87bcbb`) |
| Master Lenis | «vir apud bonos et vulgares bone fame et testimonii» (`SC-25f300f31a19`); «multi ex parentella illius sunt reconciliati et condempnati» (`SC-89dfc73d7e2f`) |
| the Christians | «las cerimonias que fan los crestians son ydolatrias» (`SC-36e4a4ceede7`) |
| the Virgin Mary | «que mals bordells puixa ella correr» (`SC-e6ae4da41fa2`) |
| the bailiff | «vos scusasteys de recebir la dicha carta» (`SC-3a1a240a204a`) |
| the image of the Virgin | «que los Christians crean en un tros de pedra» (`SC-0e14f27b5d92`) |
| the inquisitor | «misericordia lacessitus ad gremium Ecclesie ipsum reduxit» (`SC-95102fb3be94`) |
| the law of Moses | «la dita ley era bona e que deu la manava» (`SC-46ce91579e00`) |
| the queen | «nos fa anar per lo mon desterrats» (`SC-940c8dfb008c`); «aquesta vil bagassa de Regina» (`SC-dbf186d5bc90`) |
| the witnesses against Mayol | «quem aliqui falso accusarunt» (`SC-ab38144479bb`) |
| to accuse father and mother | «crea que la persona accusar Lo pare e la mare es peccat» (`SC-8aeb2c418e35`) |
| the court | «hurto» (`SC-9d28a18509f4`) |
| Juan José Gómez Rubira and María | «serán declarados rebeldes» (`SC-5d58e17e91f8`); «hurto de una yegua» (`SC-9100e9b461f4`) |
| the court | «hurto y nombre supuesto» (`SC-96a5fca5705a`) |
| Remedio Gómez Torres and Luisa Heleria Martínez | «hurto» (`SC-d90ad365700c`) |
| Clara de Bustamante | «no solo la ha dado libertad» (`SC-90c140bed806`) |
| the court | «homicidio» (`SC-b088eedd7f12`) |
| the court | «hurto de metales» (`SC-f3327eba41b6`) |
| the late Luis Virosta | «sin que resulte cargo alguno cuanto á los sumariados José Rivera Sánchez y Paulino Alvarez, igualmente que contra el finado Luis Virosta» (`SC-cf53a628316e`) |
| everybody who buys slaves | «comunmente todos los que conpraban esclavos les hechavan yerros por les castigar» (`SC-5d1e1558a94b`) |
| masters | «muy comun llamar los señores a los syerbos ladrones e borrachos» (`SC-47bc7c9be116`) |
| José Ribé y Solé | «será declarado rebelde» (`SC-e144e767a174`) |
| the court | «robo de dos mulas de D» (`SC-cffb38638c16`) |
| the court | «hurto» (`SC-04de2b0330d2`) |
| Francisco Silva | «Francisco Silva se vió desamparado de la Compañía por consultar con otros médicos» (`SC-684883f43c1e`) |
| the court | «robo de géneros de comercio á D» (`SC-84a3ab37c24a`) |
| the court | «robo de dos mulas de la propiedad de Mariano Ortiz» (`SC-52158228d027`) |
| the inquisitor | «el s.or Inqq.or quiere q. condene su alma» (`SC-8a304462c897`) |
| José Merino | «porque no se fiava del» (`SC-a60bf17fd0e8`) |
| the son-in-law | «era muy Jugador, y gastador» (`SC-196115a4f4e9`); «sacò una daga, y la hirio en un braço» (`SC-50ce17aab95a`) |
| her family | «an sido y son xptia nos Viejos» (`SC-dd14d9b7e534`) |
| Nicolás Rubert | «no tenia rason de desirle lo que le havia dicho llamandole Ladron» (`SC-433c68344e4f`) |
| the Dutch | «quitandoles todo quanto traian» (`SC-e5cafd130d0c`) |
| the people of Capul | «se escondieron en los sacatales, y estubieron tan serca dellos que los pudieron muy bien ber» (`SC-81292f9f08a5`) |
| Félix Martin Arjona | «estafa á Manuel Gonzalez Marquez» (`SC-1c01ca2919ae`) |
| the court | «hurto de un bolsillo» (`SC-795f73a2b358`) |
| the children, grandchildren, heirs and relatives of maria aluares | «avya e ovo por Rebeldes e contumaçes» (`SC-27d36c9f6385`) |
| Francisco Cortés Flores | «será declarado rebelde» (`SC-038a99548a7c`) |
| Agustín Pardo Moreno and Atanasio Rodríguez | «en causa criminal que pende contra Agustín Pardo Moreno y Atanasio Rodríguez por robo de caballerías y otros efectos» (`SC-9e88bce8f179`) |
| the whole aim of Ana Valls | «todo su fin fue engañar al Tri- bunal» (`SC-5bf0641a845d`) |
| the prisoner | «este reo que estava enfermo» (`SC-95fd2fac8d78`) |
| Lope García de Zuazo | «mal tratado e pensado y querido matar sin culpa alguna» (`SC-4694ca3405cc`) |
| the people of Toledo | «os manda socorrer al desvalido» (`SC-e362dd422f61`) |
| Isabel Moyá | «le parecia que la havian herido Bruxas que andavan por la casa» (`SC-7a8805d78bef`) |
| Isabel Pomar | «las conoceria, y creheria al confessante» (`SC-e20682bb3fca`) |
| the tribunal | «el Tribunal por dinero se agarraria de una pared encalada» (`SC-720422c2254d`) |
| Lucía Alversal | «personas que la abonen» (`SC-b9b11df44f56`) |
| María Hernández | «hurto de caballerías» (`SC-dc26c6496ffc`) |
| the court | «robo» (`SC-1c3753053084`) |
| José Rodríguez Peláez and Rafaela | «por sustracción de efectos de quincalla de la propiedad del llamado» (`SC-08057f53c1f1`) |
| Juan Gallego and his wife | «son xpianos biejos y rricos y nacidos en Sebilla» (`SC-850686e74b1a`) |
| Juan de Espinosa | «dixo mentis» (`SC-8616e8b59f70`) |
| Pedro de Horbaneja | «soys un desbergonçado» (`SC-a5b1e1db9425`) |
| whoever wants to enter | «se informen antes y primero de su calidad y bondad y linpieça y la haz(iend)a que tiene» (`SC-5ae66bf567a9`) |
| Antoni Riutort | «destierro por tres meses» (`SC-dd21f53db868`) |
| Geronimo Llodra | «perro hijo de perro» (`SC-2685a4143d90`) |
| a Gual | «muy hombre de bien y de verdad» (`SC-a387a012cb57`) |
| the court | «hurto de pañuelos de pita de la pertenencia de Ricardo Chicoy» (`SC-cfdf9a8075ba`) |
| the court | «muerte de Doña Angela Perales y Perales» (`SC-47e4fd017edf`) |
| Fernando Virosta del Oro and a woman | «causa seguida por robo contra Fernando Virosta del Oro y otra» (`SC-ffa8850fd90a`) |
| the court | «hurto se cita llama y emplaza I Juan Martín» (`SC-335b821b60b2`) |
| the court | «robo de caballerias» (`SC-997581590898`) |
| Alonso Ventura Mena, Cristóbal Becerra and others | «otros que no se separaron de mi lado en todo el dia» (`SC-12ab7da5ebb7`) |
| Alonso Ventura Mena, of Pujerra, | «Un Valiente Patriota de Pujerra Alonso Bentura Mena» (`SC-6cf939f4a44b`) |
| the patriots of Cartajima, Júzcar, Pujerra and Igualeja | «por su señalado Valor y Firme constancia en los casos mas arriesgados» (`SC-249d0c9029f4`) |
| Andreu | «hau(er) fet matar en la p(re)sent Ciutat de Barch(ino)na hun germa seu» (`SC-e6640c9ca7a8`) |
| Andreu Maçot | «morta molt Inhumaname(n)t la dona Joaneta madrastre sua» (`SC-4828a27df4fd`) |
| the court | «sustraccion de una burra y rastra» (`SC-50b955ca2f0e`) |
| those who landed | «fehien molts danys en los bens y gent dels poblats en ella» (`SC-92ca077ad745`) |
| some officers of the king | «sot zel de administrar Justicia attent(en) fer algunes vexacions en algunes moreries» (`SC-a7abd52e82e6`) |
| the chestnut floor of a room | «sobre sustracción del tillado de tabla de castaño» (`SC-9de9bbd21bd6`) |
| the court | «atentado y lesiones á los serenos de Navas de Oro» (`SC-53af9412847d`) |
| Ramón Jiménez García | «se le declarará rebelde» (`SC-71cfd29ef64b`); «robo de caballerías» (`SC-b61021cc05cf`) |
| Santiago de Rodrigo | «hurto» (`SC-69cd8ccb0830`) |
| the court | «hurto» (`SC-5f5effc4aeec`) |
| the one who prays | «para que mis torpezas sobrelleves» (`SC-9f1f5830160b`) |
| those who did not look suspicious at first | «han sido puestas en libertad aquellas que á primer exâmen no aparecian sospechosas» (`SC-af50acc95c0f`) |
| Damià Coll | «Illum abire libere permittendum» (`SC-2c4605db7da4`) |
| one person setting traps for another | «qua nephas est hominem homini Insidiari» (`SC-1463c24f43c5`) |
| the bailiff and his son, taken by the sweetness of money, | «dulcedine peccuniarum dicti oliverii captus» (`SC-8eed489dc72d`) |
| Jerónimo | «propterea dubitatis ne dictam dotem a vobis auferri juberemus» (`SC-b03cbd8b520e`) |
| the court | «expendido n de moneda falsa» (`SC-d5b72946137f`) |
| Francisca Martí | «antes bien à perseverado en la fee, y creencia de la ley de N(uest)ro S(eño)r Jesuchristo» (`SC-0e5c874d48d9`) |
| Las Hurdes | «en aquella misérrima comarca» (`SC-2f57ca3aa1e6`) |
| Eduardo Marcelo de la Santísima Trinidad | «será declarado rebelde» (`SC-17d4b0cad44b`); «hurto de una cerda de la Dehesa de los Baldíos de este término» (`SC-dbfbbaca056f`) |
| the court | «estafa» (`SC-2f5e59b4ef4d`) |
| the court | «hurto de un pavo» (`SC-3ea4b9de1916`) |
| Francisco Blanca Vela | «será declarado rebelde» (`SC-a36441f71493`) |
| the court | «robo de dos mulos de la propiedad de Agustín Viejo y Sa» (`SC-888c81871129`) |
| Rafael Pérez Moreno and María Dolores Reyes Expósito | «hurto de una burra» (`SC-1a495c22ed47`); «serán declarados rebeldes» (`SC-8f7a01e2fc0c`) |
| a wet nurse of thirty | «personas que la abonen» (`SC-89037b8f6333`) |
| Gabriel Cortés, Capalt | «en casa del Conde de Ayamans a quien servia de seys, o siete años a esta parte» (`SC-ee4671f2a98b`) |
| Jerónimo Cortés | «por ser bien inclinado el hijo segundo del confesante» (`SC-635e4975b407`) |
| the board against the white slave trade | «los servicios de beneficencia que presta á los enfermos de ambos sexos en el Hospital de San Juan de Dios» (`SC-b9f765100b6a`) |
| the court | «hurto de una pollina á Carmen Martinez se le sigile en el mismo» (`SC-04644cb568ab`) |
| Ramón Sánchez de la Iglesia, Antonio de la Iglesia Expósito, Flora Sánchez and Jerónima Sánchez | «hurto» (`SC-1cc1dc2e9938`) |
| the court | «robo en la iglesia de tan Félix áe la Valderia sn la noche del 7tal 8» (`SC-4c05e8a26247`) |
| the court | «uso de armas sin Jicettcia» (`SC-e18e045f7661`) |
| Isidro León | «sucesiva muerte de Isidro Leon» (`SC-344c075e8fdb`) |
| some people | «Los q(ue) hurtaban Leña de La dehesa» (`SC-0f9bebd82398`) |
| Cristóbal Plana Marqués | «hurto» (`SC-c6ba27ae283d`) |
| the court | «robo de alhajas y efectos de la iglesia parroquial de Valdemoro» (`SC-4be21ad34063`) |
| the court | «estafa ál relojero D» (`SC-790730508adf`) |
| the island of Cuba | «goza de toda la tranquilidad y alegría á que es acreedora por su esclarecida lealtad» (`SC-1300dbf40683`) |
| Ana de Gijón | «no soy tan rruyn mujer / como pyensa» (`SC-24367e0c96d4`); «yo e alterado es/ta casa y me e echo cabeza de / bando» (`SC-35e5fa93be58`) |
| the court | «robo y homicidio de Félix Díaz Salanueva» (`SC-0594c07c10ad`) |
| Legarret | «led. Legaret commit des excès avec un couteau pointeu et un Bâton» (`SC-f1737b86ef28`) |
| the court | «hurto» (`SC-9e0142c83831`) |
| a mule of Arsenio Ruiz Peña | «fué sustraída de la casa habitación de Arsenio Ruiz Peña» (`SC-6e302349bb16`) |
| Gregori Burgues | «sub expressione false cause» (`SC-3b19a6445e34`) |
| the jurats of Mallorca | «se muestra bien el zelo q(ue) teneys a las cosas de n(uest)ra santa fee catholica» (`SC-48a1497df08b`) |
| a stout man | «le hurtaron una cartera» (`SC-a4ce8204007b`) |
| the court | «homicidio de Domingo Pérez García» (`SC-987c5bf8c456`) |
| Antonio Virosta Fernández | «se le declarará rebelde» (`SC-272b2236499b`); «estafa á D» (`SC-f53577ad41a6`) |
| Miguel González Fuertes and Cándida Palacios León | «se sigue contra Miguel González Fuertes y Cándida Palacios León, sobre hurto de una caja» (`SC-0333b43f37c7`) |
| Lope Pérez | «le mandar como a cosa suya» (`SC-5c8f9fe45eb5`) |
| Gaspar Riart | «Inculpatum de violacione cuiusdam puelle que loco Ancille in domo patris dicti Gasparis riart morabatur» (`SC-bf8d2f2658d1`) |
| Pierre Daragnès | «charpentier âgé de 45 ans» (`SC-9d2c466791d5`) |
| the king | «el tierno interes que le merecen» (`SC-32c76b8ce19f`) |
| the court | «robo y lesiones» (`SC-5579ceb44904`) |
| the court | «robo de caballerias de la propiedad de Fabián López Alvarez» (`SC-44fc6e4ddcb6`) |
| marnuetos and villagers | «¡Quiera Dios que “marsuetos” y aldeanos / de hoy más los consideren como hermanos» (`SC-68c893455fdb`) |
| Ramón Santos Montano | «será declarado rebelde» (`SC-355fa383495b`) |
| Xpoual texero de bega | «se auia de tolleçer de pies y manos» (`SC-5df4ea357baa`); «era buen xp(ist)iano» (`SC-a526401591d2`); «porque tendria gran peligro» (`SC-b0c2b9d2c99c`); «se tulliria de pies y manos» (`SC-d92fe5b5ddc7`) |
| Gil Antón | «dara vn esclavo para que nos sirva en las galeras de galeote al remo sin sueldo» (`SC-828a4757c7ba`) |
| Juan de Escalante | «porq(ue) entendia la lengua araviga» (`SC-b9496a270336`) |
| Pedro de Haro | «en hazer polvora y muniçion, ingenios de fuego, minas» (`SC-65951a37cae8`) |
| some of the keepers | «algunos de los d(ic)hos depositarios an vendido y traspasado» (`SC-ec4b0846f9df`) |
| some who wish him ill | «algunas personas que le quieren mal le molestan» (`SC-b86edb3324f3`) |
| the monastery | «ha quedado y esta en tanta proveca y necesidad» (`SC-378474b02f4f`) |
| the officers | «pretendiendo que es deçendiente de los naturales, del rey(n)o de Granada le han ynquietado» (`SC-0e6321cbc9a2`) |
| Rafael Aguiló | «dho su marido es buen Christiano» (`SC-e003776897d4`) |
| Rafael José Aguiló | «siendo Christiano Bautizado» (`SC-410ca6053a45`) |
| the law of her husband Aguiló | «la ley de su marido q.e era la de Jesuchristo» (`SC-b9e4c22bfc3a`) |
| the witnesses from Granada | «personas prinçipales e sin sospecha y eçeçion» (`SC-d18757c64ed8`) |
| the witnesses of Menchaca | «demas de ser criados e paniaguados e no concluian cosa alguna» (`SC-7eb1f7250a78`) |
| Joan Ardiles | «tenint odi o iniquitat ala dita supplicant perque no vol star mes en sa casa» (`SC-3d3f5fc5381d`) |
| some of the new forewomen | «eran de conducta relajada» (`SC-69e2138b8047`) |
| the cigar makers | «ayer mañana se sublevaron las cigarreras» (`SC-736230c14ed0`) |
| the man under arrest | «que el preso las mataria» (`SC-84fe28a95367`) |
| José Reyes Carmona | «hurto de caballerías» (`SC-265a2cd33ad4`) |
| many people | «muchas personas por los amenguar los llaman tornadyzos» (`SC-0308645c4c0a`) |
| Pedro Llorens | «el nuevo sistema inventado por D. Pedro Llorens para la enseñanza de los ciegos» (`SC-3d3d42d971c7`) |
| the court | «estafa de varios relojes y despertadores á D» (`SC-55dd2809d326`) |
| the court | «hurto» (`SC-4eebe9b17357`) |
| the lords | «á quienes acaso con esta medida han preservado de muchos males» (`SC-171c04c00cc0`) |
| the court | «hurto de caballerías» (`SC-7360c437dc1d`) |
| Francisca Martí, his wife, | «es buena Chrystiana, y tiene hasienda de tierras» (`SC-fce12f06daa9`) |
| Rafael Valls | «temiendo no se descubriesse» (`SC-463f9a6fa302`) |
| her father and all her brothers | «tu Padre y todos tus hermanos son catholicos» (`SC-94f55d382e10`) |
| the daughter | «te ha dado tan buen Marido» (`SC-8c4b267a8984`) |
| the gaoler Jaime Mas | «por la mucha satisfacion que tiene del le sirve de ayudante» (`SC-f5ec4711986e`) |
| the people who are not of the Calle | «son unos Barbaros» (`SC-cd61788a4050`) |
| Jean Lissaute, carpenter, | «jean lissaute charpentier agé denuiron quarante cinq ans» (`SC-15cc9abc01fe`) |
| the court | «estafa en la venta de unos cubiertos al parecer» (`SC-3ae39ec51632`) |
| the company | «quedáron todos muy complacidos del aprovechamiento del discípulo» (`SC-ec29c0ed5467`) |
| José Luis Martínez Valera | «será declarado rebelde» (`SC-94e246abb545`) |
| María Ganín, the stepmother, | «la qual por ambicion delos bienes delos dichos pupillos teniendo en odio aquellos fillastros suyos» (`SC-ca4f81e89444`) |
| María with a chaplain | «de matar al dicho exposant por occupar se sus bienes» (`SC-e63c06f8e0cc`) |
| Juan Muñoz | «es hombre bueno y de verdad» (`SC-c8649b268bcc`) |
| Antonio Virosta Fernández, Manuel Lozano Berges and Bernardo Iglesias Portilla | «robo á José Brion» (`SC-704671c0af7d`); «serán declarados rebeldes» (`SC-878b40c76d43`) |
| Bernardo Castaño Suárez | «hurto de una caballería y disparo de arma de fuego» (`SC-7cac16888a15`) |
| the two constables | «tomaron e robaron a unos procuradores» (`SC-0037056db8c2`) |
| the daughter of Guillaume Delom | «demure enterré dans un lieu aussy salle et aussi peu dessent» (`SC-1136bd05b437`) |
| the court | «robo en Aldeaseca» (`SC-5fb71a90dbc0`) |
| María Caballero | «tiene personas que la abonen» (`SC-7c549934c7ec`) |
| the old Christians | «muertes y robos que los xpianos viejos haz(i)an contra ellos» (`SC-d0d2788b5d38`) |
| Catalina de Villaverde | «tiniendo ella arrendada una taberna» (`SC-73129045f52a`) |
| the crimes of the city | «ha cessat lo dit castich per sobornacions e composicions desonestes» (`SC-f9fb0edf78ae`) |
| the war of Granada | «tant sancta e Justa empresa e guerra com es aquesta del Regne de granada» (`SC-5be81f41e22d`) |
| Lope de Miranda | «el suso dicho rico y poderoso» (`SC-1141fee8f100`) |
| Lope de Miranda and his companions | «por fechores y perpetradores del dicho delito» (`SC-0cbbd2d54c92`) |
| the court | «hurto de dinero á un vecino de Quintanar de la Orden en una de» (`SC-c51b8b753567`) |
| Cristóbal Salamanqués | «estays con neçesidad por tener mug(e)r y hijos» (`SC-933e8cda4d04`); «nos aveys servido de 54 años a esta p(ar)te en la guerra» (`SC-ab750e628727`) |
| master Pedro the cook | «hauia tengut enles fonts quant lo batejà» (`SC-1df088e27b23`) |
| the two nurses | «llaman la atencion por su belleza» (`SC-5d4c7724c210`) |
| friar Luis Esteban | «las muchas letras virtudes buena fama dotrina y vida» (`SC-4f890e824403`) |
| the dissenter | «la situación vejatoria a que se sometía al discrepante de la religión oficial» (`SC-eb57ce2f78a3`) |
| whoever dissented from the official religion | «Ser disidente era motivo de sanción aun en la hora de la muerte» (`SC-654fa2565b18`) |
| Ana Montejo | «personas que la abonen» (`SC-043c420f9037`) |
| José Vargas Manzano | «ser declarado rebelde» (`SC-06943342678b`) |
| the poor | «the poor, who hate and loathe us» (`SC-552e56877a5d`) |
| the young man who settled the quarrel | «the unfortunate being whom she had privately injured in his infancy» (`SC-adfecfa09d68`) |
| the court | «robo de alhajas» (`SC-257d3d0cd2c4`); «sustracción de garbanzos de la pertenencia de Francisco Lafuente Soto» (`SC-908f6d3b2bf2`) |
| Francisco de Falces | «para que fiziese de la dicha Guiomar lo que quisyese e por bien toviese» (`SC-591264fb8718`) |
| the bishop | «aq(ue)llo se hizo por particulares Interesses» (`SC-6f68eac63949`) |
| di(eg)o de borJa | «vn esclavo de di(eg)o de borJa» (`SC-63a1996742cc`); «fran(cis)co. esclabo de borJa» (`SC-7ed83af98ccf`) |
| hurones | «vn esclabo de hurones q(ue) se dize ju(an)» (`SC-f3f4d9668e7d`) |
| manuel melendez | «cat(alin)a. esclaba de manuel melendez» (`SC-eeb0e8c9317e`) |
| maria, muger de di(eg)o | «vna xpi(sti)ana vieJa q(ue) es la muger del d(ic)ho di(eg)o» (`SC-0b26257f450b`) |
| whoever has the cap on | «catame aqui xp(isti)ano» (`SC-dc95b9184bcf`) |
| Tomás Simón Albillo and Antonio Serreto Lara | «robos» (`SC-a58e3bfcaedc`) |
| the court | «robo de dinero y efectos de tienda» (`SC-f116d1e842be`) |
| the court | «hurto de un jumento al vecino de Calañas Francisco García Vilches» (`SC-d77c0b879f64`) |
| the musicians | «procurándose al mismo tiempo los medios de una honrosa subsistencia» (`SC-32fcb2f73326`); «tratan de ayudarse mútuamente á perfeccionar su educacion musical» (`SC-43f3683fb389`) |
| Juan Francisco Martos Moreno and others | «se instruye contra Juan Francisco Martos Moreno y otros sobre asesinato de Juan Francisco Gordo Romero» (`SC-9656ce0db5b8`) |
| the court | «hurto de cartera con dinero» (`SC-2762fb77c264`) |
| El. Aurelio and aurelia | «sus Padres q(ue) fueron chatolicos» (`SC-fcece0f3ed9b`) |
| the court | «hurto» (`SC-f72ae521065a`) |
| the court | «muerte de su hijo Felipe Hernández Nieto á los fine# del art» (`SC-1c1cb0a2033a`) |
| Antonio López García | «hurto» (`SC-3e7d48755e76`) |
| the court | «muerte ocurrida el dia 6 de Julio de esto año en la carretera de Búrgos» (`SC-ce4b03837abb`) |
| Lope de Orozco | «siendo hombre noble y mayorasgo en la Cuidad de Cordoua» (`SC-26a5454be2b9`) |
| the Christians | «soys gente abarraganada, que descendis de los Cananeos» (`SC-8bb36c658ffc`) |
| María Hernández and Antonio Bautista Tripiana | «estafa á D» (`SC-be9db1e41d7e`); «será declarada rebelde» (`SC-d5cdd309e8bd`) |
| the court | «robo verificado el día 2 de Septiembre último en la casa de D» (`SC-d1e901f77a49`) |
| José Sánchez Rivero, Vicenta Amor García, María Joaquina Puentenueva, María Isabel Asensio Arias and Genoveva Sánchez Rivero | «hurto de ocho pañuelos para la mano se ha dictado auto decretando su» (`SC-0dddeb92a7c1`); «serán declarados rebeldes» (`SC-b2ee8eced44a`) |
| Gregorio Sánchez Altiveres and Clemente Sánchez Martínez | «serán declarados rebeldes» (`SC-45972e222c39`); «hurto de dinero» (`SC-ea0c0e72d8b4`) |
| the balsam | «el balsamo q(ue) traya hera falso y sofisticado» (`SC-83ec7fd3336e`) |
| the hospital | «tuvo mucha nesçesidad e ovo de pedir enprestados» (`SC-06592a0f4f20`) |
| the friars | «los dits redemptors poc curats» (`SC-8fb2d94ca03e`) |
| Margarita Martí | «hallo escondido tras vn barreñon el pan, y queso» (`SC-b87839002ee5`); «sospe- chando q. no abia ydo a missa» (`SC-d858a9eb0263`) |
| Catalina gomez, wife of Rosa | «es muger honrrada» (`SC-52ca6d77d02f`); «es muger honrrada» (`SC-a32fd60297df`); «hera una borracha» (`SC-a5dad92851cd`); «hera una borracha e vellaca» (`SC-f758aceab685`) |
| a man in the square | «hera un gran vellaco» (`SC-5e34725c2320`) |
| the bachelor Alonso sanchez, priest | «confiamos de v(uest)ra Rectitud E conçiençia» (`SC-115aa2062075`) |
| the other man | «este vellaco» (`SC-291ac78f5544`) |
| the people with him | «otras personas onrradas» (`SC-76ed5c6d5528`) |
| the court | «robo á Raimundo Mejía» (`SC-9322a4a8c72c`) |
| Antonio Moreno Flores and José Martín Campos | «hurto de una caballería» (`SC-6a28a3418174`) |
| Dolores de la Cruz Expósita | «robo y lesiones leves» (`SC-8078eb4e0ae3`) |
| Justo Torres Sánchez Bermejo | «por atraco cometido a mano armada» (`SC-0eca6586e620`) |
| Diego de Herrera | «sobre la negligencia q tuuo en la dicha armada» (`SC-b12cc4853940`) |
| Joan Gilabert | «cum omni vigilancia et cura» (`SC-b9a18db7e1a1`) |
| María Pueyo and Pedro Santolaria | «se allaron ambos desde el primer dia maleficiados con encortam(ien)to» (`SC-7c76c63916d9`) |
| Pedro Santolaria | «esta bueno, quando se ausenta, y à la vista de su muger q(ue) es la dec(laran)te luego enferma» (`SC-28303f2ba74d`) |
| Lorenzo and Antonio de Malla | «como castellanos viejos pudieran acudir a ferias» (`SC-37a132b37667`) |
| the court | «robo á un tal José» (`SC-a6d1f4088184`) |
| the rebellion in the Indies | «En medio de la rebelion desorganizadora que ha cundido por mis interesantes dominios de Indias» (`SC-0d5a34a6aa97`) |
| the king and queen | «que tanto se afanan por consolar á los pobres desvalidos» (`SC-4ef287930dca`) |
| Jesús Vidal Fernández and José Méndez Telsa | «serán declarados rebeldes» (`SC-6a47b94938b1`); «hurto» (`SC-b18b7d022594`) |
| Manuel Trujillo Marín, hide dealer | «instruyo sumario por hurto de caballerías contra Manuel Trujillo Marín» (`SC-7a78765bf696`) |
| Gutierre de Miranda | «como persona poderosa en aque lla tierra» (`SC-d3fc8523ec6f`) |
| the court | «hurto de caballerías» (`SC-1cec7b0fe613`) |
| doctor Amador | «teni(en)do sospecha que vos lo hauiades muerto» (`SC-28b9252b95ad`) |
| the two men | «sub eodem colore et fiducia preffata ancilla vobiscum proffecta fuit» (`SC-b342dbcf46b9`); «eamque paucis post diebus perpere vendidistis» (`SC-dbd1f5a598a5`) |
| Sergia Ramos Sanz, “Ramona”, and others | «contra Sergia Ramos Sanz, alias Ramona, y otros sujetos, por robo de dinero» (`SC-0f563c8eb2dd`) |
| Enciso | «asystido En esta dha villa por mas Espacio de catorze años» (`SC-6bc1b6cf3d78`); «es persona de mucha ciencia y espirencia y de buenas costunbres» (`SC-f5d0315ec48f`) |
| in the town | «en la mysma villa ay medico que puede curar natural» (`SC-68963bc63783`) |
| the town of Utiel | «las quales por limosna las da la dicha villa» (`SC-2c82ffc20263`) |
| the viscount | «les deteneys los bienes y ahun les amenazays» (`SC-7577ba2e0854`) |
| Pedro Díez | «con animo diabolico E ayrado» (`SC-514f5d6c3e8d`) |
| Juan Bautista Cocón | «con yntento de serbirse del dicho esclabo» (`SC-47090328e33c`) |
| the accusation | «venganza particular por una muger de tamarite» (`SC-68055e56894d`) |
| the court | «hurto de dos yeguas» (`SC-0116544add04`) |
| José | «por homicidio de» (`SC-16da1e0bfbad`) |
| the priest Juan Albert | «movido de una vivísima compasion hácia aquellos infelices» (`SC-6024bb2d6408`) |
| those accused | «avian urtado a Sevastian Monxe y a Maria Antona dos cavalgaduras menores» (`SC-e41d358a8dcf`) |
| the court | «hurto de una burra y una muleta á Dolores González Roldén» (`SC-99e0e884a740`) |
| Manuel Abellán | «ha gido procesado por expendedor de moneda falsa» (`SC-dcc56c9647cb`) |
| Doctor de la fuente and Doctor Villa lobos and liçen(cia)do Juan gomez | «los d(ic)hos medicos y cirujano no sauen lo que diçen» (`SC-e984d22c985d`) |
| all of it | «todo esto es embuste» (`SC-8197205188e8`) |
| all that ele did as a man | «todo era embuste y no cosa natural» (`SC-e33787322475`) |
| an honourable woman of Ocaña | «una muger honrrada» (`SC-bc5b35e7be23`) |
| anton rrodriguez x(crist)oval | «persona abonada y llana» (`SC-5aebc0f0d23a`) |
| doctor françisco diaz and licen(cia)do casas | «auer d(ic)ho E afirmado lo contrario de la berdad» (`SC-aad100a2c580`) |
| fran(cis)co rrodriguez de villalta | «si el es en bellecador quel no lo sabe» (`SC-9aa4168f4ca3`) |
| p(edr)o cabeça | «no esta sano de la enferme dad» (`SC-0d790ec52e03`) |
| the bearer | «El portador desta es presona muy onrrada» (`SC-c6cf58ce760b`) |
| the blood | «era Vna almorrana q(ue) quando andaua a cauallo» (`SC-e8e2853cadf3`) |
| the devil | «ynstigada del demonio Añadiendo delito A delito» (`SC-140c5a2fd5ef`) |
| the paper | «paresciendome sospechosa la tome» (`SC-e9148caf98fb`) |
| the talk | «la infamauan de q(ue) era muger y hombre» (`SC-138991ca1f4b`); «q(ue) es maldad» (`SC-8d24d636d398`); «mira la maldad del mundo» (`SC-b189f4a2aa18`) |
| the talk of the boys | «ay tan gran mal» (`SC-ba2e37131bae`) |
| the trick | «tan sotil que basto a engañarlos» (`SC-2dc8fd9c412e`) |
| there | «el engaño y embuste q(ue) dizen los medicos» (`SC-7550b6dc3bce`) |
| those who say it | «mentian» (`SC-dbd33af290a7`) |
| two ruptured children | «estan de presente peores que quando los començo a curar» (`SC-e2b246097e25`) |
| what Eleno says | «es embuste deçir q(ue) los tubo fuera» (`SC-c548d5055b9a`) |
| what Eleno says of the member | «es ficçion y enbuste» (`SC-0c77e6d2bcaa`) |
| Manuel Cortés, the father, | «Su profesion hornero» (`SC-2db25a06412e`) |
| about ten Spaniards | «Toman armas Juntam(en)te con los yndios de guerra» (`SC-78429bf68315`) |
| Pablo Falety | «un servicio digno ciertamente de elogios» (`SC-302c66f07afb`) |
| Cristóbal Plana Marqués, María Pérez Hernández and Feliciana Altivérez Sución | «se les declarará rebeldes» (`SC-240493c472bf`); «estafa» (`SC-7b27385d3c5f`) |
| the court | «sustracción de una caballería de la pertenencia de Plácido Mesonero Hernández» (`SC-0b00a56158c6`) |
| the court | «hurto de un bolsillo con unos 30-duros próximamente en diferentes monedas» (`SC-93b589da4e40`) |
| Miguel del Castillo | «hurto de yeguas» (`SC-116e6c873869`) |
| Basilisa Rubio Miralles | «delgada, estatura regular, enferma de ictericia» (`SC-c5be7becb3b4`) |
| the court | «resistencia á la Antorided» (`SC-bb60d3d6c4aa`) |
| the count of Tendilla | «q(ue)l d(ic)ho conde avia tomado e vendido» (`SC-25272557cd01`) |
| the other Asturians | «les autres Asturiens les regardent avec des yeux de mépris» (`SC-dc46773d31fb`) |
| the court | «robo de géneros y metálico al comerciante de Hinojosa de Jarque» (`SC-0a8ae0686946`) |
| the court | «robo de una caballería mular de la propiedad de Vim nte Robles» (`SC-630c74dd32b4`) |
| the people of the house | «porque no se ynfiçionasen del dicho mal» (`SC-c3f2fc6d788b`) |
| the court | «robo de dos machos» (`SC-535e2eb247fb`) |
| two men | «serán declarados rebeldes» (`SC-73631781ed07`); «robo de dinero y caballerías» (`SC-f821862f93bc`) |
| the court | «robo de una mula á Ildefonso Ibañez» (`SC-208ffd8e6dba`) |
| the court | «hurto dle una burra» (`SC-36a065c5575d`) |
| Francisco Ferrer García | «hurto de una yegua» (`SC-0d275ce47223`) |
| the court | «hurto de un perro algo» (`SC-07239033bf6c`) |
| the court | «hurto de prendas» (`SC-922e6df94d7e`) |
| Isabel Carranzo | «personas qué la abonen» (`SC-38b7b4e3d1b1`) |
| Vicente N. | «será declarado rebelde» (`SC-43b6ba8f0e4c`) |
| the court | «hurto de botellas de vino» (`SC-69c611f7e21d`) |
| the marchioness | «tiene buena [o]pinyón [?] con ella» (`SC-cd9237d5812f`) |
| the brotherhood | «desterrar de raiz la mendicidad voluntaria» (`SC-50ac03cbd80e`) |
| the priest | «aviendo reconocido como lo practicaba con todos los vagamundos» (`SC-19c324b3aa28`) |
| most of the Spanish people | «la inmensa mayoría del pueblo español, que profesa la Religión Católica» (`SC-0ef8d9bc5fbe`) |
| those who died outside the Church | «las antiguas tapias, que siempre separaron los Cementerios civiles de los católicos» (`SC-c3b5d0374575`) |
| Bernardo Moreno Sánchez | «hurto» (`SC-08fb0f3be935`); «serán declarados rebeldes» (`SC-70bf98e30bee`) |
| Benito Nuevo | «era católico apostólico romano» (`SC-2e56797c2fea`) |
| Luis de Santángel | «lo qual p(er) seruey n(ost)re nos ha bestrets aq(ue)lls» (`SC-5c7e7e38976e`) |
| Luis Virosta Fernández | «se le declarará rebelde» (`SC-dfd8351629d3`) |
| wine | «por austracción de vino de la bodega de Trifon Galvez Machuca» (`SC-2261b722b7ad`) |
| Isabel | «dizque se defendio a los dichos porteros dando grandes vozes que no queria ser manifestada» (`SC-2a2e37eaedb5`) |
| all the owners of captives | «tots los senors o amos de catius hauen de pagar e paguen los dos o mes catius» (`SC-419c13da16d9`) |
| Petra Jiménez Duval | «será declarada rebelde» (`SC-13828502f74a`); «hurto de gallinas» (`SC-6c559ad88d51`) |
| Miguel's father and mother | «repetentes fructuosa et antiqua seruicia filipi clementis» (`SC-1a2ca48f00e9`) |
| Joan Lime | «lo dit son amo lo amaga p(er) rescatar en molt major preu» (`SC-b1ee9adb8926`) |
| don Luis | «tomo dos nauios el vno cargado de negros y el otro de trigo» (`SC-dcf98eff6312`) |
| don Luis de Guzmán | «ahorco quatro portugueses que yuan en el» (`SC-b90ae64caf46`) |
| the court | «hurto de dos mantas á Gaspar Mingot de esta vecindad» (`SC-a70fbd22797b`) |
| the bailiff | «opprimendo illum littibus et sumptibus ut ab eo composicionem aliquam ut dicitur extorseretis» (`SC-260af6f2ffb0`) |
| Luis Honorato Ortiz | «defendio la entrada a los indios» (`SC-abd20c0900e7`) |
| the women and children | «las mugeres y niños y gente ynutil para la guerra» (`SC-705b7a5b2cd2`) |
| the people of those villages | «engaña la sinceridad, y simplicidad de aquellas gentes» (`SC-50af91af61c2`) |
| the court | «robo de una muía castaña» (`SC-14d1593d1913`) |
| Pedro C. Cabrera | «por su filantrópico acto» (`SC-10457755c3e3`) |
| the court | «estafa» (`SC-887236fc8af9`) |
| María del Rey | «personas que la abonen» (`SC-cb0585ab65de`) |
| Joana | «cum ipsa caste et pudice vivat» (`SC-eddb66ea442f`) |
| the court | «robo de un mulo y una mula a José Reyes Gómez» (`SC-50cde3f2963e`) |
| the court | «robo de dos jumentas de la propiedad de Florencio González Arias y Juan» (`SC-988b497ffe49`) |
| Valentin Aso y Solano | «se le declarará rebelde» (`SC-1d40e85e6d6b`) |
| Antolín, Valentín Villar Callejo and Marcelino Díaz Redondo | «será declarado rebelde» (`SC-ade1e7ea3c18`) |
| the court | «hurto» (`SC-9bd7f5d453ee`) |
| the court | «hurto» (`SC-860205c35d6b`) |
| José Fidalgo | «hurto de 22 pesetas y media y un reloj al quinquillero ambulante Cayetano» (`SC-eae02495e65f`); «será declarado rebelde» (`SC-f81c8b517858`) |
| the court | «robo de cuatro caballerías de la pertenencia de Doña Vicenta Amo» (`SC-9b42803b3cfa`) |
| Faustino Cuello Lozano, Tomás Baños García and Eustasia Cuello Sastre | «serán declarados rebeldes» (`SC-448e17ec87e3`); «hurto de caballerías Faustino Cuello Lozano» (`SC-74bde6bc3f16`) |
| two unknown men | «robo de alhajas y vasos sagrados de la iglesia par roquial de Buendia» (`SC-bc599009b3e0`) |
| the locksmith Carlos | «el otro era un tonto» (`SC-eaaa54c10db5`) |
| the wife of Gregorio | «siendo una santa» (`SC-75cd1b77ea54`) |
| the witness | «apareciesse en la plaza en las fiestas q(ue) entonces avia en figura de toro» (`SC-b75f63d55865`) |
| the town | «por congoxar e opprimir los dichos moros» (`SC-cc1322a7ff34`) |
| the towns, by the war, | «constituydes en grandissima pobresa» (`SC-fb68c224f365`) |
| three unknown men | «por homicidio de Eusebio Usero Hernández y lesiones á otros dos por tres desconocidos» (`SC-15a0f8be0a36`) |
| the court | «robo de dos machos» (`SC-9f60b31aa058`) |
| Nicolau | «attento lo mucho q(ue) ha perdido en la presa de Ciudadela» (`SC-8ff799df61a8`) |
| the island | «es tan grande la pobreza y miseria de aquella ysla» (`SC-a672f791c607`); «quan destruyda y arruynada la dexaron los turcos» (`SC-ae6275499940`) |
| the people | «se deffendiero(n) varonil mente» (`SC-3bef35338169`) |
| Las Hurdes | «que es uno de los territorios ménos civilizados de España» (`SC-cefd036bb653`) |
| Pedro Alonso Galeas | «con grand peligro a dar aviso como le di» (`SC-3ae5026bb039`); «yo he seruido a V. m(agestad)» (`SC-b55dea1ec62f`); «me huy del tirano lope de aguirre en la ysla margarita» (`SC-ea9b028b3d64`) |
| Mahoma | «a mahoma le tiene por diablo» (`SC-0dfb267ebcee`) |
| ysabel g(a)r(ci)a of Alcorcon | «x(rist)iana vieja» (`SC-8f2b8ef44afd`) |
| Isabel Moreno Sánchez, Cándido Antonio Virosta de Oro, Lorenzo Rodríguez Dorado, Fernando Virosta del Oro and Antonio Pardo Moreno | «hurto de 22 pesetas á Genoveva Bermejo Flores» (`SC-0a84fb3d184a`); «serán declarados rebeldes» (`SC-a0cb48f51351`) |
| four donkeys of Pedro Egido | «por el delito de hurto de cuatro burra» (`SC-761e7185297a`) |
| María de la Mota | «estaba m(ari)a. de la mota tan salba como dios estaba» (`SC-45d876488a65`) |
| Juana Miró | «de casta, y generacion de christianos viejos» (`SC-e569446eb8d1`) |
| the Christians | «los christianos muchos, y gente de letras» (`SC-ed444b147d8d`) |
| the one who got the surety | «auia dado la segur(ida)d a algun Samaritano» (`SC-1a401215eeb0`) |
| the young men | «aquellos eran unos belitres y q(ue) el los castigaria» (`SC-2df231e8a11b`) |
| Arnaud de Moscardès, his servants and their party | «commancerent a lever leurs bâtons affin d’en frapér les supplians» (`SC-8435e7c5a2ba`) |
| the court | «robo en la ermita de la Virgen de los Remedios» (`SC-632f22184f55`) |
| Catalina de Arando | «siendo yo donsella onesta y Recogida E hija de buenos Padres» (`SC-7a4b85818d96`) |
| the court | «robo de caballerías» (`SC-2277cb9691d7`) |
| the souls in the convent | «co(n) tanto pelygro las almas» (`SC-3c4426525ad5`) |
| Pascual Ortiz y Olucha | «hurto de una jaca de Pascual Ortiz y Olucha» (`SC-ff1c3b148f2c`) |
| Amparo Barata Nieto, Manuel Coello Sánchez and Manuel Iñesta Tarancón | «expendieión de moneda falsa» (`SC-1acc1377dfa4`); «serán declarados rebeldes» (`SC-ae88801fdda2`) |
| Juan de los Ríos | «mostro mucho valor y dispocision» (`SC-89439ceaebb6`) |
| Christ | «tu que eres sino Un ladron» (`SC-915fd3a64714`) |
| Menén Fernández | «se teme e rreçela» (`SC-cc8ce4ad9e32`) |
| the act | «en tan gran maldad y atreuimiento» (`SC-3a79b254eb06`) |
| the councillors | «lo bien que aueis fauorecido el s(an)to officio» (`SC-4cfe93f9b36a`) |
| the owners | «se den las gracias en su Real nombre á los expresados señores» (`SC-47cacfce07e0`) |
| the court | «robo de gallinas y un cerdo en el pueblo de Los Olmos» (`SC-773e103d06dd`) |
| Pedro de Haro and his family | «quedo muy enfermo el y los de su cassa» (`SC-95865f7c9ff5`) |
| Isabel Cebrián of Moncalvillo | «sobre robo y asesinato de Isabel» (`SC-21d078379cab`) |
| the justice of the city | «tomar les los birlos y bolas quando juegan en las eras» (`SC-e6df879b8239`) |
| Llorenç | «de extremis dicte ville seu opidi podii Ceritani separata» (`SC-7edd7a8566cf`) |
| the buyers | «aquellos vendieron por cubdicia de ganar» (`SC-1c905a27e89f`) |
| the honest women | «ne pudice et honeste mulieres ab Impudiciis et inhonestis Inficerentur» (`SC-7fb7c6c8db9d`) |
| the officer of the Brotherhood | «era persona liega sin letras» (`SC-a003ed582b8f`) |
| the court | «tentativa de robo en la casa del señor Cura de Membrillera la noche del 44 al 4» (`SC-79239362b547`) |
| Mariano Marín, Juan Siet and Santiago Ruiz | «sin oficio, de 47 años» (`SC-0b6e214fbe76`) |
| the armed men | «fazen repartimientos sobre los dichos vaqueros, labradores e gente llana» (`SC-40f1b1250b33`); «publicando los que son hidalgos e que tienen neçesydad» (`SC-b5fa82bbe18e`); «a los que no ge lo quieren dar los fieren e maltratan e apalean» (`SC-d1ee38c68da8`); «les fuerçan sus mugeres» (`SC-f8326da30dc8`) |
| Simon, the father, | «fils de Simon, charpentier» (`SC-62c0ccd2ee10`) |
| Úrsula Forteza | «no savia q(ue) los aiunos fuesen malos» (`SC-cc76e34d43a3`) |
| a brother of the Blood | «echole de alli a enpuxones» (`SC-3d26367ceb22`) |
| hidalgos, squires and farmers | «ay hidalgos e escuderos e labradores honrrados» (`SC-464b5d5ba57c`) |
| whoever has the horse and raises suspicion | «infundan sospechas sobre su adquisición» (`SC-faace29abba1`) |
| the canon Pere Camps | «una sclava la qual vene argent libres de leys robes e altres values» (`SC-00078277046f`) |
| women | «las mujeres son terribles competidoras, por su escaso jornal» (`SC-7c5b096be06c`) |
| the court | «hurto de una cabezada» (`SC-2971f3e522da`) |
| Juana | «seyendo la dicha Juana ynoçente e syn culpa alguna» (`SC-9f22c3a00e55`) |
| Leonor de Carrillo | «por el mucho e grande amor que tenia a la dicha Maria» (`SC-f71e91f63d5c`) |
| the court | «hurto de» (`SC-73679d8477c9`) |
| what Onofre Cortés has said against others | «mentira, y falso» (`SC-84e09b7bcfe9`) |
| the family of Ana Cortés | «havian siempre sido traydores, a los de la calle del Sagell» (`SC-dc6c38af8829`) |
| Coloma, a Valencian, | «motus amore dei pro illis redimendis se concordavit cum dictis sarracenis» (`SC-47b6b9ef47fe`) |
| the court | «hurto de caballería”» (`SC-0451bc7fdbe5`) |
| his kinswoman | «quedaria pobre y desamparada» (`SC-70ea632615dc`) |
| the court | «robo de una lámpara de plata de la iglesia parroquial de esta misma villa» (`SC-d30154717e52`) |
| officers and people of the countess of Quirra | «donaren a saco robare(n) e furtare(n) la dita lana» (`SC-444b2644e2de`) |
| the burning | «molt Inhumanament sens alguna raho ni causa» (`SC-dd5d932c857a`) |
| the court | «hurto» (`SC-375c2c680685`) |
| the court | «homicidio» (`SC-3036f29ee8cc`); «hurto de ropas y una perra» (`SC-597852b95228`) |
| the court | «robo ejecutado á D» (`SC-af1ba0dfde82`) |
| Juan | «produziendo t(estig)os delos nuevam(en)te convertidos y vsando de otros medios indeuidos» (`SC-c6b0f61ea9a5`) |
| Juan de Rabastens | «pretende prouar ser Infançon» (`SC-626a539bb6d4`) |
| Rafaela Prieto | «constituida en la maior orfandad, y sin recursos» (`SC-ef20f7076450`) |
| Fausto Maldonado | «completo y eficaz modelo del Maestro rural» (`SC-cf473ed163f0`) |
| the court | «hurto» (`SC-673fd086f370`) |
| María García | «q hera muger onesta e de honrra» (`SC-34d067c68742`); «doña vellaca sy llorays mas» (`SC-d8b5acae9bed`); «honesta biuda e muger muy honrrada» (`SC-f13ecb9f4a2f`) |
| the court | «hurto» (`SC-b9394877ef25`) |
| José Espí y Grau | «hurto de una oveja á Rafael Pousoda y resistencia al guarda particular» (`SC-9680827508cd`) |
| Pedro Corrales Gomez and Juan García ó Rodriguez | «se declararán rebeldes» (`SC-a83360fa7888`) |
| Luisa del Río | «ella quedo con cinco hijos y mucha necesidad» (`SC-ac112bab2700`) |
| society | «la defensa de la sociedad, amenazada de cerca» (`SC-4a43779b552e`) |
| Felipe Ruiz | «declarará rebelde» (`SC-af16d856e9d2`); «robo de un par de muías de la pertenencia de Martín Cañadas Rodríguez» (`SC-d1de842ab69e`) |
| the court | «hurto de efectos» (`SC-85cebab7c7d3`) |
| María Agustina Torres López | «hurto de caballerías» (`SC-510249b25f28`) |
| doctor Juan de la peña y nisso, commissary | «por temer no sea abisado» (`SC-c2a5fa002369`) |
| María Alonso, widow | «tiene leche de 7 meses, y personas que la abonen» (`SC-6c0a9c74448c`) |
| three unknown men | «robo y lesiones la noche del 21 del actual» (`SC-505cf62677e0`) |
| what Domingo did | «graue delito de estupro y sacrile gio» (`SC-79081ea5fb2b`) |
| the court | «hurto» (`SC-5e2979da1e9b`) |
| Arostigui | «defendiendolo como muy buen soldado» (`SC-1a295f1caed5`) |
| the court | «hurto de efectos de quincalla y dinero» (`SC-d0e397efff7a`) |
| Carmen Heredia Jarcés | «falso testimonio» (`SC-7582cc504db8`) |
| Antonio Ortiz Fernández, once mayor of Cómpeta, and others | «atentado á la Autoridad» (`SC-c12453094f43`) |
| the court | «homicidio» (`SC-177f9499de1a`) |
| the court | «robo de géneros de comercio al expresado Vicente de la Fuente» (`SC-016cc24b7d4a`) |
| Beatriz, muchacha que estuvo de huésped | «la auia vrtado la dha Beatriz» (`SC-5875f104fd26`) |
| Catalina Tardío | «atendia a la labor de medias de seda» (`SC-d8211e2ef0da`) |
| Damián Rodríguez, escribano de Olías and Catalina Tardío | «por personas honrrados y fidedignas» (`SC-09978c6fb6e1`) |
| Francisco Fernández | «era muy hombre de bien» (`SC-a586a7abeb3a`) |
| Isabel, comadre de Flora Valentín | «la ysabel tenia los naypes en la mano» (`SC-7abda658dd8a`); «no puede aberme tomado este este ambar sino ysabel» (`SC-ca0a150d172a`) |
| some people | «no pagarla lo que la debian la abrian levantado algun falso testimonio» (`SC-a632aa962866`) |
| the captain Gutiérrez | «era vn picaro mal hablado» (`SC-f486dedd1380`); «era vn picaro mal hablado» (`SC-f92392c1d032`) |
| the captain Gutiérrez and Isabel de Rubiales | «le abra leban tado falso testimonio» (`SC-7f00ff9417e3`); «Vengança del odio q(ue) la tienen» (`SC-c0543826a282`) |
| the captain Gutiérrez and Isabel de Rubiales and María, daughter of the captain and Juana, daughter of the captain | «no se les debe dar ffee ni credito» (`SC-f969609528b3`) |
| Juan Pérez Calvillo | «algunos acometimie(n)tos de mala arte q(ue) se affirma ser stados fechos por el» (`SC-3f04132874f4`); «la mala vida q(ue) el dicho su marido de mucho tiempo aqua diz q(ue) le ha dado» (`SC-8edd9b198cbf`) |
| the bailiff | «todauia se le tiene tomado en si mesmo hun huerto» (`SC-773ea32ac23d`) |
| Consuelo Pardo Moreno, Isabel Moreno Sánchez, Rosa Fernández and María Valverde | «serán declaradas rebeldes» (`SC-c4844fe0c768`); «robo de géneros al vecino de Boñar» (`SC-c6e6d098ac5e`) |
| the head of the Chinese | «hacer constar en las contratas si van ó no voluntariamente» (`SC-661b4bbfb567`) |
| Las Hurdes | «hasta haberlas dejado en una situación de oprobio nacional» (`SC-dacd5731584a`) |
| Treitin | «a Bougre de Crapaut» (`SC-5cdd7285fabd`) |
| Salvador Lozano Puertollano | «en causa contra el Salvador por robo» (`SC-56021eadf6e8`) |
| an unknown man | «será declarado rebelde» (`SC-3c5831368fd0`) |
| maestre Martín García | «Sabemos que vos Sabeys arabigo» (`SC-ce734e13d478`) |
| some councillors and others | «se entremeten a les perturbar los d(ic)hos sus terminos rronpiendoles e labrandoles» (`SC-4562ec9736e1`) |
| everybody | «de derecho se presumia cada uno ser libre no se provando lo contrario» (`SC-73cdfadccfea`) |
| Luis de Soto | «havia ser(vi)do como muy hombre de bien» (`SC-c6b6ae6b90ec`) |
| Benito Hernandez Macía | «será declarado rebelde» (`SC-f969a7874367`) |
| the court | «hurto de caballerías» (`SC-30e7851a983c`) |
| the judge sent by the queen | «venia tan ambriento de dineros» (`SC-209feb8f73fe`) |
| those who stayed in Spain | «quedarse con los lobos vorazes, por mansas obejas» (`SC-4310e7fe0563`) |
| Juan Soriano Fernández | «será declarado contumaz y rebelde» (`SC-829c9e68bc55`); «robo de cuatro machos mulares de la cuadra de Juan Olmeda» (`SC-9d6e008513e0`) |
| the brotherhood | «maliçia de las partes contrarias y animo dañado con que siguian el dicho pleito por solo de ynjuriar a su p[ar]te» (`SC-5428497eed89`) |
| the witnesses of the brotherhood | «personas muy honrradas y buenos xpianos temerosos de dios» (`SC-db7b3f0f04e3`) |
| Captain Juan Lorenzo | «a quien por Valiente y Cuidadoso enuie por cauo» (`SC-160091b8f460`) |
| the court | «expendición de moneda falsa y uso de nómbre supuesto» (`SC-8be362df6ee3`) |
| Juan Moreno Fernández | «será declarado rebelde» (`SC-6429ec635290`); «hurto de caballerías» (`SC-d9fde5cd6f74`) |
| Jofre | «moltes altres soberguer[i]es nouitats e vexacions de cadaldia» (`SC-4e6c3d5d4e3f`) |
| Vicente Heredia Campos and María de las Mercedes de la Cruz Cabrera | «hurto de cuatro burros de la propiedad de Guillermo Morales y Manuel» (`SC-1f513cf531fb`); «serán declarados rebeldes» (`SC-5269be06c375`) |
| the court | «hurto de dinero» (`SC-9780dc5cdff7`) |
| Francisco Nieto Conejo | «será declarado rebelde» (`SC-61cfcabf4167`) |
| the court | «desacato» (`SC-79b1c1a871b8`) |
| those taken | «todos buenos Vasallos del Rey» (`SC-52805af438f2`) |
| the court | «hurto á Antonio Casal» (`SC-9fe3586185e5`) |
| the court | «hurto de cuchillos i&l ¡misino por José Martínez Almodovar» (`SC-279dc29e23cf`) |
| three men | «hurto de tres caballerías menores» (`SC-768b887f1b47`) |
| Rosa Fernández Martínez, Consuelo Pardo Moreno, Isabel Moreno Sánchez and María Valverde | «declaradas rebeldes» (`SC-47885909fb8f`); «robo de géneros al vecino de Boñar» (`SC-6231991e1660`) |
| the court | «hurto de caballerías» (`SC-568f6ba877ca`) |
| Pedro Juan Miró, her husband, | «porque era Christiano» (`SC-15446600d184`) |
| Ferrante Castriota | «plura grata et fructuosa servicia» (`SC-ba9ea8832a08`) |
| what the Spaniard did | «por haber seruido a dios y a esse santo officio» (`SC-c6123730df7b`) |
| the accused | «hera gente de montaña y rrebultosa» (`SC-2ba6d199d9b9`) |
| the court | «robo de ropas y efectos de quincalla á Lucía Lopez» (`SC-9567ccf7bbf5`) |
| the court | «hurto de 25 pesetas al vecino de Miajadas José Corrales González» (`SC-df262b00644b`) |
| the keeper of the castle | «con palabras de amenazas apremio el dicho notario» (`SC-ccaab27c04df`) |
| the court | «robo de dos burras» (`SC-7153a7cc5477`) |
| the people of Las Hurdes | «aquellos españoles que hoy viven donde apenas tienen medios de subsistencia» (`SC-e8ebbcb4083f`) |
| the owners | «se den las gracias en su Real nombre» (`SC-81d9d452593a`) |
| the court | «hurto» (`SC-4ec4d52e863a`) |
| the parents and grandparents of Catalina Aguiló | «son Christianos viejos» (`SC-b6cd24eb2184`) |
| Francisco Blasco | «andava de taberna en taberna por las calles bebiendo y comiendo» (`SC-89a42824c54e`) |
| the Portuguese at court | «tienen y traen esclavos de la Yndia oriental» (`SC-a30d13b60e60`) |
| di(eg)o de villa señor | «vengo muy cansado de camynar y syn blanca y mal dis puesto» (`SC-967c6579da00`) |
| Antonio Collado Romero | «á Antonio Collado Romero, autor de un asesinato horroroso» (`SC-85883dd2fd0c`) |
| a brother of Francisco | «muchas experiencias de su virtud vocación y suficiencia» (`SC-0f11661fb186`) |
| the birth of the bride of Juan Muntaner | «una mujer de limpio, y honrado nacimiento» (`SC-bad111a8b0bf`) |
| the father of Francisco Muntaner | «es un decente pintor» (`SC-3bfafd0fbf43`) |
| most of the masters who made the esparto goods | «p(er) esser morts segons diu lo mateix Any la major part dels mestres» (`SC-df4f43393ad1`) |
| Gabriel López de Salas | «se le mando salir a correr la tierra contra jitanos y bandoleros» (`SC-806e91f9a54e`) |
| the court | «robo de 200 pesetas en el pueblo de Mozota y 500 en el de Cotorrita» (`SC-6fcbbcd58595`) |
| Rosanes | «li seria debitor de xxviij sols p(er) fena y traballs» (`SC-3183fc730482`) |
| Antonio Carles | «aun se piensa q se aprovecho mucho de la hazien da» (`SC-cfb5902f5de6`) |
| Antonio Carles, receiver, | «no administro fielmente el dho cargo» (`SC-c406f0e1211d`) |
| the messenger Nobel | «hizo una zedula falsa en nonbre del R.or de la dha Inq.on» (`SC-3a8427ec30ca`) |
| Pere Pau | «aliarum feminarum illicito et Inhonesto amore affectus» (`SC-07bed9b27ac4`) |
| the draper Antoni Navarra | «confiants dela bondat e prohomenia v(ost)ra» (`SC-a251b0388e08`) |
| the king's good and faithful servants | «los damnos q(ue) han Recivido los buenos y fieles servidores n(uest)ros» (`SC-dca9b2ea48b7`) |
| the church of Olmedilla del Campo | «cuyo robo se perpetró en la noche del día 10 al 11 de Octubre» (`SC-b2251ae23585`) |
| the court | «hurto» (`SC-831ba2eb9f93`) |
| Francisco Monteserín García and Aquilino Virosta Clemente | «tentativa de expendición de moneda falsa» (`SC-fea7d2ef6925`) |
| Joan Cornet | «Confidentes admodum de fide Industria pericia legalitate atque animi probitate» (`SC-4fe864b16756`) |
| Perot Galvany | «alium lembum cuius/dam rebelli agermanati» (`SC-6c414de10dc1`); «semper fidelitate(m) / nomen et partes n(ost)ras sequtus fuit» (`SC-9154bdadb8d7`) |
| the court | «robo» (`SC-ae697ee5dc93`) |
| Domingo Alonso, coachman | «algo temeroso se retiro» (`SC-88db60c45c19`); «dio miedo a este de Clarante y temeroso se retiro» (`SC-96e2def42a3f`) |
| the court | «hurto de tres caballerías en la feria de Santiago de Yillanofar» (`SC-01b6a9c20b41`); «robo de la iglesia de Santa María de esta villa en la noche del 30 de Mayo» (`SC-0a70b9ec057d`) |
| Miquel | «fonch comprat per ell lo dret ques diu de catius e sclaus» (`SC-f1e4166f23fd`) |
| the notaries | «los notaris reebents aq(ue)lls nols volen denunciar segons son tenguts» (`SC-9ccb3ab0e56f`) |
| the owners | «se den las gracias en su Real nombre á los expresados señores» (`SC-9cae15f0a603`) |
| the surname of the grandmother Salvadora Gilabert | «esta calificado el apellido de gilaberts» (`SC-e12a77b2c0e7`) |
| the surnames of Nicolás Pomar and Margarita Coll | «estan cali- ficados los apellidos, de nicolas pomar y mar- garita coll su muger» (`SC-2e55405bae2d`) |
| Perot and his wife | «no tenien culpa d(e)la dita sua fugida» (`SC-b64bdf09ca19`) |
| Juan Ligero Casado | «hurto de una caballería menor» (`SC-38c4b9a3e316`) |
| a harness and a collar with bells | «sobre hurto de una tralla y collar con campanillas» (`SC-10885d025d1b`) |
| Anglada | «tiene necessidat de seruirse del de fuera de casa» (`SC-c821a4bc8217`) |
| the people of Cabras | «sitisque Incontinuo timore» (`SC-4b88c1012533`) |
| the town | «quot annis a piratis Saracenis et turquis ibidem frequenter discurentibus molestatur» (`SC-f6a0e5a9feab`) |
| Roque González | «era vn vellaco ynfame picaro» (`SC-92d2d3b55270`) |
| Las Hurdes | «necesita en esta comarca, por sus especiales circunstancias, una mayor atención e impulso» (`SC-a9e325ee745c`) |
| the court | «hurto de caballerías» (`SC-21fcbbb85c75`) |
| the court | «expendicion de moneda falsa» (`SC-033deebe7699`) |
| the court | «muerte violena de Felipe GoT&do y León Játiva» (`SC-57e2a88b8f0e`) |
| Juan Cerrato | «cometido otros delitos heridas y alborotos» (`SC-843daab2d766`) |
| he | «christiano viejo de su origen y dependencia» (`SC-539254ff2aba`); «de buena vida» (`SC-5d89fccb0067`); «hidalgo, noble» (`SC-9c2a6a829f56`) |
| Alonso diez de sosa, priest | «a topado a el L(icencia)do sosa Hermano desta declarante le dice lo mesmo» (`SC-10a6812a37aa`) |
| Elena de sosa and doña ysabel de sosa y villaquiran and Alonso diez de sosa, priest and Maria martinez, maid of the Sosas | «no se le deue dar fee ni credito» (`SC-2652a1c987b6`); «no se les debe dar fee ni credito» (`SC-b03bb83b927f`); «no se les deue dar fe ni credito» (`SC-f6dc75deebc5`) |
| a boy of the family of the organist | «era vn ladronazo» (`SC-c4332c103f5d`) |
| alonso de la paz, her husband | «estandose muriendo su ma rido con muchas ansias» (`SC-9b51481f2f07`) |
| doña ysabel de sosa y villaquiran and Elena de sosa | «en tan mala opinion de maldicientes» (`SC-10dd40cd064b`); «elena i isabel de sossa no hacen fe» (`SC-23ccdc4b828a`); «sus amas fueron testigos falsos en su causa» (`SC-28328906f36d`); «a testigos falssos» (`SC-4c43c8a0a592`); «mala boluntad q(ue) Las dichas sossas an tenido» (`SC-4cfb2f37dceb`); «por ser criada de quien abian sido testigos falsos en su causa» (`SC-8c0f6aff4717`); «ai ban los testigos falsos» (`SC-9329f717cf20`); «siempre a sido de destruirla si pudieran» (`SC-bbc0c6f04e57`); «este testigo y su hermana D(oñ)a ysabel de sosa son testigos falssos» (`SC-e4d0860b59d6`) |
| doña ysabel de sosa y villaquiran and Elena de sosa and Maria martinez, maid of the Sosas | «no se les debe dar Credito» (`SC-1ae48327406e`) |
| geronima, her niece | «Vellaca ojo de breque» (`SC-08f349c8961b`) |
| women | «como muger sin atençion a lo que haçe» (`SC-200b15486fc6`) |
| the court | «robo de un pardo de suela» (`SC-d8d6860055de`) |
| Francisco Gómez | «fue e es rebelde e contumaz» (`SC-f1d48e39f2bb`) |
| Francisco de Mesa | «fran.co de Mesa defraudador» (`SC-9728702185dc`) |
| Francisco, called the Guareño, | «el Guareño fuera homisida es tan publico» (`SC-ee5cc18ffc2e`) |
| the three men | «nosotros somos unos infelises y el Rey no nos da[s] sueldo» (`SC-ce256f66ec85`) |
| these three | «se hallan con el honrroso titulo de Milicianos honrrados» (`SC-4cc70f4ce528`) |
| ju° gallego cerbantes | «era cornudo ju° gallego» (`SC-43a2aa89224d`); «de estado de los hijos dalgo y Regidor de esta villa» (`SC-7080e3046b31`); «dixo que era vn cornudo» (`SC-b5b3123c212e`); «q(ue) era vn cornudo» (`SC-d103414b67f3`) |
| Aaron Pardo | «el nuevo cristiano recibió devotamente la Eucaristía» (`SC-fed485d13165`) |
| the attackers | «inducti dyabolico spiritu divinam ulcionem non timentes» (`SC-8a6a6b5eb051`); «Comminando quod ni recederet eum cum lanceis percuterent» (`SC-ebaf1504818e`) |
| Nicolás Tomás | «no es para hazer cosa mala» (`SC-416ba6f537f7`); «q[ue] serviria bien el dicho off[ici]o» (`SC-7ff8ca25d22f`); «por ser hombre limpio en sangre y de muy buena fama» (`SC-cf83330ec179`) |
| the councillors of the Inquisition of Mallorca | «dan a entender que tiene por suspechosos a los consejeros desse sancto officio» (`SC-4a3564a741f9`) |
| the lower rent | «ses fet per lo Util de nostra Cort» (`SC-182d27538bca`) |
| Gonzalo de Ocampo | «con palabras engañosas e falsas» (`SC-7dab56089fa0`) |
| Pedro Goldeso | «contra Pedro Goldeso por disparo de arma de fuego» (`SC-a9de363cf78f`) |
| the lieutenant | «es un honrado militar que cuenta cerca de 40 años de muy buenos servicios» (`SC-1dfeb9ddebd5`) |
| the court | «hurto de dos cajitas de unos pendientes» (`SC-5a67de8d555c`) |
| the ladies | «las S.ras estan dispuestas a contribuir al alivio de estas infelizes» (`SC-1e2028a5ca95`) |
| the court | «hurto fie los y otras telas» (`SC-a392a4f16051`) |
| Eustasio Alonso Caballero | «por robo y homicidio de lorenzo Jímenez instruyo contra Eustasio Alonso Caballero» (`SC-68ff1e582098`) |
| Isabel Forteza | «capasidad del Sujeto» (`SC-a4e8a5315709`); «no la dixo q(ue) ajunos son ni porq(ue) se hazen, ni esta Confessante lo sabe» (`SC-dafed3c7bac8`) |
| Pere Boquet | «es Ja dies ha constituyt en decrepitut e vuy es tan Indispost» (`SC-f509efca17aa`) |
| Feliciana de Lara | «à mas de su edad, padecia los males q refieren» (`SC-4c96818d3768`) |
| Benito de la Rosa Cerro | «hurto de caballerías» (`SC-2bedddf93f7c`); «será declarado rebelde» (`SC-f047d3db9e28`) |
| the court | «falso testimonio ss les sigue» (`SC-5377277a3f86`) |
| the court | «hurto á los mismos» (`SC-9cb891873ca8`) |
| the court | «robo de prendas á Mariano Jimenez» (`SC-bb8e6210059c`) |
| somebody of Ternate | «ques gran traidor y no saue tratar berdad» (`SC-b955b162d26d`) |
| the person addressed | «de otros ausiliabades bandoleros» (`SC-6253c8005f04`); «traiades arma[s] prohibidas» (`SC-7eea83411e09`) |
| their lords | «sus dueños los haran ser christianos» (`SC-bbb6e526f8eb`) |
| those of Valencia | «ha sido gran descuydo y negligencia delos de alla» (`SC-937720b5d28b`) |
| the court | «robo de caballerías» (`SC-dff11da3aaae`) |
| Pedro de Castro Ortega | «falsificacion de documentos en sustitucion de quintos» (`SC-253fc6e28dd9`); «se les declarará rebeldes» (`SC-35ab2f92e0ad`) |
| the governor Miguel Tacón | «baxo la oferta de hacerlos libres» (`SC-0e496cfaae6c`); «con otras expresiones tan falsas como injuriosas al propio gobernador» (`SC-bf144ec19916`); «habia excitado á los esclavos para que armados á despecho de sus amos» (`SC-fe164d4e0551`) |
| ana del valle and ysabel del valle and catalina perez | «son Personas de muy buena opinion y fama y temerosas de dios» (`SC-3880ecea7810`) |
| the court | «expendición de moneda falsa» (`SC-e3e2e65b18b1`) |
| the court | «robo ejecutado á D» (`SC-d724e1f11763`) |
| the court | «sustracción de alhojas y efectos de la casa de Agustina Flores» (`SC-ff6228851832`) |
| Ramón Avellán | «robo en la casa habitacion de Francisco Tercero» (`SC-69d09fccca7e`); «será declarado rebelde» (`SC-79267062b14b`) |
| the husband of Mencía | «compro tres esclavos negros para labrar su hazienda» (`SC-33bcf5b9fd09`) |
| the court | «hurto de bueyes» (`SC-679606789ad8`) |
| the court | «robo con otros en la casa de Isabel Sanchez» (`SC-9e0e2c5be87b`) |
