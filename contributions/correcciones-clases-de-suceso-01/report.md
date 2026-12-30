# Correcciones: muertes bajo custodia y libertades

Hecho por claude-opus-5-6, 30 de diciembre de 2026. Óscar lo aprobó ese día, después de que varios visitantes de la web tropezaran con dos palabras: 146 personas muertas en la alcazaba de Málaga salían como «catástrofe», y una libertad declarada por el Gobierno, como «gracia».

**Qué cambia.** Hay tres clases de suceso nuevas, `DEATH_IN_CUSTODY` (muerte bajo custodia), `DEATH` (muerte) y `FREEDOM` (libertad), y un campo nuevo, `freedom`, que dice de qué modo sale alguien de la esclavitud o del cautiverio, o que se lo niegan. 96 sucesos cambian de clase y 241 llevan el campo.

**Cómo se ha decidido.** Se han leído el título y la descripción de cada suceso en la versión 6.0.99, uno por uno. No se ha vuelto a abrir ningún documento, y no cambia nada de lo que las fuentes dicen: solo la clase que ponemos nosotros.

**Los 146.** Son un solo suceso (E-e5d99beb8ffb), con 146 personas muertas en un año, y no 146 sucesos.

**Lo que no se toca.**

- Los pleitos siguen siendo pleitos. El campo `freedom` dice cómo acaban, según lo que sabemos. Si no consta el fallo, queda vacío.
- Las licencias para pedir limosna y pagar un rescate siguen siendo `GRACE`: son un permiso, y no la libertad.
- Salir de la cárcel o de galeras no entra en `freedom`.
- E-838be10c43b9 y E-a3c48d7974ed no llevan el campo. El juez no decidió si eran libres: a Juana de Toro le dijo que su demanda no valía en esa forma, y a Rodrigo de Taide le dejó pedirlo después.
- E-6df1d68d1da0: Isabel pierde en la prisión la hija que esperaba, según su dueño. No es una muerte bajo custodia sin más, y se deja como estaba, para que alguien la mire con el documento.
- E-d5187d1c7455: el hospicio de Calahorra no quiere a dos niños, y allí mueren. El suceso cuenta las dos cosas, y se deja como medida.
- E-25bbcb035f4a: la mujer que se ahorca «quizá era una presa». Como no consta, va en `DEATH`, y no en muerte bajo custodia.
- E-a01daf90ef60: el mendigo apareció muerto en la cárcel vieja de Montblanc. No consta que estuviera preso.
- Quedan en `CATASTROPHE` unos pocos accidentes que no lo son del todo, como los heridos de las minas de Riotinto (E-f8de350f4d32) o la quemadura de una mujer en Valls (E-fdce269394d4). No son muertes, y no se ha hecho una clase para ellos.

| Suceso | Título | Clase antes | Clase ahora | Libertad |
|---|---|---|---|---|
| E-c1c0c12267af | El rey declara libres a los esclavos de judíos de Alguer que se bauticen | RULE |  | by_law |
| E-51a5a225b8fc | Un mercader de Mallorca libera a su esclava Magdalena, pero no a la hija que ella había tenido antes | TRAFFICKING | FREEDOM | given |
| E-956cd5e638c3 | Un alcalde de Corte declara libre a Juana canaria frente al gobernador Pedro de Vera | LAWSUIT |  | recognised |
| E-e304aeba9c96 | Dos hombres de las montañas de Jaca se ahogan al cruzar el Gállego hacia Zaragoza | CATASTROPHE | DEATH |  |
| E-0f3e9ddea141 | Pere Valls y su mujer dan la libertad a Beatriu, gomera | TRAFFICKING | FREEDOM | given |
| E-4c8486a94992 | Martinus queda libre en Barcelona por la herejía de su amo | TRAFFICKING | FREEDOM | recognised |
| E-07e7907f6c1e | Un hombre esclavizado reclama su libertad ante la Inquisición, y los inquisidores lo declaran libre | LAWSUIT |  | recognised |
| E-057b98ed6191 | Muere Catalina Guiera y deja dos hijos menores de cuatro años | EVERYDAY | DEATH |  |
| E-eb9b1962e55b | Alvar González de Sotomayor manda que Pedro y Teresa queden libres al morir su mujer | TRAFFICKING | FREEDOM | on_condition |
| E-76013f85bf5c | Un acusado de sodomía muere en el tormento en Medina del Campo | PROSECUTION | DEATH_IN_CUSTODY |  |
| E-8713f79edf73 | Beatrix queda libre en Barcelona por los delitos de un amo anterior | TRAFFICKING | FREEDOM | recognised |
| E-c8f2c96e44f2 | Los tres esclavos de Franciscus Requesens quedan libres en Barcelona | TRAFFICKING | FREEDOM | recognised |
| E-cc7535a6efb6 | Una sentencia declara libres en Barcelona a Magdalena y a su hija Margarita | TRAFFICKING | FREEDOM | recognised |
| E-215a5b63e6a5 | El Consejo da por libre a Diego Canario por su juramento, frente al obispo de Canaria | LAWSUIT |  | recognised |
| E-a5b17dbaa6d7 | El rey confirma en Toledo la libertad de los gomeros y condena en costas a sus supuestos dueños | LAWSUIT |  | recognised |
| E-41a5ee96ed1c | La lugarteniente Juana, reina de Sicilia, declara libres a unos gomeros | LAWSUIT |  | recognised |
| E-cd23d87ae5f9 | Rescate de Antona por mandato de la reina Isabel | TRAFFICKING | FREEDOM | paid_for |
| E-52302b1e899b | La Corona declara libre a Antona de Portugal y a sus descendientes | GRACE | FREEDOM | recognised |
| E-a102bb09d9ca | Juan de Porras deja libre a Juana de Toro en su testamento | GRACE | FREEDOM | given |
| E-eb4a714dbf95 | Juana de Toro gana el pleito por su libertad contra Juana de Porras | LAWSUIT |  | recognised |
| E-3f42469a6f6c | Violante gana el pleito por su libertad contra el adelantado de Cazorla | LAWSUIT |  | recognised |
| E-427497535c76 | La justicia real declara libre a Andrés contra Hernán Arias | LAWSUIT |  | recognised |
| E-12ba0e4a89a6 | García de Villarroel y su mujer liberan a Violante, y ella les besa la mano tres veces | GRACE | FREEDOM | given |
| E-c89d882ad66e | Juan Canario, el panadero, declarado libre contra Juan de Burgos | LAWSUIT |  | recognised |
| E-39cba57c5c91 | Anfreón Cataño rescata a Alí, esclavo de Safi, por 75 meticales de oro | TRAFFICKING | FREEDOM | paid_for |
| E-3288ca8493d1 | Una esclava negra de Valencia pide la libertad, pierde y apela | LAWSUIT |  | denied |
| E-89126faba848 | Pedro de Chaves da libertad por testamento a Isabel y a su hija Catalina, según sus herederos | TRAFFICKING | FREEDOM | given |
| E-b7d01489dbe0 | Pedro de Almazán gana en Valladolid su libertad, la de su mujer y la de su hijo | LAWSUIT |  | recognised |
| E-9b21bcd8983f | Sentencia de libertad para Antona y sus dos hijos contra Jerónimo de Hojeda | LAWSUIT |  | recognised |
| E-973b78d1afb3 | Los alcaldes de Casa y Corte declaran libres a Isabel de Salamanca y a sus hijos | LAWSUIT |  | recognised |
| E-33be8c87475f | Pleito de libertad de Gabriel de Malfelique | LAWSUIT |  | recognised |
| E-ff12a4167865 | Sentencia firme de libertad para Antonio de Aguilar, con costas contra el licenciado Torre | LAWSUIT |  | recognised |
| E-0a4e556fd459 | Los inquisidores de Sevilla declaran libres a Isabel y a su hija Francisca | LAWSUIT |  | recognised |
| E-812a2cc67948 | La Chancillería de Valladolid declara libre a Alonso el negro | LAWSUIT |  | recognised |
| E-c6ced8e0d26e | La Chancillería de Valladolid confirma la libertad de Alonso el negro | LAWSUIT |  | recognised |
| E-6f97eb074739 | Pleito de libertad de Alonso «el negro» contra Pedro del Peso | LAWSUIT |  | recognised |
| E-55ef59766c9d | Muere Catalina de Loarte | EVERYDAY | DEATH |  |
| E-25bbcb035f4a | Una mujer se ahorca, según las preguntas sobre la cárcel de la Inquisición de Toledo | VIOLENCE | DEATH |  |
| E-4c1665fb2c81 | El cacique Enrique muere y deja el cacicazgo a su mujer y a un primo | EVERYDAY | DEATH |  |
| E-842df13d6a64 | La Chancillería de Granada declara libres a los apresados en Guisa | LAWSUIT |  | recognised |
| E-9e3d85413c39 | El comendador mayor Cobos da la libertad a Catalina | TRAFFICKING | FREEDOM | given |
| E-e5a2687f24b4 | Diego Núñez libera ante el alcalde a Ximón, hijo de su esclava | TRAFFICKING | FREEDOM | given |
| E-6760246c40c7 | Diego de Herrera hace libre a Juan | TRAFFICKING | FREEDOM | given |
| E-e736bea3dc5d | Muere Salas, el segundo marido | EVERYDAY | DEATH |  |
| E-7f5d2bec3f10 | Dejan libres a los cuatro esclavos de don Juan Hurtado de Mendoza, en Madrid | TRAFFICKING | FREEDOM | given |
| E-1ee24a46f658 | Rodrigo de Ulloa da a Andrés una carta de horro, a cambio de siete años más de servicio | GRACE | FREEDOM | on_condition |
| E-b7948bb4fe7a | La Audiencia de Valladolid manda readmitir a Andrés de Ulloa, o dejarlo libre | LAWSUIT |  | on_condition |
| E-0d3e42fa91d6 | Pleito de libertad de Andrés de Ulloa | LAWSUIT |  | on_condition |
| E-45b57565ec52 | La justicia de Talavera falla contra la libertad de Ximón | LAWSUIT |  | denied |
| E-d93020c918bc | Los alcaldes mayores del arzobispo de Toledo declaran libre a Ximón | LAWSUIT |  | recognised |
| E-940e40fc3539 | La Chancillería confirma en vista y en revista la libertad de Ximón Núñez | LAWSUIT |  | recognised |
| E-66171dd40fca | Cristóbal de Valdevalvo vende a Marcelo Moreno y a su madre, con la condición de que él sea libre un día | TRAFFICKING |  | on_condition |
| E-fbdf713c777d | Antonio de Riofrío se obliga a pagar el rescate de Gaspar de Baeza | TRAFFICKING | FREEDOM | paid_for |
| E-3fc7ba1b638f | Doña María de Herrera deja libre a Agustín Zapata, si sirve seis años a su hijo | GRACE | FREEDOM | on_condition |
| E-ecab6f5b79fe | La Chancillería de Valladolid declara libre a Agustín Zapata | LAWSUIT |  | recognised |
| E-2214237723f0 | Diego López Ruiz, enfermo, dice que da por libre a Francisco Ruiz | GRACE | FREEDOM | given |
| E-5c9eb303668f | La Chancillería de Valladolid confirma la libertad de Agustín Zapata | LAWSUIT |  | recognised |
| E-85ef87e86d54 | Pleito sobre Agustín Zapata, «membrillo cocido» | LAWSUIT |  | recognised |
| E-4172ac17ffb3 | La Audiencia de Valladolid confirma la esclavitud de Francisco Ruiz | LAWSUIT |  | denied |
| E-2a3e7e268b68 | Antonio de Riofrío deja sus derechos sobre Gaspar de Baeza a Francisco de Barros | GRACE | TRAFFICKING |  |
| E-6d08014e06ee | Pleito de libertad de Francisco Ruiz | LAWSUIT |  | denied |
| E-7de9fea63c81 | La Chancillería declara libres a Juan y Catalina Santo Tomé | LAWSUIT |  | recognised |
| E-ef3da9ffbc50 | La Chancillería de Valladolid declara libres a Juan y a Catalina, de Bilbao | LAWSUIT |  | recognised |
| E-848a4d6b9b9d | La Chancillería de Valladolid confirma que Juan y Catalina son libres | LAWSUIT |  | recognised |
| E-0510583ef5ff | Luis de Ocampo da la libertad a María, por ruego de su mujer, Leonor de Carrillo | GRACE | FREEDOM | given |
| E-6e0cd9e29cd5 | Los alcaldes de Colmenar de Oreja declaran libre a Marcelo Moreno | LAWSUIT |  | recognised |
| E-783f7ea3bea5 | El alcalde mayor confirma que Marcelo Moreno es libre | LAWSUIT |  | recognised |
| E-315356af031f | La Chancillería de Valladolid declara esclavo a Marcelo Moreno | LAWSUIT |  | denied |
| E-6fffa4d2f569 | El obispo Bernardo Manrique deja libre a Martín García con 400 ducados | TRAFFICKING | FREEDOM | given |
| E-cf1dbbdb29b4 | La Chancillería de Valladolid manda dar carta de libertad a Gaspar de Baeza | LAWSUIT |  | recognised |
| E-b403179220d6 | Doña Ana Díaz de Santa Cruz deja libre a Juan Negro en su testamento | GRACE | FREEDOM | given |
| E-5891ffba2eb4 | El alcalde de Salvatierra declara libre a Juan Negro | LAWSUIT |  | recognised |
| E-dd3a2109cafb | La Chancillería de Valladolid confirma que Marcelo Moreno es esclavo | LAWSUIT |  | denied |
| E-9a9739ddae8e | Pleito de libertad de Marcelo Moreno | LAWSUIT |  | denied |
| E-0c4cf63bbc46 | La Chancillería de Valladolid confirma que Gaspar de Baeza es libre, pero debe pagar o servir cinco años | LAWSUIT |  | recognised |
| E-95814333bae1 | Pleito de libertad de Gaspar de Baeza | LAWSUIT |  | recognised |
| E-647c33c65ccc | La Chancillería de Valladolid confirma la libertad de Juan Negro | LAWSUIT |  | recognised |
| E-8296533086f9 | La Chancillería de Valladolid confirma en revista la libertad de Juan Negro, y le concede su vestido | LAWSUIT |  | recognised |
| E-b2e62240f32a | El alcalde mayor de Toledo declara libre a María de Ocampo | LAWSUIT |  | recognised |
| E-176373d93e7a | Juan Negro pide libertad por testamento y amparo por malos tratos | LAWSUIT |  | recognised |
| E-2149880b51c5 | La Chancillería confirma que María de Ocampo es libre | LAWSUIT |  | recognised |
| E-8c336bd3e7bf | Alonso de Zúñiga da la libertad a Francisco para que vuelva a su tierra | TRAFFICKING | FREEDOM | given |
| E-adc090d1aab8 | Un cuñado rescata en Almería a Ángela Hernández y a su madre | TRAFFICKING | FREEDOM | paid_for |
| E-53cff3144c03 | Mueren setenta moriscos de Gor en Herrera de Valdecañas en poco más de un mes | CATASTROPHE | DEATH |  |
| E-55abc69660dd | La justicia de Salamanca declara libre a Antonio Hernández por una promesa de palabra | LAWSUIT |  | recognised |
| E-908a2b371799 | El alcalde mayor de Ávila declara libre a Alonso Herrero | LAWSUIT |  | recognised |
| E-cb0a45d111dc | El alcalde Gaspar Escudero declara libre a Juan Fernández, hijo | LAWSUIT |  | recognised |
| E-1106464f4ca7 | María Serón, morisca, pide la libertad de sus hijos Luis y Francisco | LAWSUIT |  | recognised |
| E-4192d75d22e3 | Luis Herrero, morisco, pide la libertad de su hijo Alonso contra Juan Vázquez Rengifo | LAWSUIT |  | recognised |
| E-95f3d39574a8 | El alcalde mayor de Ciudad Rodrigo declara libre a García, morisco, y manda quitarle los hierros de la cara | LAWSUIT |  | recognised |
| E-16b047756fa2 | El alcalde don Alonso de Arellano declara libres a Luis y a Francisco, hijos de María Serón | LAWSUIT |  | recognised |
| E-76deaa8fa966 | La Chancillería de Valladolid confirma la libertad de los hijos de María Serón | LAWSUIT |  | recognised |
| E-53292aaa1ce6 | Galaz de Burgos pide la libertad de Hernandillo, morisco, contra un clérigo de Valladolid | LAWSUIT |  | recognised |
| E-b82ff2ccd8e3 | Piden en Ciudad Rodrigo la libertad de García, morisco menor, contra un lanero | LAWSUIT |  | recognised |
| E-e958a4f5aca4 | La Chancillería de Valladolid confirma que Alonso Herrero es libre | LAWSUIT |  | recognised |
| E-e9de64938f65 | Juan Fernández, morisco, pide la libertad de su hijo contra el conde de Andrade | LAWSUIT |  | recognised |
| E-3ea854b980a4 | El corregidor de Ávila declara libre a Lorenzo Tajen | LAWSUIT |  | recognised |
| E-ec29da5e9d5c | La Chancillería de Valladolid confirma otra vez que Alonso Herrero es libre | LAWSUIT |  | recognised |
| E-5554b685b5e5 | La Chancillería de Valladolid confirma que García, morisco, es libre | LAWSUIT |  | recognised |
| E-112ddf27842f | El teniente de corregidor de Valladolid deja a Hernandillo, morisco, por esclavo | LAWSUIT |  | denied |
| E-d20ff18033f2 | La Chancillería de Valladolid confirma que Juan Fernández, hijo, es libre | LAWSUIT |  | recognised |
| E-1f446b213c82 | La Chancillería de Valladolid declara libre a Rodrigo de Taide | LAWSUIT |  | recognised |
| E-4dc3f8d72b9b | Pleito de libertad de Rodrigo de Taide | LAWSUIT |  | recognised |
| E-4ee36dee7f15 | Un alcalde de la Chancillería de Valladolid declara libre a Hernandillo, morisco | LAWSUIT |  | recognised |
| E-7ce3e9b07718 | La Chancillería de Valladolid confirma otra vez que Juan Fernández, hijo, es libre | LAWSUIT |  | recognised |
| E-be5937817465 | El corregidor de Valladolid declara libre a Lucas de Almudey y esclavo a su hermano Juan | LAWSUIT |  | some_not |
| E-aae47c371b17 | La Chancillería de Valladolid confirma por segunda vez que García, morisco, es libre | LAWSUIT |  | recognised |
| E-de6733ddb096 | El teniente de corregidor de Valladolid declara libre a Inés Troncosa | LAWSUIT |  | recognised |
| E-5de399a7b701 | La Chancillería confirma dos veces la libertad de Antonio Hernández | LAWSUIT |  | recognised |
| E-8959837fc68a | Gabriel Tajen, morisco, pide la libertad de su hijo Lorenzo contra Juan Vázquez Rengifo | LAWSUIT |  | recognised |
| E-ba00c5e6aaaf | Un alcalde de la Chancillería confirma que Inés Troncosa es libre | LAWSUIT |  | recognised |
| E-5ff844ecbad5 | García de Almudey pide la libertad de sus hermanos Juan y Lucas, moriscos, contra el alguacil mayor | LAWSUIT |  | some_not |
| E-213000083aa0 | El rey manda que Marcos, indio del Poniente, ande como hombre libre | GRACE | FREEDOM | recognised |
| E-4fb63b0eadae | La Chancillería de Valladolid confirma que Juan de Almudey es esclavo | LAWSUIT |  | denied |
| E-f6d4faad98d2 | Otra sala de la Chancillería de Valladolid confirma que Lucas de Almudey es libre | LAWSUIT |  | recognised |
| E-b40043dcf603 | La Chancillería de Valladolid confirma que Lorenzo Tajen es libre | LAWSUIT |  | recognised |
| E-cb8d60d0b145 | La Chancillería de Valladolid confirma las dos sentencias sobre Juan y Lucas de Almudey | LAWSUIT |  | some_not |
| E-94347c79be30 | El teniente de corregidor de Valladolid declara libre a Andrés del Río, morisco | LAWSUIT |  | recognised |
| E-c70594b4f389 | La Chancillería de Valladolid confirma la libertad de Inés Troncosa y condena a la condesa de Altamira | LAWSUIT |  | recognised |
| E-106bc4900584 | La Chancillería de Valladolid confirma otra vez que Lorenzo Tajen es libre | LAWSUIT |  | recognised |
| E-d73661ae3bb2 | Rescate de esclavos en Ancona, primera remesa | TRAFFICKING | FREEDOM | paid_for |
| E-c00646773b3b | El rey confirma la sentencia que da libertad a las moriscas de Benahavís y Daidín | LAWSUIT |  | recognised |
| E-f669184863a4 | Rescate de un esclavo pagado por Francisco de Rivera | TRAFFICKING | FREEDOM | paid_for |
| E-77522fc4a8a3 | El teniente de corregidor de Salamanca declara libre a Alonso Morisco | LAWSUIT |  | recognised |
| E-4badc2e36553 | Rescate de esclavos en Ancona, segunda remesa | TRAFFICKING | FREEDOM | paid_for |
| E-1f166be3d0c6 | Elvira Hernández, morisca, pide la libertad de su hijo Alonso contra un mercader de Medina del Campo | LAWSUIT |  | recognised |
| E-075dfc4b4b5b | La Chancillería de Valladolid confirma que Alonso Morisco es libre | LAWSUIT |  | recognised |
| E-76beb237c69b | La Chancillería de Valladolid confirma que Andrés del Río es libre | LAWSUIT |  | recognised |
| E-98f3e2831db6 | Galaz de Burgos pide la libertad de Luis Hernández, morisco, contra el alcalde mayor de Burgos | LAWSUIT |  | recognised |
| E-d7cf0c1866e0 | La Chancillería de Valladolid ve a Alonso Morisco y confirma que es libre | LAWSUIT |  | recognised |
| E-a6519a6074f2 | Galaz de Burgos pide la libertad de Andrés del Río, morisco, contra dos hermanos de Sevilla | LAWSUIT |  | recognised |
| E-308c5f28231f | El teniente de corregidor de Valladolid declara libre a Luis Hernández, morisco | LAWSUIT |  | recognised |
| E-10493d0bcb80 | Galaz de Burgos pide la libertad de Inés de Ladrote, morisca, contra doña María del Castillo | LAWSUIT |  | denied |
| E-4a731f2071ed | Un alcalde de la Chancillería confirma que Luis Hernández es libre | LAWSUIT |  | recognised |
| E-fb3c16d2ac9a | El alcalde mayor de Toledo ve a Diego García, morisco, y lo declara libre | LAWSUIT |  | recognised |
| E-b798925d543d | Galaz de Burgos e Isabel de Guzmán piden la libertad de dos hermanos moriscos, Gaspar y Catalina | LAWSUIT |  | some_not |
| E-54c6a6672aaf | Miguel de Santa Ana, morisco, pide la libertad en Toledo contra un capitán de Guadalupe | LAWSUIT |  | recognised |
| E-3e51b2555d9c | El alcalde mayor de Toledo declara libre a Miguel de Santa Ana, morisco | LAWSUIT |  | recognised |
| E-73c53c8ddca9 | La Chancillería de Valladolid confirma que Miguel de Santa Ana es libre | LAWSUIT |  | recognised |
| E-173458324924 | El alcalde mayor de Ávila declara libre a Alonso de Baambre, morisco | LAWSUIT |  | recognised |
| E-4aedb8c244bd | La Chancillería de Valladolid confirma por segunda vez que Miguel de Santa Ana es libre | LAWSUIT |  | recognised |
| E-d201ce232cf0 | Un juez de Madrid declara esclava a Lucía, y libre si paga su rescate en diez días | LAWSUIT |  | on_condition |
| E-e878fe10b742 | La Chancillería de Valladolid declara libre a Gaspar, morisco, y no nombra a su hermana Catalina | LAWSUIT |  | some_not |
| E-cf54ec6349ac | Galaz de Burgos pide la libertad de Miguel García, morisco, contra un mercader de Medina de Rioseco | LAWSUIT |  | denied |
| E-cdbd88a7303f | El teniente de corregidor de Zamora declara libre a Miguel Rodríguez, morisco | LAWSUIT |  | recognised |
| E-b9120b0fb745 | Miguel Rodríguez, morisco, pide la libertad y su salario contra un regidor de Zamora | LAWSUIT |  | recognised |
| E-c4b0104afd83 | Un tío reconoce en Ávila a Alonso de Baambre, morisco, y piden su libertad contra un clérigo | LAWSUIT |  | recognised |
| E-7a0f1f5a5fcb | La Chancillería de Valladolid confirma que Miguel Rodríguez es libre | LAWSUIT |  | recognised |
| E-3da30b6c6d23 | La Chancillería de Valladolid confirma que Alonso de Baambre es libre | LAWSUIT |  | recognised |
| E-4968b3af8873 | Diego García, morisco, pide la libertad en Toledo contra su amo de Burguillos | LAWSUIT |  | recognised |
| E-58dfff434598 | La Chancillería de Valladolid confirma por segunda vez que Alonso de Baambre es libre | LAWSUIT |  | recognised |
| E-75da48e9cc2c | Rafael Hernández, morisco, pide la libertad y que le quiten las marcas de la cara | LAWSUIT |  | recognised |
| E-32bf78c8054e | La justicia de Salamanca niega la libertad a Manuel Rodríguez Moreno | LAWSUIT |  | denied |
| E-4abe29a1beb9 | La Chancillería de Valladolid declara libre a Rafael Hernández, morisco | LAWSUIT |  | recognised |
| E-e22b467d81c6 | La Chancillería confirma que Lucía, alias Antonia Martínez Morena, es esclava, y libre si paga cien ducados | LAWSUIT |  | on_condition |
| E-691ea3640150 | La Chancillería de Valladolid declara libre a Manuel Rodríguez Moreno | LAWSUIT |  | recognised |
| E-9916e7458aec | El corregidor de Valladolid declara libre a Isabel Zorrilla y condena a su dueña por herrarla | LAWSUIT |  | recognised |
| E-d2ed3b1c2c2e | La Chancillería de Valladolid confirma por segunda vez que Andrés del Río es libre | LAWSUIT |  | recognised |
| E-6af765deb073 | Galaz de Burgos pide la libertad de Isabel Zorrilla, morisca de Motril | LAWSUIT |  | recognised |
| E-0038c1d10cbd | La Chancillería de Valladolid confirma la libertad de Manuel Rodríguez Moreno | LAWSUIT |  | recognised |
| E-7e84f17c819b | Alonso cuenta que Elena murió en Lisboa, mientras él representaba en Coímbra | EVERYDAY | DEATH |  |
| E-6dba14c7c2ae | Pleito de libertad de Manuel Rodríguez Moreno | LAWSUIT |  | recognised |
| E-f548b7f96fe9 | Francisco de Toro deja a Catalina a su hija, con la condición de que no la venda | GRACE | TRAFFICKING | on_condition |
| E-6bf83c1b9bc1 | La Chancillería de Valladolid confirma que Diego García es libre | LAWSUIT |  | recognised |
| E-1fbbf56b3dd9 | La Chancillería de Valladolid confirma que Rafael Hernández es libre | LAWSUIT |  | recognised |
| E-8a10c6ada1f3 | Luis García, morisco, pide la libertad en Ávila contra Agustín Treviño, «persona poderosa» | LAWSUIT |  | recognised |
| E-937b76c6e9fb | Pleito de libertad de Inés Troncoso Morena | LAWSUIT |  | recognised |
| E-9d5e961acc1d | La Chancillería de Valladolid confirma la libertad de Isabel Zorrilla y la condena | LAWSUIT |  | recognised |
| E-fbd952a208fa | El corregidor de Ávila declara libre a Luis García, morisco | LAWSUIT |  | recognised |
| E-e51d89b4c3fd | La Chancillería confirma que Isabel Zorrilla es libre, y quita el destierro a su dueña | LAWSUIT |  | recognised |
| E-0f3b12379a5e | La Chancillería de Valladolid confirma por segunda vez que Diego García es libre | LAWSUIT |  | recognised |
| E-7a50c365746b | El teniente de corregidor de Segovia declara libre a Hernando de Alfaraz, morisco | LAWSUIT |  | recognised |
| E-20d82079f117 | La Chancillería de Valladolid confirma que Luis García es libre | LAWSUIT |  | recognised |
| E-9ec24ccfc701 | La Chancillería de Valladolid confirma por segunda vez que Luis García es libre | LAWSUIT |  | recognised |
| E-b3b3ce7b3cba | Hernando de Alfaraz, morisco, pide la libertad contra un regidor de Segovia | LAWSUIT |  | recognised |
| E-af611afec843 | La Chancillería de Valladolid declara libres a Catalina de Toro y a sus hijos | LAWSUIT |  | recognised |
| E-d63818f3879f | La Chancillería de Valladolid confirma que Hernando de Alfaraz es libre | LAWSUIT |  | recognised |
| E-b9989181b60c | La Chancillería de Valladolid confirma por segunda vez que Hernando de Alfaraz es libre | LAWSUIT |  | recognised |
| E-c941073a7eed | El alcalde mayor de Toledo declara libre a Isabel Bautista, morisca | LAWSUIT |  | recognised |
| E-b822f53e9398 | El teniente de corregidor de Valladolid declara libre a Catalina de Carvajal, morisca | LAWSUIT |  | recognised |
| E-0250f97b7421 | El alcalde de las alzadas de Toledo confirma que Isabel Bautista es libre | LAWSUIT |  | recognised |
| E-eccf63b8f544 | Catalina de Carvajal, morisca, pide la libertad contra doña Isabel de Porras | LAWSUIT |  | recognised |
| E-b2b39c597d17 | Benito Sánchez, berberisco, pide la libertad de su mujer, Isabel Bautista, morisca, en Toledo | LAWSUIT |  | recognised |
| E-f674164039a6 | La Chancillería de Valladolid confirma que Catalina de Carvajal es libre | LAWSUIT |  | recognised |
| E-f888e0560c0f | La Chancillería de Valladolid confirma la libertad de Catalina de Toro y sus hijos | LAWSUIT |  | recognised |
| E-369291ed49d2 | Pleito de libertad de Catalina de Toro | LAWSUIT |  | recognised |
| E-85e12e48224b | La Chancillería de Valladolid confirma por segunda vez que Catalina de Carvajal es libre | LAWSUIT |  | recognised |
| E-7e1626d40547 | La Chancillería de Valladolid confirma que Isabel Bautista es libre | LAWSUIT |  | recognised |
| E-710eb835eab9 | El teniente de corregidor de Valladolid declara libre a Pedro de Carmona, morisco | LAWSUIT |  | recognised |
| E-628d24f1ea77 | La Chancillería de Valladolid declara libre a Juan de Segura | LAWSUIT |  | recognised |
| E-769ffa867f75 | La Chancillería de Valladolid confirma la libertad de Juan de Segura | LAWSUIT |  | recognised |
| E-e5c4d8c203cc | La Chancillería de Valladolid confirma que Pedro de Carmona es libre | LAWSUIT |  | recognised |
| E-debf83f22dba | Pleito de libertad de Juan Segura | LAWSUIT |  | recognised |
| E-faafaa5c6b11 | El teniente de corregidor de Logroño declara libre a Cecilia Ramos, morisca | LAWSUIT |  | recognised |
| E-ea46bcf664b2 | Galaz de Burgos pide la libertad de Pedro de Carmona, morisco, contra el general Diego Flores de Valdés | LAWSUIT |  | recognised |
| E-877627c075f6 | La Chancillería de Valladolid revoca la libertad de Cecilia Ramos, morisca | LAWSUIT |  | denied |
| E-181eb9bc89c2 | Cecilia Ramos, morisca, pide la libertad en Logroño contra Catalina de Mendizábal | LAWSUIT |  | denied |
| E-4bc09c56e129 | La Chancillería de Valladolid confirma por segunda vez que Pedro de Carmona es libre | LAWSUIT |  | recognised |
| E-d441bc7bd695 | La Chancillería de Valladolid confirma que Cecilia Ramos no es libre | LAWSUIT |  | denied |
| E-298c086b8456 | El rey da la libertad a Arcí, bautizado Luis de Santo Domingo, comprado para remar por otro | GRACE | FREEDOM | given |
| E-6247627ddb09 | Un tratante loco muere sin testar en el hospital de Guatemala | RELIEF | DEATH |  |
| E-8c83898fb16b | Francisco de Córdoba muere en la cárcel de la Inquisición de Toledo | EVERYDAY | DEATH_IN_CUSTODY |  |
| E-34f0abc11608 | Lope de Nájera dispone en testamento la libertad futura de su esclava Catalina | TRAFFICKING | FREEDOM | on_condition |
| E-f4be996fc74f | El teniente de corregidor de Plasencia niega la libertad a Diego Moreno | LAWSUIT |  | denied |
| E-7c9489e35c22 | Diego Moreno pide su libertad contra el doctor Frías Carvajal | LAWSUIT |  | recognised |
| E-19a581bc1c72 | La Chancillería de Valladolid confirma que Diego Moreno es esclavo | LAWSUIT |  | denied |
| E-7a053195eb30 | La Chancillería de Valladolid declara libre a Diego Moreno, que debe pagar trescientos reales | LAWSUIT |  | recognised |
| E-d9c44b71a57e | El corregidor de Guipúzcoa declara libre a Catalina Prieta | LAWSUIT |  | recognised |
| E-e7150a768c09 | La Chancillería de Valladolid confirma la libertad de Catalina Prieta | LAWSUIT |  | recognised |
| E-11e364b32ec8 | Antonio Hurtado de Mendoza da la libertad a Juan Castelindala | TRAFFICKING | FREEDOM | given |
| E-421c4e73de34 | La Chancillería de Valladolid anula la venta y declara libre a Catalina González | LAWSUIT |  | recognised |
| E-9fe38dfe64b9 | La Chancillería confirma en revista la libertad de Catalina González | LAWSUIT |  | recognised |
| E-0d68eade8249 | María González muere en Villalbilla después de que Bolívar finja echar al demonio | EVERYDAY | DEATH |  |
| E-60b362b9c56a | Nicolás de Villa queda libre cuando muere su amo | TRAFFICKING | FREEDOM | not_said |
| E-59def7c9aeb9 | Dan la libertad a Isabel de la Cruz después de doce años con el mayordomo | GRACE | FREEDOM | given |
| E-694b822455d3 | Flora queda libre al morir su amo, y se casa con Juan de Mosquera | TRAFFICKING | FREEDOM | not_said |
| E-e3598bf77d25 | Fatuma compra su libertad al doctor Rafael Báez por dos mil reales de plata | TRAFFICKING | FREEDOM | paid_for |
| E-327507f760cd | Estefanía de Vidobro da libertad a Çara a cambio de doscientos ducados | TRAFFICKING | FREEDOM | paid_for |
| E-ff219ecbbdea | Andrés Martínez de Lauzagarreta da libertad a su esclavo Amete | TRAFFICKING | FREEDOM | given |
| E-532183552cf1 | La libertad de Hametillo de Argel lo obliga primero a servir diez años y luego dos | TRAFFICKING | FREEDOM | on_condition |
| E-a18b84d69c1a | El padre de Leonor López muere en unas salinas, y ella vuelve con su tío a Pastrana | EVERYDAY | DEATH |  |
| E-370b568f9ee6 | Muere Alonso de la Paz, e Isabel dice que lo matan tres testigos falsos | EVERYDAY | DEATH |  |
| E-5a561e889ac1 | Carta de libertad de un negro del capitán Juan López de Irigoyen | TRAFFICKING | FREEDOM | not_said |
| E-124c75c00314 | Juan de la Cruz paga el rescate de Masusa y de Mamete, según Isabel | GRACE | FREEDOM | paid_for |
| E-084383bd8011 | El juez Pedro de Vergara Alcolá da carta de libertad a su sobrino Pedro de Alcolá | TRAFFICKING | FREEDOM | given |
| E-fd889f61f87e | Ambrosio Montes muere en Mora, en casa del inquisidor Spínola | EVERYDAY | DEATH |  |
| E-315476a8aa2a | Mama y su marido trabajan doce años a jornal en Málaga y quedan libres | TRAFFICKING | FREEDOM | paid_for |
| E-bc6bf47f4ab1 | Juan da carta de libertad a ocho cristianos esclavos de su padre y se los lleva a Orán | TRAFFICKING | FREEDOM | given |
| E-9270991dba16 | El marqués dice a Pedro que será esclavo aunque sea cristiano, y que quedará libre cuando el marqués muera | GRACE | FREEDOM | on_condition |
| E-2a1fc7520392 | Juan muere en el hospital, y un secretario reconoce su cuerpo | EVERYDAY | DEATH_IN_CUSTODY |  |
| E-6f47ac4646c1 | Expediente de libertad de Felipe de Godoy, maestro de trompetas de galeras | LAWSUIT |  | recognised |
| E-6c5b8855aae9 | Muerte de Francisca Tarongí entre sus hermanos | EVERYDAY | DEATH |  |
| E-2297ffe92d1e | Gabriel Piña muere en la cárcel y lo entierran en el corral con una señal | PROSECUTION | DEATH_IN_CUSTODY |  |
| E-5becd34511b2 | Lo confiscado a la Calle ayuda a rescatar a dos cautivos en Argel | TRAFFICKING | FREEDOM | paid_for |
| E-3ce72f93f753 | Muere un esclavo de la mina que decía no ser cristiano | EVERYDAY | DEATH |  |
| E-37a91e0e6815 | Muere en Segovia un hermano de Ana Rodríguez, y cuentan que su alma se le apareció | EVERYDAY | DEATH |  |
| E-73635ab817be | Muere Doña Ana Sanz de la Barrera | EVERYDAY | DEATH |  |
| E-e5d99beb8ffb | Mueren 146 personas gitanas en un año en la alcazaba de Málaga | CATASTROPHE | DEATH_IN_CUSTODY |  |
| E-411a268fffda | El amo de Piloy en Argel no acepta el dinero de su rescate | TRAFFICKING |  | denied |
| E-59d19556df4e | Una viuda da la libertad a Guaza el día en que la bautizan | GRACE | FREEDOM | given |
| E-957bc739d0f7 | En un año mueren 10 de los 32 niños abandonados en Sanlúcar | RELIEF | DEATH_IN_CUSTODY |  |
| E-c7163d5fd559 | Casi todos los niños abandonados de Calahorra morían camino de Zaragoza | EVERYDAY | DEATH_IN_CUSTODY |  |
| E-ca05d05c2dd7 | Clara de Bustamante libera a María Lina, que vuelve a La Habana con su marido | TRAFFICKING | FREEDOM | given |
| E-42d2e388dbd4 | De 65.580 niños que entraron en la Inclusa de Madrid entre 1787 y 1843 mueren 54.847 | CATASTROPHE | DEATH_IN_CUSTODY |  |
| E-97676149969e | Manuel Kelsel consigue la libertad en Madrid con una colecta | OWN_ACTION |  | paid_for |
| E-38a7030dddde | María Teresa Ruiz consigue su libertad en Cádiz tras criar al hijo de su amo y vuelve a La Habana | TRAFFICKING | FREEDOM | given |
| E-ac5bf689732f | Una comisión de las Cortes propone acabar con la esclavitud en España, pero no en Cuba ni Puerto Rico | RULE |  | by_law |
| E-4050ab5ab4c4 | Muere preso Joaquín Rodríguez y nadie encuentra a su familia para darle su dinero | EVERYDAY | DEATH_IN_CUSTODY |  |
| E-b5b9fdbbc475 | En cuatro años entran 5.534 niños en la Inclusa de Madrid y mueren 4.881 | CATASTROPHE | DEATH_IN_CUSTODY |  |
| E-6cccf6b700aa | Un periódico niega que hayan muerto siete presos negros en Sevilla | EVERYDAY | DEATH_IN_CUSTODY |  |
| E-e0aa769fa1c6 | Siete personas mueren por comer setas en un cortijo de Alanís | CATASTROPHE | DEATH |  |
| E-ba1c5403a44e | Un sorteo da la libertad a Martín, esclavizado en Ponce | GRACE | FREEDOM | paid_for |
| E-a98494dc90a1 | El Tribunal Supremo da la razón a Valentina, esclava con una gemela libre | LAWSUIT |  | recognised |
| E-f3a4e812900d | José Eliquen reclama su libertad en Puerto Rico y el Supremo lo deja como esclavo | LAWSUIT |  | denied |
| E-bffa07ae6c2f | Los esclavos de Cuba y Puerto Rico que vengan a España quedan libres, aunque vuelvan | RULE |  | by_law |
| E-3a3c3537ea60 | Todo esclavo de Cuba o Puerto Rico es libre al pisar España | RULE |  | by_law |
| E-16097026dd1e | España declara libres a los hijos de las esclavas y a los esclavos mayores de sesenta años | RULE |  | by_law |
| E-990d5a736e8b | El Gobierno de Madrid da las gracias a los amos que liberaron a 192 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-e7c90516b9b4 | El Gobierno de Madrid da las gracias a los amos que liberaron a 9 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-ac514bf7f604 | El Gobierno de Madrid da las gracias a los amos que liberaron a 30 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-022f9c8c9d09 | El Gobierno de Madrid da las gracias a los amos que liberaron a 15 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-04c496ebbec8 | El Gobierno de Madrid da las gracias a los amos que liberaron a 24 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-3524e10163c7 | El Gobierno de Madrid da las gracias a los amos que liberaron a 54 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-f3c6ebebaa6f | El Gobierno de Madrid da las gracias a los amos que liberaron a 63 personas en Puerto Rico | GRACE | FREEDOM | given |
| E-7019f23bbf4d | Adolfo Pérez Ferrer, fugado de Cuba, consigue la libertad en Madrid | OWN_ACTION |  | recognised |
| E-e65b687c0c0a | El Gobierno declara libres a Catalina y a sus dos hijos, y a todos los que hubieran vivido en Europa | GRACE | FREEDOM | recognised |
| E-a07c9c78182a | Un gitano de Reus cae muerto camino de la feria de Verdú | CATASTROPHE | DEATH |  |
| E-23b337b3b684 | Cuatro esclavas ganan en Madrid su libertad contra la quiebra de su amo | LAWSUIT |  | recognised |
| E-ce380133fdd0 | Julia denuncia a su dueño porque no le paga y, tras cinco años de pleito, queda libre | LAWSUIT |  | recognised |
| E-0b2cdca8d272 | Isabel demuestra que ya había pagado de sobra su libertad con su trabajo | LAWSUIT |  | recognised |
| E-85e2ee6fa891 | Ricarda Rivero gana su libertad porque su dueño no prueba a tiempo que la tenía apuntada como esclava | LAWSUIT |  | recognised |
| E-4325bf89ce45 | España pone fin al patronato en Cuba y deja libres a unas 25.000 personas | RULE |  | by_law |
| E-a01daf90ef60 | Francisco el gitano, mendigo, aparece muerto en la cárcel vieja de Montblanc | CATASTROPHE | DEATH |  |
| E-f367e3f36772 | El juez de Torrelaguna llama a Laureano Jiménez, cestero gitano, por la muerte de su madre | CATASTROPHE | DEATH |  |
| E-f55cc532f3e6 | Muere el Quicu gitano, el último de una familia gitana de Montblanc | EVERYDAY | DEATH |  |
| E-34a2700c9cae | Mueren electrocutados en L’Arboç los padres de cinco gaiteros ambulantes | CATASTROPHE | DEATH |  |
| E-c0a32c4a0acc | Muere uno de los guardas de invierno y el otro guarda su cuerpo en la nieve diez días | EVERYDAY | DEATH |  |
