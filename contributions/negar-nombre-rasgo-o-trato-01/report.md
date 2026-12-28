# Negar el nombre, negar un rasgo o negar el trato

- **Pregunta:** cuando la base dice que alguien «niega» el nombre de un grupo, ¿niega el nombre, un rasgo que se le pega o lo que se quiere hacer con quien lo lleva? La planteó Óscar al ver que «No todas somos malas» estaba marcada como si negara el nombre.
- **Leído por:** Claude (claude-opus-5-6), 26 de diciembre de 2026, sobre las fichas y transcripciones de la base. **No se ha vuelto a mirar la imagen de ningún documento.** Son lecturas de una IA que nadie ha revisado.

## Las tres cosas

| Se niega | Ejemplo | Dónde va |
|---|---|---|
| El nombre | «no hera xitano sino castellano» (1595) | `stance: denies` en la afirmación de grupo |
| Un rasgo pegado al nombre | «No todas somos malas» (La gitanilla) | `group_attributes`, `stance: denied` |
| Lo que se seguiría de él | «en caso negado que fuera xitano, no por esso abia de ser castigado» (1595) | `group_consequences`, `stance: contested` |

## Qué se miró

- Las 161 afirmaciones de grupo con `denies`, las 5 con `compares` y las 2 con `disputes_grounds`, una por una, con sus palabras cuando la base las tiene. **69 de las 168 no tienen palabras copiadas**: de esas solo se ha visto la ficha.
- Las palabras de las afirmaciones con `affirms` que contienen «no», «ni», «nunca» o «sin».
- Los pasajes que dicen «no por eso», «caso negado», «aunque sea» y parecidos.
- **No se miraron** los 58 cargos negados (`charged_with`): ahí se niega un hecho, no un nombre. Tampoco las 252 dudas una por una: solo sus palabras, agrupadas.

## Qué se encontró

En los documentos, casi todas las negaciones son del nombre. Había cuatro fichas con una palabra mal puesta en el campo del nombre:

- **Familias de los Monges, Jerez, 1745** (ARChV, Cédulas y Pragmáticas, caja 25,40, img. 11): el «nombre» era «Pragmaticas, ni registro», que es el trato que rechazan.
- **Luis Fernández Valiente, 1783:** el nombre negado era «castellano viejo», que es el que él opone.
- **Antonio Castellá y Mora, 1877:** lo mismo con «raza privilegiada».
- **Guillem de Elizalde:** tenía como nombre «no agote», que Idoate escribe de su mujer. Faltaba la negación de ella, Catalina Borra, y se añade.

### Archivo General de Navarra, Sección de procesos, pend., año 1613, fajo 3.º, n.º 14, escribanía Zunzarren, pleito de los Borra y los Acós

Según Idoate, pp. 495-496, de Guillem de Elizalde: «Había casado con Catalina Borra, no agote».

## El caso de los Monges, con sus palabras

https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/7340339

- Las familias, img. 11: «siendo naturales, y vecinos de ella, y sus Padres, y Abuelos, y que por repetidos Despachos estaban declarados por Españoles, no debian ser comprehendidos en las Pragmaticas, ni registro».
- La ciudad, img. 12: «estaban declarados por Castellanos viejos», «nos sirviessemos mandar suspender su salida de aquella Ciudad, y por no comprehendidos en dichas Pragmaticas, pues eran aplicados à dicho oficio de Herreros, labor, y cultura de los Campos, sin vestir trages de Gitanos, hablar en su lengua, ni acompañarse con ellos».

Los dos papeles dejan ver con qué se decidía quién era gitano: nacimiento, vecindad, papeles, oficio, ropa, lengua y compañía. Hablan una familia que se defiende y una ciudad que la apoya. No dicen qué eran.

## Dudas que se dejan como estaban

- **Santiago Ignacio Piloy, 1752** (AHN, Inquisición, 3721, Exp.52, img. 4): figura como quien niega ser renegado. Dice que es falso que renegara «la seg(un)da vez» y que «lo que hizo fue mantener el concepto de renegado». Puede que niegue el segundo hecho y no el nombre.
- **Antonio José de Acosta, 1752** (AHN, Inquisición, 3727, Exp.143, img. 6): niega haberlo sido «de corazon», y niega ser «mal moro». Las dos parecen negar un rasgo, pero las palabras copiadas no están comprobadas. Hay que mirar la imagen.
- **Vicente Visiedo, 1753:** la acusación dice «Por jactarse de Judio, y mahometano». Se puso como negación del fiscal. Las palabras no lo dicen a las claras.
