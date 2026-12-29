# Quién habla y cómo muestra a las personas: seis procesos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de los textos ya descompuestos en seis lotes de procesos de la Inquisición de Toledo. No se abrió ningún documento nuevo
- **Las reglas** son las de [quien-habla-01](../quien-habla-01/report.md), con lo que se fijó en [quien-habla-18](../quien-habla-18/report.md)

Son 60 frases que llevan una idea sobre alguien. Las voces y sus perfiles ya estaban en cada lote: aquí solo van el poder de quien habla y si habla bien o mal.

| Lote | Frases |
| --- | --- |
| [toledo-isabel-de-la-pena-1644-01](../toledo-isabel-de-la-pena-1644-01/report.md) | 10 |
| [toledo-antonio-de-cochin-guadalupe-1569-01](../toledo-antonio-de-cochin-guadalupe-1569-01/report.md) | 5 |
| [toledo-juan-bautista-hazman-almaden-1697-01](../toledo-juan-bautista-hazman-almaden-1697-01/report.md) | 2 |
| [toledo-juan-gonzalez-mendigo-mora-1636-01](../toledo-juan-gonzalez-mendigo-mora-1636-01/report.md) | 37 |
| [toledo-maria-y-magdalena-gitanas-madrid-1623-01](../toledo-maria-y-magdalena-gitanas-madrid-1623-01/report.md) | 5 |
| [toledo-valentina-polonia-madrid-1624-01](../toledo-valentina-polonia-madrid-1624-01/report.md) | 1 |

## Cuánto coinciden los dos lectores

Los dos son inteligencia artificial. El segundo no vio las respuestas del primero. **El primero, antes de escribir las suyas, había leído las dudas del segundo sobre 20 frases**, así que esas quedan fuera de la tabla (F003, F008, F010, F016, F019, F020, F022, F029, F032, F035, F036, F039, F041, F045, F046, F048, F049, F051, F052, F060 en las notas de trabajo).

| Lista | Igual | De |
| --- | --- | --- |
| Poder de quien habla | 39 | 40 |
| Bien o mal | 39 | 40 |

## Quién muestra bien o mal

| Quien habla | Bien | Mal | Ninguna |
| --- | --- | --- | --- |
| La propia persona, de sí misma | 5 | 1 | 2 |
| Los demás | 4 | 28 | 20 |

- Son frases elegidas y no miden los procesos enteros. Treinta y siete de las 60 son de un solo proceso, el de Juan González.
- **Las palabras de todos pasan por el notario, el secretario o el inquisidor.**

## Reglas que se fijaron al comparar

- **Decir que alguien no estaba borracho**, cuando la borrachera era su única disculpa por haber blasfemado, es `bad`: le quita la disculpa. Dicho por él mismo es `good`. Cuando el tribunal solo resume a los testigos, es `neither`.
- **Decir que uno estaba borracho** para disculparse ante el inquisidor es `good`: pide que no se le culpe.
- **Llamar boba a una acusada para defenderla** es `good`: alegato que se sirve del estigma.
- **Un testigo ante el comisario** es `asks_power`, hable a favor o en contra. Lo que cuenta que dijo a la cara de otro es `beside`.
- **El comisario que tiene presa a la persona y escribe al tribunal** es `decides`.
- **Quien vendió a un esclavo y declara después sobre él** es `asks_power`: ya no es su dueño.
- **El letrado que escribe «yo» por la acusada** es `asks_power`: el escrito habla en nombre de ella, y lo firma él.

## Los 6 casos en que no coinciden

| Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- |
| «a sido de las mujeres mas desgraciadas que a cono= cido» | Bien o mal | good | neither | neither | She is pitied as unlucky, and these words blame nobody for it. The defence comes in the next ones |
| «lo atribuie a ser, boba» | Bien o mal | good | bad | good | He pleads for her, and her foolishness is the excuse: a plea that uses the stigma |
| «dañada. y rreprobada. cseta de mahoma» | Poder | tells | asks_power | tells | The words speak of the sect, and the sect is not on trial |
| «vn pobre que dice es de tene rife» | Poder | decides | asks_power | decides | Both readings see the holder of the prisoner. Settled by the rule for an official who reports to his superiors on somebody he himself has put in prison |
| «y no lo estaba» | Poder | decides | asks_power | decides | Both readings see the holder of the prisoner. Settled by the rule for an official who reports to his superiors on somebody he himself has put in prison |
| «no estaba borracho quando dijo aquellas blasfemias» | Poder | decides | asks_power | decides | Both readings see the holder of the prisoner. Settled by the rule for an official who reports to his superiors on somebody he himself has put in prison |

## What has no field yet

- **Una disculpa que rebaja** (boba, borracho, mujer ignorante) cuenta como `good` por lo que pide, y no se ve que a la vez empequeñece. Solo queda en las palabras.
