# What a word says and what it does

A document tells us things, and it also does things. To say that a man is a Jew among Jews and a Christian among Christians is to describe him. Said to an ambassador who had given that man alms, it can also close a door.

The Spanish sociologist **Jesús Ibáñez** (*Más allá de la sociología*, 1979) looks at both sides of a discourse. He works on what he calls the "función «conativa»" of language: the practical effect on the person who receives it (p. 323). We take that question from him. The rules below are ours, and he is not responsible for them.

*This page explains how to read the words quoted in this database. Since release 6.0.41 the database can keep the reasons that a document gives and, apart, a reading of what they do ([how](ARGUMENTS.md)). So far this covers only eight documents.*

## Three cases

### The document tells the effect

Pedro Coen, a Jewish pedlar of small wares, was tried by the Inquisition in 1753-54. According to the file, he had gone twice to ask the Spanish ambassador in England for alms. The second time, an Englishman told the ambassador to throw him out because he was a "picaron" (rogue), a Jew among Jews and a Christian among Christians. "Con esta noticia" (with this news), the ambassador ordered his servants to drive him out with sticks ([AHN, Inquisición, 3735, exp. 388](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/1682132)).

- **What the words say:** that he changes religion with his company.
- **What they do:** they get him thrown out. The document itself makes the link.

**How we keep it:** as something the document tells (`document_tells`), with its source. This trial has not been entered in that way yet. It is still a story told in a trial, and not a proven fact.

### The words themselves show it

In 1595 Francisco Hernández was accused of being a gitano and a vagrant. His side answered that he was not a gitano, "sino castellano español" (but a Spanish Castilian), and "en caso negado que fuera xitano" (even supposing, which is denied, that he were a gitano), he should not be punished without a crime ([ARCHV, Registro de Ejecutorias, caja 1794,35](https://pares.mcu.es/ParesBusquedas20/catalogo/description/6039424)).

- **What the words say:** that he is not a gitano, and has committed no crime.
- **What they do:** two things. First they deny that the name fits him. Then they deny that the name is enough to punish anybody. A record that said only "denies being a gitano" would lose the second.

**How we keep it:** as an inference (`words_show`), with the exact words, what speaks against it and what would disprove it. This one is in the database, and a person has accepted it. The second argument is a supposition, and must never be read as an admission.

### We cannot tell from the text alone

In 1761 Melchora Fernández Jiménez, a prisoner of the Inquisition, said that several people had ill-treated her, "asta darla de bofetadas, diciendola morisca" (even slapping her, calling her morisca) ([AHN, Inquisición, 3732, exp. 54](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3656641)).

- **What the words say:** that they call her morisca.
- **What they do:** we do not know. The word may be the reason for the blow, an excuse for it, or one more blow.

**How we keep it:** as an open question (`cannot_tell`), with what each reading has against it. This trial has not been entered in that way yet.

## What to ask of a quotation

1. **Who speaks, and to whom?** The same word is one thing to a neighbour and another to a judge.
2. **Who asked?** Many of these words are answers. An answer follows the question, and the question was chosen by whoever could ask. For Ibáñez, who follows Michel Foucault here, the judicial inquiry found its finished model in the Inquisition (1979, p. 115).
3. **Who wrote it down?** Between the speaker and us there is nearly always a clerk, and often a lawyer.
4. **Which name was chosen?** If a bricklayer from Ronda who is a gitano commits a crime, a newspaper can call him any of the three. Ibáñez noticed that the news of his time named "gitanos" but not "payos" (people who are not gitanos) (1979, p. 341, note 57). Ask also who goes without a name.
5. **What happened next?** A reply, a sentence or a blow shows that the words had an effect. An intention to persuade does not prove that anybody was persuaded.

## What the database shows today

- **Who says each name**, and whether they affirm it, deny it or only repeat it. When nobody noted this, the record says that it was assumed.
- **Some documents with their whole text**, so that a sentence can be read in its place.
- **In eight documents, the reasons given**: 398 of them, with who gives them, who chose the words, to whom, and which reason answers which. Fifteen readings say what some of them do. An AI proposed them and a person accepted them.

And what it does not show yet, outside those eight documents:

- **The question.** There is a way to mark that something was asked and to join each answer to it. Its first use is the [Días family, Castellón, 1739](../contributions/preguntas-respuestas-castellon-1739-01/report.md). No field says to whom somebody was speaking.
- **The hand.** The clerk of an event can be named, but nothing ties the clerk to the words.
- **The effect.** No field ties a word to what followed.

*Checked in release 6.0.41 (25 December 2026).*

**Since 27 December 2026** there is a place for three of these things, and so far only a few texts use it ([how](SAYINGS.md)):

- **To whom somebody speaks**, who asked, and who brought the idea up: the one who asked or the one who answered.
- **The hand:** who wrote the words down is kept apart from who said them.
- **The same event told by several voices**, each with its own words.

The effect of a word still has no field there.

**In release 6.0.92 (29 December 2026)** this is no longer a matter of a few texts: 7,333 texts are taken apart into 21,178 sayings, and 1,783 arguments are kept. The effect still has no field. A case where the document itself tells it is that of [Isabel de la Peña](../contributions/toledo-isabel-de-la-pena-1644-01/report.md) (Toledo, 1644): a maid calls a child "sobrina de la que estubo presa en la ynquisicion" (niece of the woman who was held by the Inquisition), a slap follows, and then a new arrest.

## What we do not do

- **We do not present an effect that we suppose as a fact.**
- **We do not let an AI settle what a text means.** An AI can propose a reading. Ibáñez held that no procedure of the kind a computer uses can produce the unity of a discourse: a person has to intuit it, and then test it (1979, p. 320).
- **We do not explain a silence by somebody's position alone.** If the document does not say it, we write that it does not say it.

What else we take from Ibáñez, and what we leave, is in [Authors and terms](AUTHORS_AND_TERMS.md).
