# Bajo qué grupo se enseña cada frase de la red de palabras

- **Hecho por:** claude-opus-5-6, 27 de diciembre de 2026. **Un solo lector**
- **De dónde sale:** de los juicios que ya usaba la página de palabras del observatorio, comparados con la vista `v_words_said` de la versión 6.0.65. No se abrió ningún documento
- **Para qué sirve:** muchas frases hablan de una persona sin nombrar ningún grupo («declaramos al dicho diego moreno por onbre libre»), y la vista no decía dónde enseñarlas. Ahora lo dice, y dice también si hablan del grupo o de una persona

**No pone a nadie en ningún grupo.** Cómo llama cada papel a cada persona está en las afirmaciones (`claims`). Esto solo sirve para enseñar y encontrar las frases, y lo firma un lector.

## Lo que hay

- **255 frases colocadas:** 180 hablan del grupo, 7 de varias personas y 68 de una sola. 56 son de textos descompuestos cuyas palabras no nombran el grupo. Las demás ya tenían grupo, y solo se dice de quién hablan.
- **15 rasgos con su idea:** catorce de *Tomás el quinquillero* y uno de *Gloria*, que estaban en la página y no en la base.
- **5 voces** de *Tomás el quinquillero*.
- **Cinco frases que la página no tenía** y cuyas palabras sí dicen de quién hablan: cuatro de la carta de 1505 sobre Joan Lombart, «negre», y «Están muy ricos los descendientes de Judios», de 1778.

**Corregido el 27 de diciembre de 2026.** Se quitan dos filas de `placed`, porque la ficha del pasaje ya no es de ese grupo. «Tan ecsecrados, tan envilecidos, tan abyectos» (`PO-1a43ee6f7f2d`) y «un judio? Menos... ¡un agote!» (`PO-7e9b1a68bc92`) estaban también bajo los judíos, y las dos frases dicen que los agotes son los más despreciados. Quedan 253 filas de las 255.

## Con qué cuidado hay que leerlo

- **Lo que se dice de una persona no se dice del grupo.** Que un boticario llame borracha a una mujer a la que compró no dice nada de nadie más. Por eso está `about`.
- **«Del grupo» incluye lo que está atado a él:** sus bienes, sus padres, lo que se hace con ellos o lo que otros sufren por ellos, según quien habla.
- **Luisa** es voz propia porque se crió como hija de Tomás y cree serlo. La página la tenía como alguien que habla en su favor.
- **Alonso el negro, Juan negro, Diego Moreno, Ysabel de Salamanca y Catalina** están bajo quienes son llamados negros porque así los llaman sus pleitos. También son personas a las que otros tenían por esclavas, y ahí no se han puesto otra vez.

## Las que se quedan sin colocar

Hablan de otra gente, o sus palabras no dicen de qué grupo:

- `SC-23486887c4bc`, `liar`: «para se excusar, y tomar color de poder vivir en los lugares, siendo verdaderamente vagamundos, tienen algunas tendezuelas con cosas de come»
- `SC-267e02063bb1`, `rustic`: «rústico labriego»
- `SC-26fa944dd905`, `unworthy`: «indigno de tí»
- `SC-30dc5deac61d`, `noble`: «que fueran hombres hixosdalgo»
- `SC-64445079b437`, `enslaved`: «los lleuan para hazerlos esclauos»
- `SC-8354a8192922`, `despised`: «los oficios baxos, viles y mecánicos»
- `SC-8354a8192922`, `infamous`: «los oficios baxos, viles y mecánicos»
- `SC-975907f42a49`, `liar`: «los que con pretexto de estudiantes, ó con el de romeros ó peregrinos, sacan pasaportes»
- `SC-b820c585e57a`, `liar`: «¡Impostor, cien veces impostor!»
- `SC-c71b1cc5c1b7`, `bad`: «pareçio que lo hazia de maliçia y de vellaco»
- `SC-dc5acd191ac3`, `idle`: «no es en verdad para ociosos, pobres y abatidos»
- `SC-dc5acd191ac3`, `poor`: «no es en verdad para ociosos, pobres y abatidos»
- `SC-e6ef751d3b3e`, `fanatic`: «tu fanatismo»
- `SC-fff43aa1b3b6`, `clean_blood`: «hixosdalgo limpios»

## Las frases colocadas

| Registro | Palabras | Grupo | De quién habla |
| --- | --- | --- | --- |
| `SC-34cbe13aabc7` | «muchos de nuestros subditos rreçiben dello agravio e mal enxenplo e son danificados de vosotros» | `COM.GITANO` | `group` |
| `SC-33639ce33773` | «muchos hombres, y mugeres de mal vivir toman» | `COM.GITANO` | `group` |
| `SC-32f54a078a95` | «para continuar los excessos q̃ cometen» | `COM.GITANO` | `group` |
| `SC-1c0c01685b32` | «fuesse avido por hurto» | `COM.GITANO` | `group` |
| `SC-f06525f589fa` | «son acometidos de esta gente tan perniciosa» | `COM.GITANO` | `group` |
| `SC-eea8c00fd7d0` | «este era el medio mas eficàz de contenerlos, y de descubrir sus delitos» | `COM.GITANO` | `group` |
| `SC-5278000a2b13` | «los bienes, que possèian muebles, ò raìces, no havian sido adquiridos criminosamente» | `COM.GITANO` | `group` |
| `SC-582c362c71b6` | «por ser como son mugeres pobres» | `COM.GITANO` | `group` |
| `SC-694e7c0cba55` | «sin refugio ning(un)o» | `COM.GITANO` | `group` |
| `SC-2d7b2a67863a` | «padres ladrones» | `COM.GITANO` | `group` |
| `SC-7c52ab331ae6` | «desdichada de aquella que en vuestras lenguas deposita su secreto» | `COM.GITANO` | `group` |
| `SC-947ece42ad7c` | «aqui nos tienen en poco» | `COM.GITANO` | `group` |
| `SC-0c12616a692e` | «no somos ladronas» | `COM.GITANO` | `group` |
| `SC-a52b8253a485` | «ni rogamos a nadie» | `COM.GITANO` | `group` |
| `SC-ed6d08b6887f` | «siempre se adelanta(n) a sus años» | `COM.GITANO` | `group` |
| `SC-b54b142870de` | «declaramos al dicho alonso el negro por persona libre» | `ORI.NEGRO` | `person` |
| `SC-890245eb2195` | «estando en la çibdad de bugia tubiera e tenia por su esclavo al dicho alonso el negro» | `ORI.NEGRO` | `person` |
| `SC-61ffe7f56ef4` | «por tal esclavo fuera tenido e avido de todos aquellos que le conosçieran» | `ORI.NEGRO` | `person` |
| `SC-138c03d3bf22` | «el dicho su parte le resçibiera por su esclavo» | `ORI.NEGRO` | `person` |
| `SC-a1f4f3f36a10` | «trataban como a esclavo» | `ORI.NEGRO` | `person` |
| `SC-3a0d8de1b7bb` | «huyera de la dicha çibdad de avila» | `ORI.NEGRO` | `person` |
| `SC-f8b1a11fd557` | «a los dichos sus fijos ser libres» | `ORI.NEGRO` | `these` |
| `SC-064118c857ca` | «quera libre» | `ORI.NEGRO` | `person` |
| `SC-f30962cf7514` | «la qual avia bendido por exclava siendo libre» | `ORI.NEGRO` | `person` |
| `SC-c477a30dfb6e` | «siendo libre, porque donde navan [nacían ?] lo eran» | `ORI.NEGRO` | `person` |
| `SC-4f62cc00be6d` | «siendo libre en Francia avia de sser lo tanbien en Espana» | `ORI.NEGRO` | `person` |
| `SC-2ba95d85a221` | «juan negro esclabo que fue de lope garçia de çuazo» | `ORI.NEGRO` | `person` |
| `SC-d08eff507fb7` | «declaro el dicho juan negro ser honbre libre» | `ORI.NEGRO` | `person` |
| `SC-c3feb8479e6a` | «no cativo» | `ORI.NEGRO` | `person` |
| `SC-8b7b4782c31e` | «por que sea notorio a todos como el dicho juan negro es libre» | `ORI.NEGRO` | `person` |
| `SC-21d0f171f6d7` | «le declarase por libre» | `ORI.NEGRO` | `person` |
| `SC-b36acd59b306` | «quel dicho negro era esclabo suyo» | `ORI.NEGRO` | `person` |
| `SC-02d92ca965f5` | «declaramos al dicho diego moreno por onbre libre» | `ORI.NEGRO` | `person` |
| `SC-1148bec12473` | «le avia bendido una esclaba negra por presçio de doze mill maravedis» | `ORI.NEGRO` | `person` |
| `SC-f98229a27af6` | «no viçiosa ni borracha» | `ORI.NEGRO` | `person` |
| `SC-dca33cd98914` | «no viçiosa ni borracha» | `ORI.NEGRO` | `person` |
| `SC-b9c24ea90691` | «hera borracha e tenia otras tachas encubiertas» | `ORI.NEGRO` | `person` |
| `SC-9f784ea9debd` | «la dicha esclaba no balia nada» | `ORI.NEGRO` | `person` |
| `SC-03f6a1535f90` | «el dicho miguel garçia hera esclavo de los rrebelados del dicho rreino de granada» | `REL.MORISCO` | `person` |
| `SC-30eef59ae87f` | «de la hedad que dicho tenia hera libre» | `REL.MORISCO` | `person` |
| `SC-b27b5b23347d` | «sirbiendose del como de su esclavo que hera» | `REL.MORISCO` | `person` |
| `SC-ac8d1b61955f` | «declaro por honbre libre al dicho alonso de baambre morisco» | `REL.MORISCO` | `person` |
| `SC-f764a8be7108` | «no podia ser declarada por libre» | `REL.MORISCO` | `person` |
| `SC-87c15d14e322` | «moriscos e tales personas a quien no se les debia dar fe ni credito» | `REL.MORISCO` | `these` |
| `SC-e76cc2f5f6cd` | «porque era fuxitiba» | `REL.MORISCO` | `person` |
| `SC-80a9073783d5` | «por solo aber su parte errado a su esclaba» | `REL.MORISCO` | `person` |
| `SC-3fedced30863` | «su parte era libre e ansi lo tenia probado» | `REL.MORISCO` | `person` |
| `SC-59f8f4c5e12c` | «no era esclaba» | `REL.MORISCO` | `person` |
| `SC-3a4fe865639d` | «ques era fuxitiba pues no era esclaba» | `REL.MORISCO` | `person` |
| `SC-8dae91916ded` | «es Sugeto de buena vida, fama y costumbres» | `OCC.QUINCALLERO` | `person` |
| `AG-7c6d5bd16b8b` | «ils portent des armes à feu et autres armes tranchantes avec pointe» | `COM.AGOTE` | `group` |
| `AG-970c66c1e9b5` | «la tache et le mépris qui suit encore les gens de cette sorte que rien n'est capable d'effacer» | `COM.AGOTE` | `group` |
| `PO-0b4a136c2331` | «infestado de moros y judíos» | `COM.AGOTE` | `group` |
| `PO-0b4a136c2331` | «infestado de moros y judíos» | `REL.JEW` | `group` |
| `PO-0b4a136c2331` | «infestado de moros y judíos» | `REL.MUSLIM` | `group` |
| `PO-1a43ee6f7f2d` | «tan ecsecrados, tan envilecidos, tan abyectos» | `COM.AGOTE` | `group` |
| `PO-1a43ee6f7f2d` | «tan ecsecrados, tan envilecidos, tan abyectos» | `REL.JEW` | `group` |
| `PO-30b5234e6b17` | «¡No os acerqueis á mí..!» | `COM.AGOTE` | `group` |
| `PO-33c2427538da` | «gafos ó leprosos» | `COM.AGOTE` | `group` |
| `PO-55e06c55ad2e` | «es un leproso» | `COM.AGOTE` | `group` |
| `PO-7e9b1a68bc92` | «un judio? Menos... ¡un agote!» | `COM.AGOTE` | `group` |
| `PO-7e9b1a68bc92` | «un judio? Menos... ¡un agote!» | `REL.JEW` | `group` |
| `PO-803bc1303ad6` | «cuyos ascendientes hubiesen sido atacados de la lepra» | `COM.AGOTE` | `group` |
| `PO-a8188d84a1b4` | «reputada por maldita del cielo» | `COM.AGOTE` | `group` |
| `PO-ac69d585d796` | «perseguida tambien y bárbaramente sacrificada» | `COM.AGOTE` | `group` |
| `PO-ac69d585d796` | «perseguida tambien y bárbaramente sacrificada» | `REL.JEW` | `group` |
| `PO-ac69d585d796` | «abyecta» | `COM.AGOTE` | `group` |
| `PO-ac69d585d796` | «abyecta» | `REL.JEW` | `group` |
| `PO-be63dcf25641` | «la doble proscripcion de hebreo y de leproso» | `COM.AGOTE` | `group` |
| `PO-be63dcf25641` | «la doble proscripcion de hebreo y de leproso» | `REL.JEW` | `group` |
| `PO-c46bff0c7795` | «se tornen agotes» | `COM.AGOTE` | `group` |
| `PO-c6ef9f6444fb` | «los pecadores» | `COM.AGOTE` | `group` |
| `PO-c6ef9f6444fb` | «los pecadores» | `REL.JEW` | `group` |
| `PO-c6ef9f6444fb` | «los pecadores» | `REL.MUSLIM` | `group` |
| `PO-fd1114e041e5` | «la mancha del agote» | `COM.AGOTE` | `group` |
| `AG-03779dcd8a68` | «andaba bagando sin se abezindar» | `COM.GITANO` | `person` |
| `AG-066ec49b78e6` | «el susodicho abia estado en galeras e abia quebrantado el destierro» | `COM.GITANO` | `person` |
| `AG-57d56abfef79` | «no abia andado ni andaba bagando quando le abian prendido» | `COM.GITANO` | `person` |
| `AG-982668070268` | «era buen cristiano e de buena bibienda e de opinion e fama» | `COM.GITANO` | `person` |
| `AG-a6c61a32ebfd` | «hurtando e robando las cabalgaduras que allaba en el canpo, e con algunas dellas abia ssido aprehendido» | `COM.GITANO` | `person` |
| `AG-d16b17b0e25b` | «abia bibido sienpre muy bien de su trabaxo, sin azer agrabio a nayde [?]» | `COM.GITANO` | `person` |
| `AG-0c30ffb247a8` | «por ser la gente de la calidad que es» | `COM.GITANO` | `group` |
| `AG-21f3de6fd7b6` | «roban los canpos e destruyen las heredades, e matan e hieren a quien se lo defiende» | `COM.GITANO` | `group` |
| `AG-23dbaaf73e37` | «en los poblados hurtan e engañan a los que con ellos tratan» | `COM.GITANO` | `group` |
| `AG-4d128c0ff268` | «no tienen otra manera de bivienda» | `COM.GITANO` | `group` |
| `E-2bde97de02fb` | «so color q(ue) son adevinos engañan a los labradores e otras personas della y los roban» | `COM.GITANO` | `group` |
| `H-08455173aa0a` | «que son personas que non biven linpiamente» | `COM.GITANO` | `these` |
| `AG-c7c42a701009` | «por los grandes daños e hurtos que en ellos fazen» | `COM.GITANO` | `group` |
| `AG-f15087ce7b9e` | «haziendo grandes daños e insultos, e lo que peor es contra la pobre gente» | `COM.GITANO` | `group` |
| `PO-8098db92e155` | «vamos á entrar en chirona» | `COM.GITANO` | `group` |
| `PO-8098db92e155` | «trátase de una muerte» | `COM.GITANO` | `group` |
| `PO-156d2698b3eb` | «errantes» | `COM.GITANO` | `group` |
| `PO-156d2698b3eb` | «da la forma definitiva al cante jondo» | `COM.GITANO` | `group` |
| `PO-271e324df2e8` | «la creación de estos cantos» | `COM.GITANO` | `group` |
| `PO-42f959b6fed5` | «antes que los gitanos llegaran a ella» | `COM.GITANO` | `group` |
| `PO-5dbdcda5b3cc` | «un orígen índico» | `COM.GITANO` | `group` |
| `PO-a59ecbf9b978` | «entran en España con los Ejércitos sarracenos» | `COM.GITANO` | `group` |
| `PO-ee0f78aa0288` | «perseguidas por los cien mil ginetes del Gran Tamerlan» | `COM.GITANO` | `group` |
| `PO-0eaf60c60e48` | «en el potro callamos» | `COM.GITANO` | `group` |
| `PO-0eaf60c60e48` | «de noche hurtamos» | `COM.GITANO` | `group` |
| `PO-29e8bde38187` | «antes Angel q(ue) Gitana» | `COM.GITANO` | `group` |
| `PO-2a3a5bcbdee4` | «bien aya quien no os echa en galeras a todos» | `COM.GITANO` | `group` |
| `PO-39f674b921e8` | «aun entre los demonios ay vnos peores que otros» | `COM.GITANO` | `group` |
| `PO-4862fc089e08` | «El diablo tienen» | `COM.GITANO` | `group` |
| `PO-5ad0d3f32b1d` | «guardamos inuiolableme(n)te la ley de la amistad» | `COM.GITANO` | `group` |
| `PO-5e64245a9ff2` | «la gana del hurtar, y el hurtar son en ellos como acidentes inseparables» | `COM.GITANO` | `group` |
| `PO-6dfd3eddad4a` | «pobre» | `COM.GITANO` | `person` |
| `PO-7e69b93adf48` | «no es poco serlo, para ser Gitana» | `COM.GITANO` | `group` |
| `PO-7ee3b64e452f` | «jubilada en la ciencia de Caco» | `COM.GITANO` | `group` |
| `PO-801bfebe989e` | «y sobre todo Gitano» | `COM.GITANO` | `group` |
| `PO-9b31bc5a6e10` | «publicos ladrones, y salteadores de caminos» | `COM.GITANO` | `group` |
| `PO-a9eb03aeedc8` | «no nos casamos sino con Gitanas» | `COM.GITANO` | `group` |
| `PO-cae7eca3e3ad` | «hablaua ceçoso» | `COM.GITANO` | `group` |
| `PO-e336a5bdaadc` | «Dizen que son hechizeras» | `COM.GITANO` | `group` |
| `PO-36f69a83db5d` | «somos hijos de Undivel» | `COM.GITANO` | `group` |
| `PO-36f69a83db5d` | «somos agradecidos» | `COM.GITANO` | `group` |
| `PO-3b21482d8382` | «la mágica influencia» | `COM.GITANO` | `group` |
| `PO-50eb714e348f` | «sin patria ni hacienda» | `COM.GITANO` | `group` |
| `PO-57915735cebe` | «como el perro» | `COM.GITANO` | `group` |
| `PO-64306bcf66d4` | «jamás se mezcla su raza» | `COM.GITANO` | `group` |
| `PO-66159ba130b4` | «de la astúcia y la doblez» | `COM.GITANO` | `group` |
| `PO-7a5c4f5989db` | «nómade, errante y rapaz» | `COM.GITANO` | `group` |
| `PO-8c33f6dbbacb` | «de niños y de difuntos» | `COM.GITANO` | `group` |
| `PO-91f56b62a5c3` | «como á infames» | `COM.GITANO` | `group` |
| `PO-91f56b62a5c3` | «conservan su raza» | `COM.GITANO` | `group` |
| `PO-9eb5b5502c34` | «Su tráfico es la mentira» | `COM.GITANO` | `group` |
| `PO-9eb5b5502c34` | «el pillaje sus hazañas» | `COM.GITANO` | `group` |
| `PO-a5e22276bc66` | «perezosos y holgazanes» | `COM.GITANO` | `group` |
| `PO-1dd0673132c6` | «pena de los gitanos!
Pena limpia y siempre sola.» | `COM.GITANO` | `group` |
| `PO-285949ed3488` | «te regalaron el traje» | `COM.GITANO` | `group` |
| `PO-3ac245a1dd2e` | «en sus fraguas
forjaban soles y flechas» | `COM.GITANO` | `group` |
| `PO-533c3924f507` | «tocaban acordeones» | `COM.GITANO` | `group` |
| `PO-62c28e198fe8` | «harían con tu corazón
collares y anillos blancos.» | `COM.GITANO` | `group` |
| `PO-af69a16bb88d` | «Ciudad de dolor» | `COM.GITANO` | `group` |
| `PO-c73f8c659790` | «mal vestida» | `COM.GITANO` | `person` |
| `PO-09d5c0829372` | «un rito de su raza» | `COM.GITANO` | `group` |
| `PO-29b551a86ad3` | «un ladrón como toos los gitanos» | `COM.GITANO` | `group` |
| `PO-2a304f23e4b5` | «los pobres gitanos» | `COM.GITANO` | `group` |
| `PO-36974a6b535d` | «la indolencia de raza» | `COM.GITANO` | `group` |
| `PO-390bd8ac9e85` | «pedigüeños y un tanto ladrones» | `COM.GITANO` | `group` |
| `PO-390bd8ac9e85` | «la docilidad de una raza perseguida» | `COM.GITANO` | `group` |
| `PO-5245fd53b32f` | «el lloriqueo servil y la codicia insaciable propios de la raza» | `COM.GITANO` | `group` |
| `PO-97e85c58a06d` | «los cañís no somos ná» | `COM.GITANO` | `group` |
| `PO-d51602ff2520` | «la sonrisa aduladora» | `COM.GITANO` | `group` |
| `PO-df4f0a5cd573` | «sus atávicos instintos de raza» | `COM.GITANO` | `group` |
| `H-34cfb1c8e2e7` | «pertenecen á una raza infame y maldita» | `COM.VAQUEIRO` | `group` |
| `AG-038e1ed35b97` | «dellos se aprovechavan muchos pueblos en Castilla de carnes para matar, y de quesos e manteca» | `COM.VAQUEIRO` | `group` |
| `AG-0dda4a663b5a` | «por faltar ellos ya no avia ministro que quisiese servir, y çesava el ofiçio divino» | `COM.VAQUEIRO` | `group` |
| `AG-26cdcff7f499` | «tales maneras por donde fazian fraude en sus alcavalas e buscavan modos para no las pagar, yendo a ferias francas y otros lugares» | `COM.VAQUEIRO` | `group` |
| `AG-305b49f986d9` | «aunque la menor parte del año en los dichos conçejos stoviesen, por solo ello alli dezmavan y pagavan por toda casa» | `COM.VAQUEIRO` | `group` |
| `AG-45b125d19896` | «a manera de los de Hegipto, de que yo ni aun sus vezinos se aprovechavan» | `COM.VAQUEIRO` | `group` |
| `AG-529bbe5c8814` | «conprando pan ante mano e vendiendolo despues en grandes preçios» | `COM.VAQUEIRO` | `group` |
| `AG-52eddc139348` | «no tenian casa ni morada, salvo los canpos y montes, donde en ynvierno y verano abitavan en sus cavañas con sus mugeres e hijos, sin entrar en poblado» | `COM.VAQUEIRO` | `group` |
| `AG-6d2d77baf62b` | «ansimismo pagan de los maravedis de las alcavalas e serviçios de su magestad» | `COM.VAQUEIRO` | `group` |
| `AG-744c644b1f0c` | «avia muchos provechos en toda la tierra donde stavan» | `COM.VAQUEIRO` | `group` |
| `AG-78b3044df39b` | «siendo los dichos sus partes unos pobres vaqueros, segund que heran, qualquier premia se divia juzgar por muy bastante» | `COM.VAQUEIRO` | `group` |
| `AG-c491c3e2e5a1` | «quando no heran vistos, los panes, yervas y cotos de bueis de sus vezinos con puercos y otros ganados que trayan» | `COM.VAQUEIRO` | `group` |
| `AG-c551fbb64b7e` | «mas desto pagavan e contribuyen [en] los dichos conçejos e cotos y lugares dellos con los vezinos dellos en las otras pagas» | `COM.VAQUEIRO` | `group` |
| `AG-d26c2d5b6df8` | «se andavan a su voluntad de puerto en puerto sin tener asiento alguno» | `COM.VAQUEIRO` | `group` |
| `AG-d6077ca778eb` | «pagavan la terçera parte del encabeçamiento» | `COM.VAQUEIRO` | `group` |
| `AG-e1ac1ec5a4b7` | «heran vasallos de la corona real» | `COM.VAQUEIRO` | `group` |
| `AG-f189197e54ac` | «los dichos vaqueros presentes ni los pasados ningun provecho consiguio dellos el dicho prinçipado ni otra parte donde abitavan, sino muchos daños» | `COM.VAQUEIRO` | `group` |
| `AG-f3e829a6a2ec` | «vaqueros y gentes tan sinple e de tan poco saber» | `COM.VAQUEIRO` | `group` |
| `H-afd38c3b8faa` | «en lo general son desaliñados y sucios» | `COM.VAQUEIRO` | `group` |
| `E-9ca3a214c254` | «fingidamente se hazen vecinos del dicho valle de Somyedo» | `COM.VAQUEIRO` | `group` |
| `H-c1d472cd1de3` | «teniendolos generalm(en)te por sospechosos al modo que en Castilla los Portugueses» | `COM.XUETA` | `group` |
| `AG-131c832a6ea4` | «idóneos para exercer las artes, oficios, y labranza, del mismo modo que á los demás vasallos» | `COM.XUETA` | `group` |
| `AG-86a968ae76f6` | «eran en todo iguales á los demás vasallos honrados, y hombres buenos de estos Dominios» | `COM.XUETA` | `group` |
| `PO-0407873a5f6f` | «seres de miseria sórdida y contacto viscoso» | `COM.XUETA` | `group` |
| `PO-0748cd181e41` | «los chuetas son gente muy mala» | `COM.XUETA` | `group` |
| `PO-4dfac1c4e8ed` | «la peor desgracia que le podía ocurrir á un mallorquín» | `COM.XUETA` | `group` |
| `PO-5acaaadb61fa` | «un réprobo, una especie de apestado» | `COM.XUETA` | `group` |
| `PO-5b39b1b835ff` | «los malditos, los réprobos» | `COM.XUETA` | `group` |
| `PO-6c26b41fdddd` | «todos los pecados de su raza» | `COM.XUETA` | `group` |
| `PO-7074504b58b9` | «odio absurdo de siglos» | `COM.XUETA` | `group` |
| `PO-8935a3312916` | «la seguridad de los de su raza para desentrañar los más confusos negocios» | `COM.XUETA` | `group` |
| `PO-9bc3a47a789b` | «los chuetas estaban cubiertos» | `COM.XUETA` | `group` |
| `PO-beb778c7f6da` | «Sólo podía juntarse con las de su raza» | `COM.XUETA` | `group` |
| `PO-c18f6a0bb303` | «un fanatismo semita» | `COM.XUETA` | `group` |
| `PO-d4f0a4968b91` | «¿Para qué necesitan los chuetas tener dignidad» | `COM.XUETA` | `group` |
| `PO-e90216299efc` | «una raza aparte y envilecida» | `COM.XUETA` | `group` |
| `PO-e90216299efc` | «una raza aparte y envilecida» | `REL.CONVERSO` | `group` |
| `PO-ec408db5f635` | «algo tendrán cuando les odian» | `COM.XUETA` | `group` |
| `PO-ec408db5f635` | «más católicos que los otros» | `COM.XUETA` | `group` |
| `PO-f2fb02b51249` | «el réprobo» | `COM.XUETA` | `group` |
| `H-9d62f309760c` | «enfermas e corronpidas del mal de las bubas» | `HEA.BUBAS` | `these` |
| `H-d21f33aef397` | «Dios nuestro Señor avia sido serbido de tocarle con su mano» | `HEA.LEPROSY` | `these` |
| `H-1488e9e731bc` | «no es borracho ladron ni guidor» | `LEG.ENSLAVED` | `person` |
| `AG-9d9dcee58aaf` | «porque no se le fuese por ser como era fugitiba» | `LEG.ENSLAVED` | `person` |
| `H-d2aa148831dd` | «los esclavos humildes y laboriosos cultivan por su cuenta» | `LEG.ENSLAVED` | `group` |
| `H-83dca0f56b64` | «atento el engaño con que bivia de azerse pobre teniendo caudal y que comer» | `LEG.FOREIGNER` | `person` |
| `H-288d8951f5a8` | «nos molestaban con sus artificiosos clamores» | `MOV.BEGGAR` | `group` |
| `H-23d07d39ef18` | «es insigne embustera, y q(ue) con sus patrañas engaña la sinceridad, y simplicidad de aquellas gentes» | `OCC.HEALER` | `person` |
| `E-9900c4d3c7fc` | «consumiendose en ello el pan de los verdaderos pobres originarios» | `OCC.PEDLAR` | `group` |
| `H-ca4004fa79d3` | «tan gran bebedor como el maior saludador» | `OCC.SALUDADOR` | `these` |
| `AG-b8600faf48c3` | «ques muy buen offiçial de çerero y rico de posesiones y caudal» | `ORI.BERBERISCO` | `person` |
| `AG-e05ebe0b32f9` | «fue y es muy buen cristiano y hombre de bien» | `ORI.BERBERISCO` | `person` |
| `H-e7af7f5bd05d` | «El color nos parece que no es un obstáculo para que obre el ingenio» | `ORI.MULATO` | `group` |
| `H-0e13511827c7` | «a sido mas violenta la tentacion del enemigo comun» | `REL.CONVERSO` | `group` |
| `H-23c9acf45a4b` | «de aquellos que fueron a crucificar a christo» | `REL.CONVERSO` | `group` |
| `PO-f37466f6f0c7` | «tan bueno y tan honrado como cada» | `REL.CONVERSO` | `group` |
| `H-de99a849bd81` | «q(ue) Melo era un Judio rico» | `REL.JEW` | `person` |
| `H-8b395886c2e9` | «no piensan ellos ocuparse en otra cosa que en su comercio» | `REL.JEW` | `group` |
| `PO-251fd939b1c9` | «misteriosos crímenes» | `REL.JEW` | `group` |
| `PO-81e7c5b39d16` | «me avergüenzo de mi orígen» | `REL.JEW` | `person` |
| `PO-a72cb1d7404a` | «cita con Satanás» | `REL.JEW` | `group` |
| `PO-b9942eaec82c` | «rencoroso y vengativo como todos los de su raza» | `REL.JEW` | `group` |
| `PO-b9942eaec82c` | «más que ninguno engañador é hipócrita» | `REL.JEW` | `group` |
| `PO-e0fa4b937a9a` | «endiablada» | `REL.JEW` | `group` |
| `PO-7ffc443d77df` | «una raza maldecida» | `REL.JEW` | `group` |
| `PO-7ffc443d77df` | «un alma noble, pura, inmaculada» | `REL.JEW` | `group` |
| `PO-8a987bde3fc6` | «quién nos presta dinero» | `REL.JEW` | `group` |
| `PO-923918466e1a` | «un miserable judío» | `REL.JEW` | `group` |
| `PO-381870734081` | «conservaban su religión y su independencia de raza» | `REL.JEW` | `group` |
| `PO-0183db7e4b96` | «el dinero porque fué vendido el Señor» | `REL.JEW` | `group` |
| `PO-1dd3343b4645` | «las virtudes domésticas» | `REL.JEW` | `group` |
| `PO-1fab123367d2` | «sacrificando á Jesús» | `REL.JEW` | `group` |
| `PO-1fab123367d2` | «se imposibilitó en conjunto para la redención» | `REL.JEW` | `group` |
| `PO-4a7b40fcc0c5` | «honrados israelitas» | `REL.JEW` | `group` |
| `PO-4a7b40fcc0c5` | «ni uno solo ha abjurado la ley» | `REL.JEW` | `group` |
| `PO-5b2f474bc29f` | «raza sin patria» | `REL.JEW` | `group` |
| `PO-86fbade63c36` | «Merecido baldón» | `REL.JEW` | `group` |
| `PO-8ec683843891` | «mala religión» | `REL.JEW` | `group` |
| `PO-9fdf75c81e44` | «raza maldita por Dios» | `REL.JEW` | `group` |
| `PO-9fdf75c81e44` | «expía el crimen de deicidio» | `REL.JEW` | `group` |
| `PO-ae717b0adba5` | «la suerte infelíz de mi raza» | `REL.JEW` | `group` |
| `PO-d7f77f90448b` | «raza deicida» | `REL.JEW` | `group` |
| `PO-d8eb2b5e9d1b` | «Deicida» | `REL.JEW` | `group` |
| `AG-c0718a891d77` | «hera capaz de qualquiera trayçion» | `REL.MORISCO` | `person` |
| `AG-0f3fd6b1f8a0` | «a la necesidad que del ay en la dicha villa» | `REL.MORISCO` | `person` |
| `AG-56fc3c603f72` | «en la guerra del nos sirvio, siendo official de curar quebrados y desconcertados y çirujia» | `REL.MORISCO` | `person` |
| `AG-20d59128b8b9` | «no havian guardado la ley de dios» | `REL.MORISCO` | `these` |
| `AG-117c4a38958f` | «hacian rrovos en las de la ovediencia de V.M., y se llevavan los indios christianos cautivos, niños y mugeres» | `REL.MUSLIM` | `group` |
| `AG-220e262be635` | «por los muchos rrobos, muertes y cautiberios que hacian a los obedientes a su Magestad» | `REL.MUSLIM` | `group` |
| `PO-e9c9c3f0bbb6` | «La chaqueta es el uniforme del trabajo» | `OCC.QUINCALLERO` | `person` |
| `PO-93815d86a5f7` | «ayuda á todo el mundo» | `OCC.QUINCALLERO` | `person` |
| `PO-943321745c04` | «yo soy rico de corazon» | `OCC.QUINCALLERO` | `person` |
| `PO-e0499d210f17` | «un pobre quinquillero» | `OCC.QUINCALLERO` | `group` |
| `PO-d0fec7a7a3ee` | «un hombre de bien» | `OCC.QUINCALLERO` | `person` |
| `PO-a3f759e7175c` | «tenderillo» | `OCC.QUINCALLERO` | `person` |
| `PO-82fbaf0f2657` | «No es un nacimiento que se deba desear» | `OCC.QUINCALLERO` | `group` |
| `PO-3cb7b82fc635` | «un hombre honrado» | `OCC.QUINCALLERO` | `person` |
| `PO-3f1f9317b19d` | «tienes buen corazon» | `OCC.QUINCALLERO` | `person` |
| `PO-614b2283b30d` | «puede gastar diez mil duros por dia» | `OCC.QUINCALLERO` | `person` |
| `PO-a763e54a5454` | «he salido del fondo de la pobreza» | `OCC.QUINCALLERO` | `person` |
| `PO-5d41b883a9dc` | «Quien empezó como tú debia acabar amando» | `OCC.QUINCALLERO` | `group` |
| `PO-94eefe917dfe` | «honrado» | `OCC.QUINCALLERO` | `person` |
| `PO-ab41bf4b334f` | «un hombre honrado» | `OCC.QUINCALLERO` | `person` |
| `PO-5c8f3240f2c4` | «palabrotas extranjeras que semejaban ladridos» | `REL.JEW` | `person` |
| `SC-3bfc27353696` | «Están muy ricos los descendientes de Judios» | `COM.XUETA` | `group` |
| `SC-3dea9adde2c6` | «es tant pobre y mendicant» | `ORI.NEGRO` | `person` |
| `SC-6392769cef9e` | «lo dit negre es tant pobre» | `ORI.NEGRO` | `person` |
| `SC-bb9361d4afc6` | «mi desgraciada raza» | `REL.JEW` | `group` |
| `SC-e96e693a412a` | «molt pobre» | `ORI.NEGRO` | `person` |
| `SC-f17fc6d0fad7` | «al dit negre mis(er)able» | `ORI.NEGRO` | `person` |

## Los rasgos con su idea

| Registro | Palabras | Idea |
| --- | --- | --- |
| `PO-e9c9c3f0bbb6` | «La chaqueta es el uniforme del trabajo» | `worker` |
| `PO-93815d86a5f7` | «ayuda á todo el mundo» | `generous` |
| `PO-943321745c04` | «yo soy rico de corazon» | `good` |
| `PO-e0499d210f17` | «un pobre quinquillero» | `poor` |
| `PO-d0fec7a7a3ee` | «un hombre de bien» | `honest` |
| `PO-a3f759e7175c` | «tenderillo» | `despised` |
| `PO-82fbaf0f2657` | «No es un nacimiento que se deba desear» | `despised` |
| `PO-3cb7b82fc635` | «un hombre honrado» | `honest` |
| `PO-3f1f9317b19d` | «tienes buen corazon» | `good` |
| `PO-614b2283b30d` | «puede gastar diez mil duros por dia» | `rich` |
| `PO-a763e54a5454` | «he salido del fondo de la pobreza» | `poor` |
| `PO-5d41b883a9dc` | «Quien empezó como tú debia acabar amando» | `despised` |
| `PO-94eefe917dfe` | «honrado» | `honest` |
| `PO-ab41bf4b334f` | «un hombre honrado» | `honest` |
| `PO-5c8f3240f2c4` | «palabrotas extranjeras que semejaban ladridos» | `despised` |
