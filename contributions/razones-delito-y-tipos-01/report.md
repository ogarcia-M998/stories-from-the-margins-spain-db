# Razones mal clasificadas, y un tipo nuevo: delito o condena

- **Hecho por:** claude-opus-5-6, 26 de diciembre de 2026
- **Confianza:** 85 en el tipo de cada razón; un solo lector

Óscar vio que una razón no encajaba en su sitio. El fiscal Martín de Busto dice en 1595 de un preso llamado gitano que «el susodicho abia estado en galeras e abia quebrantado el destierro» (ARCHV, Registro de Ejecutorias, caja 1794,35), y estaba en «Costumbres y modo de vida». Habla de condenas, y no de costumbres.

No había un tipo para eso. Se añade `offence`, «delito o condena»: la razón se apoya en un delito que se achaca a la persona, o en un castigo que ya recibió. También cuando lo niega. El tipo `harm` queda para el daño o el peligro mismo.

Se han releído las 39 razones de `character`, y las de los demás tipos que hablan de delitos, fugas o castigos. No se ha abierto ningún documento.

| Razón | Palabras | Antes | Ahora | Por qué |
|---|---|---|---|---|
| `AG-066ec49b78e6` | «el susodicho abia estado en galeras e abia quebrantado el destierro» | `character` | `offence` | Habla de condenas anteriores y de un destierro quebrantado, y no de costumbres. |
| `AG-0bbf36338151` | «haziendole saber como estaba en ella y en que casa» | `character` | `offence` | Contesta a que se había fugado. Lo niega. |
| `AG-3da2997ef287` | «se le avia ydo e avsentado de su casa y serviçio sin su liçençia ni saverlo» | `character` | `offence` | Lo acusa de haberse ido sin permiso. |
| `AG-80669f666f15` | «dende a dos o tres meses que enpeçara a servir se avsentara y avia andado fugitivo y huydo» | `character` | `offence` | Lo acusa de haberse fugado antes de cumplir los seis años. |
| `AG-d680c739877b` | «abian hecho y exerçitado las obras de morisco de rrebelion con mayor passion e obra que los demas moriscos de la rrebelion» | `character` | `offence` | Lo acusa de rebelión. |
| `AG-ff15918a927a` | «andava en el campo con los demas que se rrebelaron» | `character` | `offence` | Lo acusa de rebelión. |
| `AG-a6c61a32ebfd` | «hurtando e robando las cabalgaduras que allaba en el canpo, e con algunas dellas abia ssido aprehendido» | `harm` | `offence` | Lo acusa de hurtos y dice que lo cogieron con lo hurtado. Son delitos suyos, y no un peligro de todos. |
| `AG-60f288ac5b93` | «abia sido suelto de las galeras por fin» | `status` | `offence` | Contesta a que había huido de las galeras: ya lo habían soltado. |
| `AG-7661dffeb642` | «hera cautivo en justa guerra e avia cometido delito de rrebelion» | `right` | `offence` | Lo acusa de rebelión, y de ahí saca que es esclavo. |
| `AG-1114fc4da948` | «los dichos vaqueros no fueran partes para [que] contra voluntad de los dichos condes pudiesen paçer los dichos puertos con sus ganados» | `character` | `right` | Dice que no podían pacer sin el consentimiento de los condes. Es un derecho, y no una costumbre. |
| `AG-fbbdcd72986f` | «los setenta ducados que por su engaño y fingimiento le hiziera pagar» | `character` | `harm` | Es el daño que dice haber sufrido: setenta ducados sacados con engaño. |
| `AG-33033901f5ac` | «ni ella xamas avia mostrado sentimiento por conocer ser esclava» | `character` | `status` | Quiere probar que era esclava y que ella lo sabía. |
| `AG-c5efddb2f9ea` | «sirviendose de ellos mas como de hijos que esclavos» | `character` | `status` | Habla de si los tenía por esclavos o por hijos. |
| `AG-78b3044df39b` | «siendo los dichos sus partes unos pobres vaqueros, segund que heran, qualquier premia se divia juzgar por muy bastante» | `character` | `status` | Se apoya en que son pobres, y no en cómo viven. |
| `AG-7e0022f8280a` | «por ser, perssona misserable y que tratava la caussa de su libertad, se le devia conceder» | `character` | `status` | «Persona miserable» es una condición que da amparo en los tribunales. |
| `AG-b3d69df5d58c` | «andaba tras unas moçillas» | `character` | `right` | Es una prueba de su edad. |
| `AG-ec271a6eb310` | «sinples e cavtelosas palabras» | `character` | `right` | Dice que sus palabras no prueban nada, por engañosas. |
| `AG-ad7e8e05d8f3` | «era cautela el querer dezir que no la avia conprado para juana rodriguez su madre» | `character` | `motive` | Dice con qué intención lo hace: es una trampa. |
| `AG-1952a8f10341` | «Y no se diga que el pueblo lo contradice: no, Señor.» | `character` | `motive` | Contesta al motivo que se daba para excluirlos: que el pueblo no los quería. |
| `AG-17edf042c79d` | «cuando vamos á oír un sermón no nos paramos en ver quién es el que lo pronuncia» | `character` | `motive` | Contesta al motivo que se daba para excluirlos: que el pueblo no está preparado. |
| `AG-dba1496efd77` | «nosotros creemos que para oír la palabra evangélica bastantes motivos tenemos ya para estar preparados; y aunque no lo estuviéramos la misma verdad evangélica nos prepararía» | `character` | `motive` | Contesta al motivo que se daba para excluirlos: que el pueblo no está preparado. |

## Lo que se ha dejado como estaba

- Los hurtos y daños que se achacan a los gitanos en general (1499, 1525, 1542, 1551) siguen en `harm`. Ahí se habla del daño que hace un grupo, y no del delito de una persona.
- La razón de Miguel Maura sobre los chuetas que se apuntan a partidos enemigos de la Iglesia sigue en `character`, aunque encaja solo a medias.
