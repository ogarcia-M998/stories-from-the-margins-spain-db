# De qué lado habla cada voz, qué dice quien niega, y tres procesos nuevos

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de los textos ya descompuestos en otros lotes. No se abrió ningún documento nuevo
- **Qué corrige:** en las partes 1 y 2, dos formas de contar que daban lo contrario de lo que dicen los textos. No se cambió ninguna cita, ninguna afirmación ni ninguna postura

## 1. El lado de una voz, grupo por grupo

Hasta ahora cada voz tenía un solo lado para todo el papel. Los cautivos cristianos de 1530 son los apartados de su papel, así que contaban como si fueran musulmanes que hablan de sí mismos cuando llamaban a sus captores «perfidis hostibus». Se vio en la web, al mirar qué dicen de sí los musulmanes.

Este lote dice el lado en 357 parejas de voz y grupo. `stands`, el valor de todo el papel, se conserva como estaba.

| Lado | Leídas una a una | Decididas por una regla |
| --- | --- | --- |
| Es del grupo (`own`) | 61 | 0 |
| Habla por ellos (`for_them`) | 9 | 0 |
| Es de otros (`other`) | 56 | 219 |
| No se sabe (`unclear`) | 12 | 0 |

- **Leídas:** 138, por un solo lector. En todas consta la razón. Hablar de los suyos no quiere decir hablar bien de ellos.
- **Por regla:** 219, todas de obras literarias. La regla dice `other` cuando no consta que el personaje sea de ese grupo y ninguna de sus frases sobre él habla de sí mismo, o cuando el personaje solo se hace pasar por uno de ellos. Solo se repasó la lista de personajes y grupos, no cada frase. En ellas `reader` es «rule, not a reader».
- **Las demás parejas** no llevan fila: su lado es el de `stands`, y nadie lo ha juzgado para ese grupo.
- **Dudas que quedan:** canciones que puede cantar un gitano, y personas de las mismas familias que condenan a los suyos (Juan Bautista Diego Martí, Isabel Cortés). Van como `unclear`.
- Un apellido, un oficio o ser familia de alguien no puso a nadie en un grupo. Quien habla por su marido o por su mujer va como `for_them`, salvo que el papel diga que también es del grupo.

## 2. Lo que dice quien niega

Una afirmación se escribe una vez, en positivo («tuve dineros»), y alguien la niega («no tuue dineros»). La idea marcada es `poor`, que es lo que dice la negación. Pero la cuenta leía «pobre: lo niega». Se vio al marcar las ideas de los procesos de Toledo.

- `against: true` en **163 ideas**: 138 de afirmaciones que alguien niega y 25 de cosas que se mandan o se prohíben.
- `against: false` en las otras **358 ideas** de afirmaciones negadas: quien niega ser esclavo niega `enslaved`.
- También es `false` en 6 ideas negadas de los procesos de Catalina de Osses y Luisa Núñez, que entraron después: «no es ereXe» niega `impious`. Las leyó un solo lector.
- Están en el `sayings.json` de cada lote, 100 en total.
- **Cómo se decidió:** dos lecturas a ciegas de 955 afirmaciones (474 negadas y 481 mandadas o prohibidas), con 1001 ideas. Coinciden en el 98 %. Las diferencias y las dudas se resolvieron con esta regla: es `true` si quien niega la afirmación dice con ello la idea, también cuando la idea es la razón de la negación («propter paupertatem… solvere nequaquam possunt»).

### Fallo conocido: 24 ideas que vienen de otra palabra

En estas órdenes la idea no es lo que se manda ni lo que se prohíbe. «Un albergue… para aquellos infelices» no pide que sean infelices. La vista dirá todavía que se pide o se prohíbe. Se dejan como estaban, sin marca, hasta que haya forma de decirlo.

| Lote | Texto | Afirmación | Idea | Palabra |
| --- | --- | --- | --- | --- |
| dichos-gaceta-15 | dichos-gaceta-15-631 | `s2`: the mad are given outside the walls a comfortable, airy shelter | `wretched` | «infelices» |
| dichos-gaceta-16 | dichos-gaceta-16-683 | `s3`: the women are made a class apart | `wretched` | «desgraciadas» |
| dichos-gaceta-18 | dichos-gaceta-18-935 | `s1`: the mad are given in the tower a true asylum | `wretched` | «infelices» |
| dichos-gaceta-18 | dichos-gaceta-18-996 | `s8`: Adolfo Pérez Ferrer is kept safe from his owner's heirs | `fugitive` | «fugado» |
| dichos-gaceta-21 | dichos-gaceta-21-1377 | `s3`: natives are given redemption | `wretched` | «redención» |
| dichos-gaceta-22 | dichos-gaceta-22-1487 | `s3`: the three speak in a trial for stealing horses | `thief` | «hurto» |
| dichos-gaceta-22 | dichos-gaceta-22-1519 | `s1`: the so-called gitanos leave dress, speech and manners | `vagrant` | «vagamundos» |
| dichos-gaceta-22 | dichos-gaceta-22-1519 | `s8`: their children are taken from the parents | `idle` | «sin oficio» |
| dichos-gaceta-22 | dichos-gaceta-22-1568 | `s4`: Ascensión and those with him tell where they had the donkeys | `suspect` | «procedencia» |
| dichos-gaceta-23 | dichos-gaceta-23-1631 | `s2`: Maximiana Cerro speaks in a trial for stealing clothes | `thief` | «robos» |
| dichos-gaceta-23 | dichos-gaceta-23-1647 | `s3`: the women who live there are by gates and doors shut in | `unprotected` | «coarte» |
| dichos-gaceta-23 | dichos-gaceta-23-1664 | `s5`: deaf children are neglected | `wretched` | «desgraciados» |
| dichos-gaceta-23 | dichos-gaceta-23-1690 | `s6`: the men sought are held in gaol | `thief` | «robo» |
| dichos-gaceta-23 | dichos-gaceta-23-1690 | `s10`: Basilio Dual and his three sons go into prison | `thief` | «hurto» |
| dichos-gaceta-24 | dichos-gaceta-24-1814 | `s1`: the law on vagrancy of 27 March 1868 is repealed | `vagrant` | «vagancia» |
| dichos-pleitos-04 | dichos-pleitos-04-150 | `s3`: Juan Negro is under the protection of the court | `at_risk` | «anparo» |
| dichos-registros-12 | dichos-registros-12-342n | `s5`: the children whose parents refuse are taken by the law | `unprotected` | «Justicia» |
| dichos-registros-12 | dichos-registros-12-357b | `s3`: anybody buys, lends or takes goods from a slave, man or woman | `suspect` | «catiu» |
| dichos-registros-13 | dichos-registros-13-395b | `s3`: all the others of their nation in Aragon are filled with fear | `suspect` | «nacion» |
| dichos-registros-15 | dichos-registros-15-448 | `s2`: the Gitanos are spread over the towns as little as can be together | `apart` | «unidos» |
| dichos-registros-16 | dichos-registros-16-418s | `s5`: Isabel is found out | `fearful` | «descuberta» |
| literatura-guzman-02 | ladrones-de-marca-mayor | `s5`: the luckless go to the galleys | `bad` | «vellacos» |
| literatura-persiles-01 | hearts-turned-to-powder | `s4`: the leading barbarians drink the powder | `harmful` | «beuer» |
| toledo-juan-de-tunez-1541-01 | juan-perez-osorio-23-mayo-1541 | `s40`: Juan de tunez goes away  | `bad` | «vellaco» |

## 3. Tres procesos nuevos de Toledo

Se juzgó desde dónde habla cada persona y si habla bien o mal en 109 frases de [Antonio de Torres](../toledo-antonio-de-torres-musico-madrid-1570-01/report.md), [Catalina de Osses](../toledo-catalina-de-osses-madrid-1721-01/report.md) y [Luisa Núñez](../toledo-luisa-nunez-mulata-mejicana-madrid-1625-01/report.md). Las ideas ya venían marcadas. Las reglas son las de [quien-habla-20](../quien-habla-20/report.md).

Los dos lectores son inteligencia artificial y leyeron por separado. Coinciden en el poder en 102 frases y en el bien o mal en 105. Los demás casos:

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| what antonio said is Eregia | «hera Eregia» | power | asks_power | beside | beside | He says it to the man himself, and it orders nothing |
| antonio de torres is a baptised Christian | «siendo el suso dicho cristiano bautizado» | favour | bad | neither | bad | The prosecutor says it as part of the charge |
| Catalina de Oses y Orobia is a baptised christian | «siendo Christiana bautisada» | favour | bad | neither | bad | The prosecutor says it as part of the charge |
| Catalina de Oses y Orobia is a baptised christian | «siendo Christ(ia)na baptizada» | favour | bad | neither | bad | The prosecutor says it as part of the charge |
| luisa nuñez stole and powdered a stone, for spells | «en rraçon de aber hurtado Vna ara y echola polvos para ciertos echiços» | power | decides | asks_power | asks_power | She is not yet held. He tells the Council and waits for its orders |
| antonia martinez is guilty, by what luisa says | «de ella resulta culpada Una Antonia» | power | decides | asks_power | asks_power | She is not yet held. He tells the Council and waits for its orders |
| a certain woman agreed with two others to steal a consecrated stone | «se conçerto con otras dos que hurtasen Una ara consagrada» | favour | bad | neither | neither | The court sums up the facts for the theologian and does not name her |
| other women are guilty in this | «ay otras, y todas culpadas en este negocio» | power | decides | asks_power | asks_power | She is not yet held. He tells the Council and waits for its orders |
| esperança de torres confessed that she helped in the theft | «confeso de plano, aber sido ella quien aiudo al hurto» | power | decides | asks_power | asks_power | She is not yet held. He tells the Council and waits for its orders |
| esperança de torres is the most guilty of all | «es la mas culpada de todas» | power | decides | asks_power | asks_power | She is not yet held. He tells the Council and waits for its orders |
| luisa nuñez accuses falsely herself or another | «sin lebantar a si ni a otro falso testimonio» | power | asks_power | beside | beside | Her lawyer gives her advice, and it is not said to the court |

## Qué no se hizo

- No se leyeron de nuevo los documentos: las ideas se juzgaron con la afirmación y la cita. Los lados, con las citas de cada voz y, en los casos que no estaban claros, con el pasaje copiado en la base.
- No se juzgó el lado de las parejas en las que la regla y `stands` coinciden.
