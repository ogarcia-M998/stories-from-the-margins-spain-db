# Una idea nueva: de baja condición

- **Hecho por:** claude-opus-5-6, 30 de diciembre de 2026. **Dos lectores**, el segundo sin ver al primero; los dos son inteligencia artificial, del mismo modelo
- **De dónde salen las palabras:** de las frases ya descompuestas de todos los lotes y de los rasgos de `portrayals`, en la versión 6.0.94. No se abrió ningún documento
- **Por qué:** muchas frases dicen que alguien nació bajo («villano», «humilde», «gente baxa», «pechero»), y no había idea para eso. Iban repartidas entre `despised`, `rustic`, `unworthy` y otras, o sin ninguna. Lo hizo ver *La lavandera de Nápoles*: a una lavandera hecha duquesa le echan en cara el nacimiento

**No pone a nadie en ningún grupo.** La idea es nuestra, y las palabras son del texto. No dice que alguien fuera de baja condición: dice que alguien habla de ello.

## Lo que hay

- **458 frases y rasgos releídos,** sacados de unos 1.900 con palabras de rango o de desprecio. La criba la hicieron otros dos lectores, y bastaba con que uno guardara la frase.
- **152 llevan ahora `low_born`:** 132 afirmaciones y 20 rasgos.
- **135 conservan las ideas que tenían** y ganan esta. **17 cambian una idea por esta,** porque los dos lectores vieron que las palabras no decían otra cosa. El valor de antes queda en `corrections`. Otros 10 rasgos de `portrayals` con las mismas palabras cambian con ellas.

## Cómo se decidió

- **Es `low_born`** si las palabras mismas nombran el rango bajo en que alguien nació, sea reproche, dato o disculpa.
- **No lo es** un acto o un carácter («hizo una villanía»), la mancha de descender de judíos, musulmanes o personas negras, no tener dinero, decir solo «no es hidalgo», ni «humilde» como virtud o cortesía.
- **Un aldeano o un labrador** solo la lleva si se habla de rango. «Villano» en Cervantes y Alemán se tomó por palabra de rango, y en alguna frase puede ser solo «aldeano».
- **Lo que se niega dándolo por hecho** lleva `against`: «Nunca en humildes sugetos … haze su assiento virtudes grandes» no niega que sean humildes.
- **Las frases que unen dos afirmaciones** (una razón, un contraste) no llevan ideas. Son 27, y la idea está en la afirmación que unen, salvo en 1: «gente comun», de *Persiles*, que solo está en un contraste.

## Cuánto coinciden los dos lectores

- **En 445 de 458.** En las otras 13 no se ha tocado nada. Están en la última tabla.
- Los dos dudaron en más de cien. Las dudas más repetidas: el rango desigual sin palabra para «bajo» («desigual», «no en calidad»), «villano» gritado como insulto, y «vil» o «canalla», que pueden ser rango o desprecio.

## Las 17 que cambian de idea

| Dónde | Palabras | Antes |
| --- | --- | --- |
| [dichos-pleitos-01](../dichos-pleitos-01/report.md) | «por ser de oreja baja» | `despised` |
| [dichos-pleitos-01](../dichos-pleitos-01/report.md) | «porq era de baxa esffera» | `despised` |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «los dos son de villano» | `rustic` |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «Miéntras olvidada yo, / En la nada de mi orígen / Viviré con mi dolor» | `unworthy` |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «por ser baxos en calidad» | `despised` |
| [literatura-guzman-02](../literatura-guzman-02/report.md) | «El mal nacido, y por tal conocido, quiere con hinchazon y soberuia ganar nombre de poderoso» | `despised` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «muger humilde haveis sido» | `despised` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «si mi baxeza» | `despised` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «Yo soi humilde, es verdad» | `despised` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «[qu]e de una muger humilde» | `unworthy` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «De humilde os subí» | `despised` |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «de infelíz, y baxa suerte» | `despised` |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «El amor junta los cetros con los cayados, la grandeza con la baxeza» | `unworthy` |
| [literatura-peste-de-milan-01](../literatura-peste-de-milan-01/report.md) | «Aunque Villano naci» | `rustic` |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «mi baxeza» | `unworthy` |
| [literatura-saludadores-feijoo-01](../literatura-saludadores-feijoo-01/report.md) | «residir ésta siempre en gente baxa» | `despised` |
| `PO-f04c0eb34b8e` | «humilde persona» | `despised` |

## Las 135 que ganan la idea

| Dónde | Palabras |
| --- | --- |
| [dichos-impresos-01](../dichos-impresos-01/report.md) | «siendo plebeyo, en la de diez años de Galeras» |
| [dichos-impresos-01](../dichos-impresos-01/report.md) | «éstos luchan por no ser menos que los plebeyos» |
| [dichos-interrogatorios-01](../dichos-interrogatorios-01/report.md) | «no solo soy villano» |
| [dichos-pleitos-02](../dichos-pleitos-02/report.md) | «de buena sangre Cristia no biejo limpio sin Raza ni mezcla de Judios moros Agotes ni Villanos» |
| [dichos-pleitos-02](../dichos-pleitos-02/report.md) | «personas baxas a quien no se devia creer» |
| [dichos-pleitos-03](../dichos-pleitos-03/report.md) | «toda es gente baxa y inutil» |
| [dichos-pleitos-04](../dichos-pleitos-04/report.md) | «quel esclavo querria ser libre y el labrador y dalgo y el y dalgo caballero» |
| [dichos-pleitos-06](../dichos-pleitos-06/report.md) | «en duda se presumiera no lo ser sino hombres llanos pecheros» |
| [dichos-pleitos-07](../dichos-pleitos-07/report.md) | «paraq(ue) tantos Imagenes q(ue) somos aqui villanos» |
| [dichos-prensa-01](../dichos-prensa-01/report.md) | «siendo notable contingente de concurso y limosnas el de las humildes tribus» |
| [dichos-registros-13](../dichos-registros-13/report.md) | «fazen repartimientos sobre los dichos vaqueros, labradores e gente llana» |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «muger fea, y necia, y mal nacida» |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «me querian casar contra mi voluntad con muger fea, y necia, y mal nacida, por el mucho dote» |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «por no ser de calidad» |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «vn Cauallero tan principal se pareciesse vn picaro tan baxo, como aquel» |
| [literatura-buscon-01](../literatura-buscon-01/report.md) | «mal nacidos» |
| [literatura-cortes-de-la-muerte-01](../literatura-cortes-de-la-muerte-01/report.md) | «Gentes de baja manera» |
| [literatura-cortes-de-la-muerte-01](../literatura-cortes-de-la-muerte-01/report.md) | «un falso, mentiroso, / Y que al fin era un guayoso / Y de bajo nascimiento» |
| [literatura-cortes-de-la-muerte-01](../literatura-cortes-de-la-muerte-01/report.md) | «Limpiay, judeo villan» |
| [literatura-el-bandolero-01](../literatura-el-bandolero-01/report.md) | «Villano!» |
| [literatura-el-bandolero-01](../literatura-el-bandolero-01/report.md) | «por ser tu madre plebeya» |
| [literatura-el-brasil-restituido-01](../literatura-el-brasil-restituido-01/report.md) | «Si fueras mejor nacida» |
| [literatura-el-brasil-restituido-01](../literatura-el-brasil-restituido-01/report.md) | «No soy de linaje obscuro» |
| [literatura-el-principe-tonto-01](../literatura-el-principe-tonto-01/report.md) | «de los Plebeyos la burla» |
| [literatura-el-principe-tonto-01](../literatura-el-principe-tonto-01/report.md) | «no sabe ni aun aquello / que un rudo villano sabe» |
| [literatura-el-principe-tonto-01](../literatura-el-principe-tonto-01/report.md) | «un rudo villano» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «Jamas se mezcló con sangre / De otra menor calidad» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «triunfarás / De tu oscura condicion» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «humilde es mi condicion» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «Pobre y oscuro mi nombre» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «sus nombres infaman / Nobleza y plebe á una» |
| [literatura-encubierto-01](../literatura-encubierto-01/report.md) | «Vuestro plebeyo orígen no desmiente» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «auer nacido de humildes padres labradores» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «sino conocieramos auer nacido de humildes padres labradores, que con el fueron cautiuos en vna pobre alqueria, creyeramos, por cierto, descendir de alguna noble sangre, y generosa casa» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «La gente villana siempre tiene a la noble (por propriedad oculta) vn odio natural» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «Que cosa fea y torpe, solo de semejantes villanos vsada como propria» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «Libreos Dios de villanos, que son tiessos como encinas» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «tocaua en comun a todos, desde la Tyara, hasta la corona, desde el mas poderoso Principe, hasta la vileza de mi abatimiento» |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «No entiendas que por ser baxos en calidad, han de alexarse mas los suyos de la verdad, o ser menos ciertos, engañas te de veras» |
| [literatura-haz-de-lena-01](../literatura-haz-de-lena-01/report.md) | «¿Y la plebe envilecida / goza en esto?» |
| [literatura-haz-de-lena-01](../literatura-haz-de-lena-01/report.md) | «este mal nacido» |
| [literatura-haz-de-lena-01](../literatura-haz-de-lena-01/report.md) | «tu origen oscuro» |
| [literatura-haz-de-lena-01](../literatura-haz-de-lena-01/report.md) | «mas ¿quién la distancia vence / que hay de tu origen oscuro / al sucesor de cien reyes?» |
| [literatura-inclusero-01](../literatura-inclusero-01/report.md) | «el no tener cuna / es imborrable baldón» |
| [literatura-jaime-el-barbudo-01](../literatura-jaime-el-barbudo-01/report.md) | «nuestro modesto linaje» |
| [literatura-jaime-el-barbudo-01](../literatura-jaime-el-barbudo-01/report.md) | «porque siempre de villanos / ha triunfado la nobleza» |
| [literatura-jaime-el-barbudo-01](../literatura-jaime-el-barbudo-01/report.md) | «Hijo nací de un pechero» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «hablando desde el Abysmo / de la baxeza» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «que es muger, y en fin, villana» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «[n]o está decente el Gobierno, / [qu]e de una muger humilde / [s]e reduce à los preceptos» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «toda mi humildad» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «De humilde os subí à Reynar» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «soi una humilde Muger» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «Quisiste, que se concierte / mi baxeza con tu Estado» |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «yo fuí una humilde muger» |
| [literatura-lazarillo-01](../literatura-lazarillo-01/report.md) | «quanta virtud sea saber los hombres subir siendo baxos» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «Desmengua y apoca el respeto que se deue al principe, el verle coxear en la sangre» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «no basta dezir que la grandeza de rey es en si tan poderosa, que yguala consigo misma la baxeza de la muger que escogiere» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «mas que las no conocidas y de baxa estirpe» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «los que nacen de padres humildes, si no los ayuda demasiadamente el cielo, ellos por si solos pocas vezes se leuantan adonde sean señalados con el dedo» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «es bien que tema vn hombre baxo y humilde que se atreue a dezir a vna muger principal» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «que se retire vn plebeyo, que se recoja vn pobre, ni me admira, ni me suspende» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «Nunca en humildes sugetos, o pocas vezes, haze su assiento virtudes grandes» |
| [literatura-persiles-01](../literatura-persiles-01/report.md) | «adoro Auristela, ora sea de linage del cielo, ora de los infimos de la tierra» |
| [literatura-peste-de-milan-01](../literatura-peste-de-milan-01/report.md) | «Vn Villano agradecido» |
| [literatura-peste-de-milan-01](../literatura-peste-de-milan-01/report.md) | «Solo pagan los Villanos» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «ruyn villano» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «vn villano, que despues supe que era amo suyo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «del mal que el mal villano entõces me hizo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «el pobre villano se determinò de salirse cõ el, y seruirle de escudero» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «gente soez, y de baxa ralea» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «vos los aureys visto, como villano ruyn» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «como villano ruyn» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «Otros tuuieron principio de gente baxa» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «el hazer bien a villanos, es echar agua en la mar» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «aunque çafio, y villano» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «no deuia de ser de infima calidad» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «este que es villano como yo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «vn hombre tan soez, tan baxo, y tan idiota, como fulano» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «humildes en linage» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «no son tan baxos que puedan afrentarse de su estado» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «ni tan altos, que a mi me quiten la imaginacion que tengo, de que de su humildad viene mi desgracia» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «Ellos en fin son labradores, gẽte llana» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «ni tiene, ni deue tener imperio, la nobleza de tu sangre, para deshõrar, y tener en poco, la humildad de la mia» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «en tanto me estimo yo villana, y labradora, como tu señor, y cauallero» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «yo villana, y labradora» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «el enojo que su padre auia de recebir, de verle casado con vna villana, vassalla suya» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «vna villana, vassalla suya» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «siendo subjeto tan baxo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «miẽte como vn hideputa, y mal nacido» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «villano ruyn» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «os veys leuãtado del poluo de la tierra, a ser señor de titulo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «no ay villano que guarde palabra que tiene, si el vee que no le està bien guardalla» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «queria yr a buscar al villano, y castigalle de tan mal termino» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «a despecho, y pesar de quantos villanos huuiesse en el mundo» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «Yo soy aquella labradora humilde» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «gente soez, y mal nacida» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «O vellaco villano» |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «lo que detuuo al villano no, fueron las vozes de Sancho, sino el ver que don Quixote no bullia pie, ni mano» |
| [literatura-quinquilleros-01](../literatura-quinquilleros-01/report.md) | «la distancia que separa al médico... de la hija del humilde quinquillero» |
| [literatura-quinquilleros-01](../literatura-quinquilleros-01/report.md) | «humilde quinquillero» |
| [literatura-quinquilleros-01](../literatura-quinquilleros-01/report.md) | «No es un nacimiento que se deba desear» |
| [literatura-retablo-maravillas-01](../literatura-retablo-maravillas-01/report.md) | «los villanos» |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «tu mal nacido desseo, / que en mi baxeza te culpa» |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «tu humilde nacimiento» |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «bien procuras / que tu humilde nacimiento / en ti cobre nueuo assiento» |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «la baxeza les di de mi linage» |
| [literatura-rufian-dichoso-01](../literatura-rufian-dichoso-01/report.md) | «la baxeza les di de mi linage» |
| [literatura-salto-del-pasiego-01](../literatura-salto-del-pasiego-01/report.md) | «erais pobre y plebeya» |
| [literatura-salto-del-pasiego-01](../literatura-salto-del-pasiego-01/report.md) | «en cuna humilde nació» |
| [literatura-sem-tob-proverbios-01](../literatura-sem-tob-proverbios-01/report.md) | «Llano y rrasable / A los baxos mostrarse» |
| [literatura-sem-tob-proverbios-01](../literatura-sem-tob-proverbios-01/report.md) | «Otrosy grande sinplesa / A los baxos caydos» |
| [literatura-sem-tob-proverbios-01](../literatura-sem-tob-proverbios-01/report.md) | «Su reues el villano» |
| [literatura-sem-tob-proverbios-01](../literatura-sem-tob-proverbios-01/report.md) | «Fidalgo que menester / Ha al honbre villano» |
| [literatura-sem-tob-proverbios-01](../literatura-sem-tob-proverbios-01/report.md) | «El villano su algo / Y afan en los costados» |
| [literatura-viaje-de-turquia-01](../literatura-viaje-de-turquia-01/report.md) | «vn plebeyo en viernes, que esté malo, que se purgue, no comera dos tragos de caldo de abe, ni vn huebo» |
| `E-07ded90240de` | «siendo las partes contrarias forasteros e no naturales de la dicha probinzia justamente su parte obiera podido pedir en la dicha junta general calificara su persona e probara la dicha su hidalguia y e» |
| `PO-0e4c6f887d4b` | «cosa tan baja» |
| `PO-19690aaae9a0` | «gente baja» |
| `PO-3a4b6aa80700` | «mujer baja» |
| `PO-4e2b9ee02117` | «humildes sugetos» |
| `PO-4fa146176728` | «tu bajeza» |
| `PO-565d5e172775` | «humilde» |
| `PO-60666e42176c` | «tan inferior que me corro» |
| `PO-63946d7a3eef` | «Humilde» |
| `PO-65546fecfe47` | «humilde» |
| `PO-7d546fda6213` | «prendas baxas» |
| `PO-7fa2d4661023` | «baxeza» |
| `PO-81dff522ffc0` | «baxa esfera» |
| `PO-8ccf326de790` | «Villanchon redondo» |
| `PO-9eeeae5b7147` | «humilde» |
| `PO-aae0a2d7c409` | «alano mal nacido» |
| `PO-b245f1e02259` | «essa baxeza» |
| `PO-e1c50a272b7f` | «gente vil, humilde, y baxa» |
| `PO-f772590188e9` | «hombre baxo» |

## Las 15 que se quedan como estaban

| Dónde | Palabras | Lector 1 | Lector 2 |
| --- | --- | --- | --- |
| [dichos-ordenes-02](../dichos-ordenes-02/report.md) | «syendo ellos labradores / e gente llana» | sí | no |
| [dichos-pleitos-07](../dichos-pleitos-07/report.md) | «no siendo igual a su calidad» | no | sí |
| [literatura-el-brasil-restituido-01](../literatura-el-brasil-restituido-01/report.md) | «¿no fuera cosa vil / Ser á Dios tan desleal / Después de ser desigual?» | no | sí |
| [literatura-el-brasil-restituido-01](../literatura-el-brasil-restituido-01/report.md) | «ser desigual» | no | sí |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «aunque no en calidad» | no | sí |
| [literatura-guzman-01](../literatura-guzman-01/report.md) | «ygual con todos en sustancia, aunque no en calidad» | no | sí |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «Calla, villano» | no | sí |
| [literatura-la-nodriza-01](../literatura-la-nodriza-01/report.md) | «otras á la plebe de las Nodrizas trashumantes» | sí | no |
| [literatura-la-nodriza-01](../literatura-la-nodriza-01/report.md) | «su rústica estraccion» | no | sí |
| [literatura-la-nodriza-01](../literatura-la-nodriza-01/report.md) | «dengues, apetitos y delicadezas que contrastan de notable manera con su rústica estraccion y su insolente obesidad» | no | sí |
| [literatura-los-luteranos-01](../literatura-los-luteranos-01/report.md) | «pueblo soéz y villano» | sí | no |
| [literatura-quijote-primera-01](../literatura-quijote-primera-01/report.md) | «no le deuia exercer, sino gente muy bien nacida» | no | sí |
| `PO-67df8f719f36` | «gente abatida, y esclava» | sí | no |
| [dichos-pleitos-05](../dichos-pleitos-05/report.md) | «no se pone a dichos Baqueros la palabra de pecheros y sí solo la de Baqueros» | sí | sí |
| [literatura-la-lavandera-de-napoles-01](../literatura-la-lavandera-de-napoles-01/report.md) | «no embarace V. A. todo su poder en toda mi humildad» | sí | sí |

De las dos últimas, los lectores no coinciden en cómo leer la negación de «pecheros»; y la orden «no embarace V. A. todo su poder en toda mi humildad» solo da por hecha la humildad, que ya está en otra afirmación con las mismas palabras.
