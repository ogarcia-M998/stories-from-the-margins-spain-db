# Quién habla y si habla bien o mal, en cuatro procesos nuevos de Toledo

- **Hecho por:** claude-opus-5-6, 29 de diciembre de 2026
- **De dónde sale:** de textos ya descompuestos en otros lotes. No se abrió ningún documento nuevo

## 1. Las frases

281 frases, cada una leída dos veces por separado:

| Proceso | Frases |
| --- | --- |
| [Flora Valentín](../toledo-flora-valentin-berberisca-1645-01/report.md) | 220 |
| [Diego de Herrera](../toledo-diego-de-herrera-truhan-talavera-1552-01/report.md) | 33 |
| [Juan Roge](../toledo-juan-roge-jugador-de-manos-1655-01/report.md) | 12 |
| [María Álvarez](../toledo-maria-alvarez-brihuega-1493-01/report.md) | 12 |
| [Catalina de Osses](../toledo-catalina-de-osses-madrid-1721-01/report.md) | 4 |

Las cuatro de Catalina de Osses son ideas que se marcaron después de juzgar las demás (quien-habla-21).

- **Desde dónde habla:** las dos lecturas coinciden en 272 de 281.
- **Bien o mal:** coinciden en 277 de 281.
- **Resultado, desde dónde:** `asks_power` 181, `self` 42, `beside` 31, `decides` 18, `tells` 8, `owner` 1.
- **Resultado, bien o mal:** `bad` 188, `good` 51, `neither` 42.
- Las reglas son las de [quien-habla-20](../quien-habla-20/report.md). Lo que un testigo o el fiscal cuentan como cargo es `bad`, aunque solo describan un hecho («saco Vnos naypes y los barajo»).
- **Al contar, ojo:** la sentencia de Flora repite la acusación, y la publicación de testigos repite sus declaraciones. Son las mismas quejas dichas dos veces.

### Los 13 casos en que no coinciden

| De quién y qué | Palabras | Lista | Lector 1 | Lector 2 | Queda | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| the Portuguese man is a stranger | «un portugues forastero» | Poder | tells | beside | tells | He only knows of him by hearsay |
| the other man is a rascal | «este vellaco» | Poder | decides | beside | decides | He has taken hold of the man and says that he is arresting him |
| flora valentin is hechicera | «Acusada de hichicera» | Bien o mal | neither | bad | neither | The bare name of the charge on a cover |
| flora valentin has a pact with the devil | «Acusada de hichicera y pacto con el Demonio» | Bien o mal | neither | bad | neither | The bare name of the charge on a cover |
| flora valentin foretells what will happen | «Adiuina» | Bien o mal | neither | bad | neither | The bare name of the charge on a cover |
| the captain Gutiérrez and Isabel de Rubiales bore false witness against flora valentin | «le abra leban tado falso testimonio» | Poder | asks_power | beside | asks_power | It asks those who judge not to believe these witnesses, who could be tried for it |
| her mother, an african is a slave once | «su madre lo fue aunque Auia sido esclaua» | Bien o mal | neither | good | neither | She grants that her mother had been a slave in order to say that she was a Christian |
| the captain Gutiérrez and Isabel de Rubiales and María, daughter of the captain and Juana, daughter of the captain deserve belief | «no se les debe dar ffee ni credito» | Poder | asks_power | beside | asks_power | It asks those who judge not to believe these witnesses, who could be tried for it |
| some people bore false witness against flora, not to pay her | «no pagarla lo que la debian la abrian levantado algun falso testimonio» | Poder | asks_power | beside | asks_power | It asks those who judge not to believe these witnesses, who could be tried for it |
| Juan roge is a marvellous drinker of water | «el marauilloso Bebedor de agua» | Poder | tells | self | self | The sheet is his own advertisement, and invites the town to come |
| Juan roge has amazed the emperor and other rulers | «ha hecho marauillar a su Magestad Cessarea, y otros Potentados» | Poder | tells | self | self | The sheet is his own advertisement, and invites the town to come |
| Juan roge has rare virtues | «por tan raras virtudes» | Poder | tells | self | self | The sheet is his own advertisement, and invites the town to come |
| people call him the eighth wonder of the world | «la octaua marauilla de el mundo» | Poder | tells | self | self | The sheet is his own advertisement, and invites the town to come |

## 2. Lo que dice quien niega

En estos procesos hay 27 ideas de afirmaciones que alguien niega. No decían si la idea la dice quien niega («no oie missa» dice `impious`) o si es lo que niega («no es hechicera» niega `sorcerer`). Ahora lo dicen en el `sayings.json` de cada lote: 13 con `against: true` y 14 con `against: false`. Las decidió un solo lector.

| De quién y qué se niega | Idea | `against` |
| --- | --- | --- |
| flora valentin tells the truth | `liar` | true |
| Isabel, comadre de Flora Valentín took the amber of flora | `thief` | false |
| flora valentin hears mass | `impious` | true |
| flora valentin hears mass at Easter or on Sundays | `impious` | true |
| flora valentin hears mass on many feast days | `impious` | true |
| flora valentin hears mass | `impious` | true |
| flora valentin lives with a man who is not her husband | `bad` | false |
| flora valentin did anything against God | `impious` | false |
| flora valentin hears mass | `impious` | true |
| flora valentin is a christian | `impious` | true |
| flora valentin hears mass on many days of duty | `impious` | true |
| flora valentin is hechicera | `sorcerer` | false |
| flora valentin cast a spell on her husband | `sorcerer` | false |
| flora valentin taught sorcery, or read dreams and the window | `sorcerer` | false |
| flora valentin stayed from mass out of contempt | `impious` | false |
| flora valentin is a perjurer | `liar` | false |
| flora valentin hears mass | `impious` | true |
| flora valentin hears mass on many feast days | `impious` | true |
| flora valentin is hechicera | `sorcerer` | false |
| flora valentin is a gossip | `harmful` | false |
| flora valentin is a procuress | `infamous` | false |
| flora valentin reads dreams | `sorcerer` | false |
| flora valentin heard mass on some days, for lack of shoes, cloak and dress | `poor` | true |
| flora valentin did anything against the law of Christ | `impious` | false |
| the captain Gutiérrez and Isabel de Rubiales and María, daughter of the captain and Juana, daughter of the captain deserve belief | `suspect` | true |
| flora valentin hears mass on many days of duty | `impious` | true |
| diego de herrera, herreruela is a reliable man | `trustworthy` | false |

**Queda sin marca:** el destierro de Flora, en el voto y en la sentencia, lleva la idea `criminal`. Lo que se manda es que salga, y no que sea culpable. Es el mismo caso que las 24 ideas de quien-habla-21.

## Qué no se hizo

- No se cambió ninguna cita, ninguna afirmación ni ninguna postura.
- No se juzgó de qué lado está cada voz en cada grupo.
