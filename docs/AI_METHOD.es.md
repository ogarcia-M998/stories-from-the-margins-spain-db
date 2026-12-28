# Cómo leen, introducen y corrigen los modelos de IA, y cómo repetirlo

Esta página es para quien quiera repetir el trabajo, medirlo o dudar de él. [In English](AI_METHOD.md).

**Qué se puede repetir y qué no.** El mismo modelo, con las mismas instrucciones y el mismo documento, no dará dos veces las mismas palabras. Por eso este proyecto no pide que confíes en la ejecución. Guarda lo que la ejecución dejó: la imagen que se leyó, las palabras copiadas, la afirmación, quién la dice y cada corrección posterior. Cualquiera puede volver a la página y comparar. La parte que hacen los programas (comprobar, dar identificadores, unir, contar, exportar) sí da siempre el mismo resultado: ver [BUILDING_A_RELEASE.md](BUILDING_A_RELEASE.md) (en inglés).

## Quién hizo qué

| Parte | La hace |
|---|---|
| Qué se estudia, el marco, las reglas, nombrar a las personas con su nombre completo, qué se publica | La persona dueña del proyecto |
| Buscar, leer, copiar, introducir, resumir, traducir títulos, buscar duplicados | Modelos de IA: Claude, de Anthropic |
| Revisar el diseño | Modelos de IA que no habían hecho lo que revisaban |
| Comprobar la forma de cada lote, dar identificadores, calcular fechas, paradas y cuentas | Programas, en `pipeline/` y `tools/` |
| Comparar los datos con los documentos en su conjunto | **Nadie todavía** |

**Qué modelo.** En la versión 6.0.44, 142 de los 365 lotes nombran `claude-opus-5-6`. 220 dicen solo «Claude (Anthropic), as of December 2026», y 3 no nombran ninguno. De esos no consta el modelo exacto, y no lo adivinamos. A los lotes nuevos se les pide que lo digan en `model`. Ningún lote anota la temperatura ni una semilla: las herramientas usadas no las muestran.

## Las instrucciones que se usaron

- **Ahora:** [prompts/full-prompt.md](../prompts/full-prompt.md) de principio a fin, con [EXTRACTION_GUIDE.md](EXTRACTION_GUIDE.md), [DECISION_RULES.md](DECISION_RULES.md) y [recipes.md](../prompts/recipes.md). Cada contribución desde la versión 6.0.5 se hizo con el texto de su día. `git log -p prompts docs/EXTRACTION_GUIDE.md` enseña cómo cambió.
- **Antes de publicar** (los 220 primeros lotes): los encargos breves `pipeline/schema/EXTRACTION_BRIEF.md` y `ENRICHMENT_BRIEF.md`, con versiones anteriores de la misma guía. Las palabras de cada petición de aquellos días no están publicadas, y parte de los informes de lectura no está a mano.

## Leer un documento

1. **Encontrarlo.** El modelo busca en el catálogo y anota las palabras buscadas, la serie y las fechas. Lo que solo enseña un buscador es una pista, no un dato.
2. **Abrirlo.** La imagen de la página, a un tamaño en que se pueda leer la letra. Si no la hay, una edición completa. Si tampoco, el catálogo o un estudio, y la forma de lectura lo dice (`method`).
3. **Copiarlo**, imagen por imagen, antes de introducir nada. La palabra dudosa se marca `[?]`. Se dice lo que no se leyó.
4. **Escribir el informe**: la página del archivo, la transcripción, todas las personas y cosas nombradas, los lugares y lo que no tiene campo.
5. **Introducirlo** desde el informe. Cada afirmación lleva su fuente, su página o imagen, y quién la dice. Un cargo se introduce como cargo.
6. **Comprobarlo** con `tools/check_batch.py`, que rechaza o avisa de decenas de clases de error: una cita que el informe no muestra, una presencia después de la muerte, un nombre que solo se apoya en un apellido, una condena introducida como nombre.
7. **Comparar** otra vez una muestra con el informe, y repasar todo el lote si un fallo se repite.

La lectura automática de letra manuscrita (HTR) sirve para encontrar páginas. El texto que una máquina reconoce en lo impreso (OCR) es fuente en el caso de la Gaceta, y así consta.

## Corregir

Nada se cambia en silencio.

| Qué se encuentra | Qué se hace | Dónde queda |
|---|---|---|
| Un campo equivocado | Una corrección con el valor de antes, el de después, la causa y la razón | Tabla `corrections` |
| Una fuente más cercana | Vale la afirmación nueva. La antigua se marca `corrected` y apunta a ella | `claims.status`, `claim_links` |
| Dos fichas de una persona | Se unen solo con 95 de 100 o más, con apoyo más allá del nombre | `redirects` |
| Probablemente una persona, de 80 a 94 | Siguen separadas, con una vida compartida | `lives`, `life_persons` |
| Una afirmación que se demuestra falsa | Se marca `refuted`, con la razón. No se borra | `claims.status` |
| Algo introducido por error | Se retira, con la razón, en los archivos de trabajo | Sale en la versión siguiente |
| Dos lecturas de un pasaje | Quedan las dos, con las palabras en que difieren | `passage_checks` |

Después `tools/no_worse.py` compara el estado nuevo con el anterior. Una pérdida sin razón escrita detiene la versión. La razón es la de la corrección de ese mismo valor, o una escrita a mano en `releases/reasons.json`. `releases/<versión>/losses.json` da cada valor que quedó más corto o vacío, con su razón. En la 6.0.77 y la 6.0.78 se dejó pasar la versión con las pérdidas explicadas solo en general en el pull request. Después se revisaron una a una: cuatro datos se habían perdido por error, y vuelven en la 6.0.79.

`python3 tools/anomalies.py` recorre después toda la base y enumera lo que no puede ser cierto a la vez, dónde no coinciden las fuentes y dónde una afirmación dice más de lo que permiten sus pruebas. Cuando se ha mirado un caso, el resultado va en `tools/anomalies_reviewed.json`, y el caso sigue en la lista con él.

## Repetir una lectura

1. Elige una fuente que tenga imagen: `python3 tools/find.py source "…"`.
2. Abre su enlace **sin mirar lo que tenemos de ella**. Da a un modelo, o a una persona, [read-a-document.md](../prompts/read-a-document.md) y la imagen.
3. Introduce el resultado en una carpeta nueva de `contributions/`, según [recipes.md](../prompts/recipes.md), y compruébalo.
4. Compáralo con lo nuestro: `python3 tools/find.py show F-…`. Cuenta por separado las palabras leídas de otra manera, las personas que faltan, las afirmaciones que dicen más que el documento y los códigos elegidos de otra manera.
5. Envía las diferencias en una pull request, con `corrections` o con una segunda lectura en `checks` (`"blind": true` si no viste la nuestra). Un resultado en que nos equivocamos es tan útil como uno en que acertamos.

Anota el modelo con su nombre completo, la fecha, las instrucciones con su commit, el tamaño de las imágenes y si quien leía había visto nuestro texto. Con eso, otra persona puede juzgar también tu comparación.

**Para volver a leer muchas al azar:** `python3 tools/blind_sample.py draw` escribe una lista que no enseña lo que tenemos, y `compare` compara cuando está rellena. El resultado va en `tools/comparisons.json`. Es una comparación de dos lecturas, y nunca hay que llamarla verificación.

## Hasta qué punto es bueno

Lo que se ha medido y lo que no está en [PROVENANCE.es.md](PROVENANCE.es.md). En breve: una comprobación de la primera versión, contra nuestros informes y no contra los manuscritos, encontró un 2 % de errores y un 7 % de inexactitudes. Dos codificadores de IA coincidieron en entre el 26 % y el 68 % de los códigos, antes de arreglar la guía. **La tasa de error frente a los documentos no se ha medido nunca.** El mejor paso siguiente es una muestra al azar, leída por una persona que conozca la letra de la época.

## Debilidades conocidas de esta forma de trabajar

- Un modelo lee con soltura lo que no está. Una letra antigua, un apellido raro o un borde roto es donde falla, y no siempre lo sabe.
- Dos modelos de la misma familia pueden cometer el mismo error, así que su acuerdo prueba menos que el de dos personas.
- Un modelo tiende a completar un patrón: un pariente, un lugar, un motivo. Por eso una deducción tiene que decir que lo es (`inferred`, `deduced`, `assumed`).
- Los resúmenes son palabras nuestras. Para lo que dice el documento, lee los pasajes.
- Se lee antes lo que está en línea y es fácil de encontrar. Ver [BLANK_SPACES.es.md](BLANK_SPACES.es.md).
