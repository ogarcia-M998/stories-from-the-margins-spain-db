# Quién habla y si habla bien o mal: 1023 frases de papeles antiguos y tres procesos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de textos ya descompuestos en otros lotes. No se abrió ningún documento nuevo
- **Por qué ahora:** las frases de los papeles antiguos no estaban bajo ningún grupo, y por eso ninguna lista decía que les faltara la voz o el juicio. [frases-colocadas-01](../frases-colocadas-01/report.md) las colocó
- **Las reglas** son las de [quien-habla-20](../quien-habla-20/report.md)

## Lo que hay

- **696 voces** con su nombre en las dos lenguas, de qué lado están, su sexo, su rango y su modo de vida. 333 quedan unidas a la persona que ya tiene ficha, porque el texto descompuesto ya la nombraba.
- **1497 frases juzgadas:** 1023 de papeles antiguos y 474 de los procesos de [Filiberto Borges](../toledo-filiberto-borges-saboyano-torrejon-1636-01/report.md) (154), [Juan de la Cruz](../toledo-juan-de-la-cruz-berberisco-mascaraque-1666-01/report.md) (82), [Pedro Juan](../toledo-pedro-juan-esclavo-madrid-1665-01/report.md) (238).
- **15 lados** para un grupo distinto del de quien habla, o que sí es el suyo.

## Cuánto coinciden las dos lecturas

Las dos son de inteligencia artificial, cada una sin ver la otra. Del mismo modelo se espera que coincida más de lo que coincidirían dos personas.

| Qué | Igual | De |
| --- | --- | --- |
| Poder, papeles antiguos | 996 | 1023 |
| Bien o mal, papeles antiguos | 977 | 1023 |
| Poder, Toledo | 468 | 474 |
| Bien o mal, Toledo | 450 | 474 |
| Sexo, de las voces | 691 | 695 |
| Rango, de las voces | 669 | 695 |
| Modo de vida, de las voces | 671 | 695 |
| De qué lado, de las voces | 686 | 695 |
| Año, de las voces | 658 | 695 |

## Lo que queda

- **Papeles antiguos, desde dónde hablan:** `asks_power` 338, `self` 264, `decides` 217, `beside` 80, `owner` 68, `tells` 55, `not_stated` 1.
- **Papeles antiguos, bien o mal:** `good` 440, `bad` 305, `neither` 277, `mixed` 1.
- **Toledo, desde dónde hablan:** `asks_power` 175, `self` 167, `beside` 52, `decides` 31, `tells` 27, `owner` 22.
- **Toledo, bien o mal:** `neither` 237, `bad` 129, `good` 108.
- **De qué lado están las voces:** `other` 439, `own` 214, `for_them` 36, `unclear` 6.

## Reglas que se fijaron al comparar

- **Querer ser cristiano, dicho ante el juez** por alguien acusado de no serlo, es `good`: lo dice en su favor. Contado por un testigo sin alabanza es `neither`.
- **El sacrilegio que el testigo atribuye en seguida al delirio** es `neither`.
- **La pobreza o la enfermedad como motivo de un favor o de un perdón** es `good`. Sola, es `neither`.
- **Irse a vivir libremente como judío**, contado como plan, es `neither`: el papel no dice si es orgullo o confesión.
- **Quien habla de sus padres o de sus hijos** es `beside`.

## Con qué cuidado hay que leerlo

- **241 voces no llevan año.** Las dos lecturas no lo vieron en el texto, o no coincidían. No se ha puesto el de una ejecutoria a palabras que pueden ser anteriores.
- **Las palabras de quien está preso pasan por el secretario.** Lo que alguien pide de sí mismo es lo que le conviene.
- **La sentencia y la publicación de testigos repiten** lo que ya se dijo. Al contar, es la misma queja dos veces.
- La voz de los inquisidores Yañes y Vaguer, en el proceso de Juan de Herrera, la escribió un solo lector.

## Los lados

| Quién habla | Sobre | Lado | Por qué |
| --- | --- | --- | --- |
| Catalina Tarongí | `LEG.ENSLAVED` | other | She speaks of the enslaved woman whom she owns |
| Antonio Curtade, second declaration, in prison | `REL.JEW` | other | French hardware sellers, who speak of a man called a Jew |
| the brothers Morel | `REL.JEW` | other | French hardware sellers, who speak of a man called a Jew |
| Catalina González, maid | `OCC.HOSPITAL_KEEPER` | other | The maid accuses the keeper of the hospital |
| Catalina Romana, keeper of the hospital | `OCC.SERVANT` | other | The keeper of the hospital speaks of the maid |
| Josefa la Blanca, as advice | `OCC.HEALER` | other | She warns against a healer, and is not one here |
| Graciosa de Echeverría, fifty-two, Gitana who begs from door to door | `OCC.HEALER` | other | She tells of another woman who passed for a healer |
| José Zamorano, as Francisca Obies heard at her table | `MOV.BEGGAR` | other | He tells of a friend who pretended to be lame |
| Rafael Agustín Pomar | `HEA.SIMPLE` | other | He tells of the brother of another man |
| Isabel Pomar, from her cell | `LEG.ENSLAVED` | other | She denies what the enslaved Jaime tells |
| Isabel Pomar, from her cell | `ORI.OTHER` | other | She denies what the enslaved Jaime tells |
| Guillermo de Amberes | `POV.POOR` | other | A witness who tells of the poverty of another man |
| Juan de Vos | `POV.POOR` | other | A witness who tells of the poverty of another man |
| Guillermo de Amberes | `MOV.BEGGAR` | other | A witness who tells that another man begged |
| Catalina Sánchez | `DIS.COMUNERO` | own | She asks for herself, as the widow of one of them |

## Las 103 frases en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| juan de la cruz is charged with sorcery | «Hechiceria» | Poder | decides | tells | decides | It is written by the court that holds or tries the person |
| juan de la cruz is poor | «por pobre ha ga se cure en el» | Bien o mal | neither | good | good | The need or the illness is the ground on which something is asked or granted |
| juan de la cruz is ill | «abiendo buelto a recaer» | Poder | tells | asks_power | asks_power | It is a report to the court that decides about the person |
| the prisoners of the Hermandad is thieves | «estan alli por ladrones» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| juan de la cruz is ill | «Una grabe y prolixa enfermedad» | Poder | tells | asks_power | asks_power | It is a report to the court that decides about the person |
| juan de la cruz will be buried where the poor of the hospital are buried | «donde se sepultan los pobres» | Poder | tells | beside | tells | The speaker only tells or copies it, and has no power over them here |
| pedro juan is out of his mind | «estaba loco quan do le bautiçaron» | Bien o mal | neither | good | good | It is said to excuse or clear the person of the charge |
| pedro juan threw the crucifix and the image on the ground | «algunas beces en el suelo» | Bien o mal | bad | neither | neither | The witness tells the deed, and lays it at once on the illness |
| pedro juan has good wits | «por su discurso que le tiene bueno» | Bien o mal | neither | good | good | The words praise a quality or a standing |
| pedro juan spits at and pushes away the crucifix | «le apartaba Con la mano y le escupia sin quererle a adorar» | Bien o mal | bad | neither | neither | The witness tells the deed, and lays it at once on the illness |
| pedro juan adores and kisses the crucifix | «adoro y beso el dho amete muchas beces» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan is content to be a christian | «estaba muy contento el dho Pedro de ser christiano» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan seems hardly able to understand | «Poco Capaz que esta» | Poder | decides | tells | decides | It is written by the court that holds or tries the person |
| pedro juan resolved to be a christian, for what Antonio said | «Propuso este en si el ser christiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan longs for baptism | «desea estarlo» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan wants to be a christian | «este le respondio que queria ser christiano y baptizarse» | Bien o mal | neither | good | neither | A bare answer, with nothing said for or against |
| pedro juan wants to be a christian now | «es verdad que a dho que quiere aora ser» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan wants to be a christian now | «aora quiere ser christiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan wants to live and die as a christian | «viuir y morir como christiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan adores and kisses the crucifix | «abra çando y besando muchas beces a vn santo christo» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan leans to the faith | «se inclino a nuestra santa fee Catholica» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan has good wits | «por su discurso que le tiene bueno» | Bien o mal | neither | good | good | The words praise a quality or a standing |
| pedro juan kissed and adored the crucifix alone, for a quarter of an hour | «le besaba Y adoraba por espacio de vn quarto de ora» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan thanked the marqués with laughter, for making him a christian | «dandole las gra cias con mucho contento y Risa» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan spits at and pushes away the crucifix | «Y le escupia sin quererle adorar» | Bien o mal | neither | bad | neither | The witness tells the deed, and lays it at once on the illness |
| pedro juan is content to be a christian | «mui contento este Reo de ser chrispiano» | Bien o mal | neither | good | neither | A deed or a feeling told by a witness, with no word of praise |
| pedro juan wants to be a christian since then | «desde entonces tuuo voluntad de ser chris tiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan was ill in bed in April | «en este tiempo estaua este enfermo en la cama» | Bien o mal | good | neither | good | It is said to excuse or clear the person of the charge |
| pedro juan wants to turn christian since June 1665 | «voluntad fija de bolberse xpiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| pedro juan wants to be a christian now | «dice q(ue) quiere ser christiano» | Bien o mal | neither | good | good | Said before the judge, the wish to be Christian counts in their favour |
| Isabel is from a place that rebelled, whose women were declared captives | «es de lugar rrebelado contra la magestad rreal de las declaradas por cautivas» | Bien o mal | neither | bad | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| the people of Coclé live free and protected with those of Penonomé | «alli serian libres e anparados» | Bien o mal | neither | good | good | It promises, gives or claims something for them, or blames those who wrong them |
| Bárbara Pérez is beside herself with grief and sick at heart | «no estava en si de la pena con que se halla y mal de coraçon» | Bien o mal | neither | good | good | It is said to excuse or clear the person of the charge |
| Bárbara Pérez has an illness of the heart | «mal de coraçon que tiene» | Bien o mal | neither | good | neither | A bare fact, plan or feeling, with no word that praises or blames |
| the "caribes" wanted to sail to Castile, and a storm sank them | «se tiene por noticia que viendose tan vitoriosos quisieron yr en demanda de Castilla» | Bien o mal | neither | bad | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| the matter of the converts has an owner | «por no tener dueño este negocio» | Poder | decides | asks_power | decides | The speaker governs or commands them |
| Rafael Valls tried to flee in an English ship to keep his law freely | «intentó hazer fuga con un nabio Ingles» | Poder | tells | decides | decides | The speaker governs or commands them |
| the brotherhood's rule has brought to the town scandals | «a cabsa desto en la d(ic)ha villa a avido algunos escandalos e ynconvenientes» | Bien o mal | good | neither | good | It promises, gives or claims something for them, or blames those who wrong them |
| Gaspar and Catalina were made captive, small children of four and three, in the war of Granada | «niños pequeños de hedad el dicho gaspar de quatro años y la dicha catalina de hedad de tres años» | Bien o mal | good | neither | good | It promises, gives or claims something for them, or blames those who wrong them |
| the natives of the province began to rise | «se Entendio que se Enpeçavan a alçar» | Poder | beside | asks_power | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the three young men are vagrants | «para aberiguaçion. de que tres moços. que estan presos. son bagamundos» | Bien o mal | bad | neither | bad | The words blame or suspect them |
| Francisco Santiago Pérez and Ildefonso Casín belong to the band of the Empecinado | «individuos de la Quadrilla del Empecinado» | Bien o mal | bad | neither | bad | The words blame or suspect them |
| the former women's prison of Alcalá de Henares is called Reformatory of Vagrants and Wrongdoers | «con la denominación de Reformatorio de Vagos y Maleantes» | Bien o mal | bad | neither | bad | The words blame or suspect them |
| María de la Cruz killed by violence Teresa Dosuna | «la muerte violenta dada a Teresa Dosuna» | Poder | tells | decides | tells | The speaker only tells or copies it, and has no power over them here |
| Serafina Larregui is strongly suspected of the death of her husband Francisco Pérez Carrión | «vehementes sospechas y Presuncion» | Poder | tells | decides | tells | The speaker only tells or copies it, and has no power over them here |
| María Josefa de Hormachea killed by violence her father Juan | «la muerte violenta dada a su Padre Juan» | Poder | tells | decides | tells | The speaker only tells or copies it, and has no power over them here |
| the people of the Bracamoros are very warlike | «porque hera gente muy belicosa y de gue rra» | Bien o mal | neither | bad | neither | A bare fact, plan or feeling, with no word that praises or blames |
| the return of Pereta was at the mother's urging refused | «ad suasionem dicte Magdalene non modo fuit ipsi denegata sed eciam Impedita» | Poder | asks_power | owner | asks_power | He speaks of the mother, whom he does not own |
| Fernando Melo was very rich, and lent them money | «era mui rico, i les presta[ba] a ellos Dinero» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| the natives have fled from those villages | «los d(ic)hos naturales se an huydo y ausentado» | Bien o mal | neither | good | good | It promises, gives or claims something for them, or blames those who wrong them |
| Catalina has fainting fits and falling sickness, and one hand and arm burnt from falling in the fire | «tenia enfermedad de desmayos y gota coral» | Bien o mal | neither | bad | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| Juan Canario is the son of a Christian man and a Christian woman | «seyendo fijo de cristiano e de cristiana» | Bien o mal | neither | good | good | It promises, gives or claims something for them, or blames those who wrong them |
| the public's fear of leprosy is justified | «los justos recelos de la opinión pública» | Bien o mal | neither | bad | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| Manuel Cerdá has a bad name in his town and disobeys | «era de mala fama en d(ic)ho lugar de Agres» | Poder | asks_power | decides | asks_power | It is a report to the court that decides about the person |
| Francisco Martín became for the Indians a master of healers | «los yndios le tenyan por maestre» | Bien o mal | neither | good | good | The words praise a quality or a standing |
| the Indians flee from the Christians | «los dhos yndios huyan del dho gouernador» | Poder | beside | asks_power | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the Indians flee from the Christians | «los dhos yndios huyan del dho gouernador» | Bien o mal | neither | good | good | It promises, gives or claims something for them, or blames those who wrong them |
| the Indians are gentle people | «por ser como son gente domestica» | Poder | beside | asks_power | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the people of the junk were seized, shared out as slaves and treated badly by the king of Champa | «los rrepartio como esclavos y le hiço muchos malos trata mientos» | Poder | tells | asks_power | tells | The speaker only tells or copies it, and has no power over them here |
| Jaime Cortés is a good Christian | «porque era buen Christiano» | Bien o mal | neither | good | good | The words praise a quality or a standing |
| Rafael Agustín Pomar had only pretended, and wants to be a Catholic | «dixo que queria ser catholico Christiano, havia sido ficto y simulado» | Bien o mal | bad | neither | bad | The words blame or suspect them |
| the daughter of Juan del Campo has the same gift as he | «mi hija q tiene la misma gr.a» | Poder | beside | decides | beside | A father, a son or a daughter speaks of the family, and not of themselves |
| Caterina is poor | «Caterine pauperis uxoris» | Bien o mal | neither | good | neither | A bare fact, plan or feeling, with no word that praises or blames |
| José Diéguez hid from his confessors these sins, deceived by the Devil | «ha ocultado à sus confessores estos pecados engañado del Demonio» | Bien o mal | bad | neither | neither | He owns to his sins, and lays them on the Devil: neither side prevails |
| the house drives out idleness and begging | «desterrando la ociosidad y mendiguez» | Bien o mal | bad | neither | bad | The words blame or suspect them |
| Juan Blanco served as a ship's boy in the fleet of Loaísa | «serbia de gromete en la nao en que este t(estig)o yva» | Poder | beside | asks_power | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the commission plans a model house to cure the mad | «un establecimiento-modelo para la curacion de dementes» | Bien o mal | good | neither | good | It promises, gives or claims something for them, or blames those who wrong them |
| Diego was near being hanged | «estubo a riesgo de perder la vida porque le querian ahorcar» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Lope Joha's father turned to the Catholic faith before Granada was won | «conbertido a n(uest)ra santa fee catholica antes que la d(ic)ha ciudad se ganase» | Poder | self | beside | beside | A father, a son or a daughter speaks of the family, and not of themselves |
| Raxamora and Silonga were very afraid | «tuvieron mucho miedo» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the Indians killed the soldiers and destroyed the fort | «los mataron todos los yndios y destruyeron el fuerte» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| Domingo de León is needed in Florida to speak with the Indians | «por ser menesteroso en ellas» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Juana Gómez Pandilla is in need and misery | «estrechada de su necesidad y miseria» | Bien o mal | good | neither | good | The need or the illness is the ground on which something is asked or granted |
| Juan de Orán is a slave | «siendo esclavo, avia hecho hacer» | Bien o mal | bad | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Fernando de Rosales, the brother, is poor and wretched | «eius frater pauper et miserabilis persona» | Bien o mal | good | neither | good | The need or the illness is the ground on which something is asked or granted |
| José Jiménez kills whoever comes to arrest him, friar, priest or justice | «el que me venga a prehender sea frayle Clerigo, ò la Justicia no comera mas pan» | Bien o mal | neither | good | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Pedro García is ruptured, and useless for the oar | «sois ynutil y de ningun prouecho por ser que brado» | Bien o mal | good | neither | good | The need or the illness is the ground on which something is asked or granted |
| Juan Callejo is ill and has a wife and four children | «sois enfermo y de edad de cinquenta años con familia de muger y quatro hijos» | Bien o mal | good | neither | good | The need or the illness is the ground on which something is asked or granted |
| the "cacique" Cavallo is a friend of the Christians, and understands Castilian | «es vn indio llamado cauallo amigo de xp(ist)ianos y entiende la le(n)gua castellana» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the "cacique" Querequerepe is a friend of the Christians although he eats human flesh | «el qual avnque come carne humana es amigo de xp(ist)ianos» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the "cacique" Querequerepe is a friend of the Christians although he eats human flesh | «el qual avnque come carne humana es amigo de xp(ist)ianos» | Bien o mal | mixed | good | good | The words praise a quality or a standing |
| the "cacique" Guaiqueriva is rich and has many "indios" | «el qual es rico y tiene muchos indios» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| twenty-five soldiers ran away by night from the camp | «se huyero(n) veinte y cinco soldados» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| the parents and grandparents of Juana are Old Christians | «son. Cristianos Viexos» | Poder | self | beside | beside | A father, a son or a daughter speaks of the family, and not of themselves |
| Teresa Cortés and her sons live freely as Jews in a land of freedom | «tierra de livertad donde pudiesen Vivir libre- mente como Judios» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| what the "saludador" offers is useful to the valley | «se sigue vtilidad a este d.ho v.e» | Poder | owner | decides | decides | The speaker governs or commands them |
| Hernando de Alfaraz was taken and brought away in the rising of the kingdom of Granada | «avia sido presso e traydo» | Bien o mal | good | neither | good | It promises, gives or claims something for them, or blames those who wrong them |
| the church and hospital are in great need | «la gran nesçesidad que la dicha yglesia e hospital tenia» | Bien o mal | neither | good | good | The need or the illness is the ground on which something is asked or granted |
| those who leave live freely in another land as Jews | «libremente y sin ningun recelo viviessen todos como Judios» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Jerónimo Cortés goes with his cousin to a free land to live as a Jew | «se irian juntos a tierra libre para viuir como Judios» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Antonio Llorens and the others cheated somebody of four hundred pesos | «era por la estafa de los 400 pesos» | Poder | asks_power | tells | tells | The speaker only tells or copies it, and has no power over them here |
| a remedy from the root would need first of all the disarming of the converts | «aun desarmallos ante todas cosas» | Poder | decides | asks_power | decides | The speaker governs or commands them |
| Miguel Valls and Rafael Joaquín Valls leave for a place where they can live as "Hebreos", in freedom | «irse a parte, en q pudiesen viuir con libertad, como Hebreos» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| those of the braña live by ploughing | «heran aldeanos y poblados en la dicha brana e vivian de labrança» | Bien o mal | good | neither | good | It promises, gives or claims something for them, or blames those who wrong them |
| Francisca Ruiz and Isabel Aguilar are ill with consumption and a syphilitic rheumatism | «la primera atacada de una fiebre eptica, y la otra con un Reumatismo cronico sifilitico» | Bien o mal | neither | good | good | The need or the illness is the ground on which something is asked or granted |
| Gabriel Cortés, Morrut, has in his heart the bad root, and went to live among the faithless | «aquel Morrud que tenia la Mala Raiz, y perfidia dentro de Su Corazon» | Poder | beside | asks_power | asks_power | It is a report to the court that decides about the person |
| the island is for the colony good, because it is cut off | «atendiendo a sus condiciones de aislamiento y explotación agrícola y pesquera» | Bien o mal | bad | neither | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| the Flemish gunners are drunkards | «borrachos» | Poder | decides | owner | decides | The speaker governs or commands them |
| the family of Jerónima, but for those reconciled, are Old Christians | «le parece han sido y son Christianos viejos, menos los que han sido reconciliados» | Bien o mal | good | neither | neither | A bare answer, with nothing said for or against |
| the shop of the woman of Muro was poor | «tenia una tienda pobre» | Poder | asks_power | beside | beside | Those spoken of are not the ones on trial, and the speaker lived or dealt with them |
| Rafael Martí and Barbasa go together to Barcelona and to a land of freedom, to live freely as Jews | «se hirian Juntos a Barcelona y despues â tierra de libertad para Vivir libremente como Judios» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |
| Isabel Pomar, widow of Rafael Martí is banished for two years, and pays five hundred pounds | «desterrada desta Ciudad, corte de su Magd.» | Bien o mal | neither | bad | bad | It is told as the ground for holding them, for fearing them or for a sentence |
| Fatuma and the father were at it enraged and in grief | «abian sentido mucho los dichos fatuma y el moro» | Bien o mal | good | neither | neither | A bare fact, plan or feeling, with no word that praises or blames |

## Los 100 datos de las voces en que no coinciden

Si no coinciden en el año, se deja sin año.

| Quién habla | Lista | Lector 1 | Lector 2 | Queda |
| --- | --- | --- | --- | --- |
| Juan Cantero, for the merchant Antonio de Valladolid | Año | - | 1578 | sin año |
| Juan, in the tavern | Año | - | 1564 | sin año |
| the same emigrant | De qué lado | own | unclear | own |
| the king of Vélez and other moros and moras | Modo de vida | not_stated | mixed | not_stated |
| hearsay | Sexo | group | not_stated | group |
| three theologians | Rango | not_stated | clergy | not_stated |
| three theologians | Modo de vida | learning | church | learning |
| Guillén de Cervantes, October 1599 | Modo de vida | not_stated | learning | not_stated |
| Francisco Estevan, thirty-eight, from the land of Melilla, prisoner | De qué lado | own | unclear | unclear |
| the warden Ramón Armadas and his wife Francisca | Año | 1777 | - | sin año |
| Antona | Modo de vida | not_stated | service | not_stated |
| Juana de Porras | Año | 1506 | - | sin año |
| Juana de Porras, through her attorney | Año | 1506 | - | sin año |
| Juana de Toro, through her attorney | Año | 1506 | - | sin año |
| the inquisitors Pedro de Villada and fray Fernando de Santo Domingo | Rango | mixed | clergy | mixed |
| Pedro de Almazán, for himself, his wife and his son | Rango | enslaved | freed | freed |
| Pedro de Almazán, for himself, his wife and his son | Modo de vida | slave_work | not_stated | not_stated |
| Pedro de Almazán, for himself, his wife and his son | Año | 1511 | - | sin año |
| María Fernández Jiménez | Modo de vida | not_stated | healing | not_stated |
| María Fernández Jiménez | Año | 1761 | - | sin año |
| three examiners of doctrine | Modo de vida | church | office | church |
| Bernarda de Cormenas, twenty-one, and María Hernández, servant, 5 July 1762 | Rango | commoner | not_stated | not_stated |
| Bernarda de Cormenas, twenty-one, and María Hernández, servant, 5 July 1762 | Modo de vida | service | mixed | not_stated |
| the lawyer of Pedro de Miranda Salón | Año | 1579 | - | sin año |
| Santiago Ignacio Piloy, in the sea off Vinaroz | Año | 1752 | - | sin año |
| Blas López de Mella, his buyer, through Juan de Velasco | Año | 1582 | - | sin año |
| Francisco de la Puente, for the Olarte brothers | Modo de vida | not_stated | learning | not_stated |
| the brothers Martín de Olarte, through their attorney | Año | 1596 | - | sin año |
| Bartolomé Sánchez, for Mateo López, wool merchant | Modo de vida | not_stated | learning | not_stated |
| Bartolomé Sánchez, for Mateo López, wool merchant | Año | 1573 | - | sin año |
| their attorney | Año | 1581 | - | sin año |
| the consuls of Torroella | Rango | commoner | not_stated | not_stated |
| Juan Fernández Vallejo, their attorney | Año | 1581 | - | sin año |
| Lope de Esparza, 19 February 1540 | Rango | not_stated | commoner | not_stated |
| a witness: Pantaleón Carnero, Gregorio de Vargas, Diego Belloso or Fernán Caravallo | De qué lado | unclear | other | other |
| Andrés de Vallejo, for Isabel Gómez Enríquez | Modo de vida | not_stated | learning | not_stated |
| Andrés de Vallejo, for Isabel Gómez Enríquez | Año | 1583 | - | sin año |
| Juan Negro, 28 July 1564 | Rango | enslaved | freed | freed |
| Juan Negro, 28 July 1564 | Modo de vida | slave_work | not_stated | not_stated |
| Miguel Sáez de Viana, judge of Salvatierra, 23 December 1564 | Rango | not_stated | commoner | not_stated |
| the judge of Salvatierra, 1564 | Rango | not_stated | commoner | not_stated |
| Melchor Forteza, Rafael Benito Tarongí and Rafael Joaquín Valls | Año | - | 1688 | sin año |
| the prosecutor | Año | 1587 | - | sin año |
| Caterina, wife of a farmer Colomer | Año | 1481 | - | sin año |
| Catalina Romana, keeper of the hospital | Año | 1577 | - | sin año |
| the accusation of the court of Topas | Sexo | group | no_sex | group |
| King Amadeo and his overseas minister, 11 May 1872 | Rango | mixed | ruler | mixed |
| Onofre Cortés, his uncle | Año | - | 1688 | sin año |
| the notary Miguel Martínez | Rango | commoner | not_stated | commoner |
| Manuel de Urruchi, notary | Rango | commoner | not_stated | commoner |
| Diego de Córdoba | De qué lado | unclear | own | own |
| Jerónimo de Torrijos | Año | 1578 | - | sin año |
| the authorities of Mexico | Rango | no_rank | not_stated | not_stated |
| the authorities of Mexico | Modo de vida | no_living | office | office |
| the priest or officer who gives his opinion of him | Año | - | 1740 | sin año |
| Antonio del Águila Revenga | Rango | commoner | not_stated | not_stated |
| Rafael Valls, her husband | Año | 1688 | - | sin año |
| Çara | Modo de vida | service | not_stated | not_stated |
| whoever accused Luis | De qué lado | unclear | other | other |
| José Jiménez | Modo de vida | carrying | trade | carrying |
| José Jiménez, thirty-five, in his hearings, 1758 | Modo de vida | carrying | trade | carrying |
| the examiners of doctrine, at the end | Año | 1758 | - | sin año |
| Luis Honorato Ortiz | Rango | commoner | not_stated | not_stated |
| Juana Cortés, prisoner | Rango | not_stated | commoner | not_stated |
| Juana Aguiló y Forteza, seventeen | Año | - | 1679 | sin año |
| Beatriz Cortés, twenty-three, prisoner | Año | - | 1688 | sin año |
| the people of the Calle del Sagell | Año | 1673 | - | sin año |
| Catalina Sánchez | Rango | commoner | not_stated | not_stated |
| Cristóbal Muñoz, agent of the owner | Rango | commoner | not_stated | commoner |
| Cristóbal Muñoz, agent of the owner | Modo de vida | service | not_stated | service |
| some people who wanted to leave | De qué lado | other | unclear | other |
| Miguel de Olivas | Rango | not_stated | commoner | not_stated |
| Miguel de Olivas | Modo de vida | not_stated | trade | not_stated |
| the prosecutor's court, to a witness for the defence | Año | 1694 | - | sin año |
| Rafael Juan Fuster "Polla", forty-eight, 5 September 1713 | De qué lado | other | unclear | unclear |
| Tecla, wife of Francisco Cavaller | Rango | commoner | not_stated | not_stated |
| Tecla, wife of Francisco Cavaller | Año | 1533 | 1532 | sin año |
| Juan de Arostigui, in his list of questions | Rango | not_stated | commoner | not_stated |
| Lope de Ynostrosa, captain | Rango | not_stated | commoner | commoner |
| Luis de Aguilar, 17 October 1579 | De qué lado | other | own | own |
| Juan José Villegas, 2 June 1839 | Rango | not_stated | commoner | not_stated |
| Rafael Joaquín Valls, 19 July 1723 | Modo de vida | trade | office | trade |
| Pedro Menéndez de Avilés, in Gran Canaria | Modo de vida | office | arms | office |
| Hernán Martínez, of Requena | Año | 1572 | - | sin año |
| Benito Sánchez, called the Berber, for Isabel Bautista | Año | 1585 | - | sin año |
| Jerónimo Hurtado | Año | 1585 | - | sin año |
| fray Pedro Matías | De qué lado | other | for_them | other |
| Rafael Martí del Arpa | Rango | not_stated | commoner | not_stated |
| Rafael Martí del Arpa | Modo de vida | not_stated | trade | not_stated |
| the innkeepers of the brothel | Modo de vida | sex_trade | trade | sex_trade |
| a servant of the governor | Sexo | not_stated | male | not_stated |
| the theologians of the tribunal | Modo de vida | learning | church | learning |
| Alonso Cadierno, cook, and others | Año | 1641 | - | sin año |
| the council of Benaoján and Montejaque | Rango | commoner | no_rank | no_rank |
| the council of Benaoján and Montejaque | Modo de vida | land | no_living | no_living |
| Catalina Vázquez | Año | 1594 | - | sin año |
| Gerónimo de Santiago | Año | 1594 | - | sin año |
| everybody in Guatemala | Año | 1594 | - | sin año |
| whoever writes the account, probably Antonio de Ureña | Sexo | male | not_stated | male |
| Isabel, 26 September 1881 | Rango | enslaved | freed | freed |
