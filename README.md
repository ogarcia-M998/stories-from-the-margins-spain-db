# Stories from the Margins – Spain

**A research project and living database of marginalized communities and individuals in Spanish history**

This repository contains the ongoing work of documenting people, families, events, and networks belonging to historically marginalized groups in Spain, with a primary focus on the Early Modern period (extending into the Middle Ages and the contemporary era).

### Core communities currently prioritized
- Chuetas / Xuetes (Mallorca)
- Agotes / Cagotes
- Quincalleros and other itinerant metalworkers
- Mercheros
- Moriscos and crypto-Muslims
- Conversos and crypto-Jews
- Other groups marked by exclusion, “impure blood”, itinerancy, or stigma

### Project pillars

1. **Theoretical foundation**  
   We read each paper first with plain questions: who lived there and was treated as a member, what goods, trade or debts were at stake, who gained, and who wanted what. Then we try the questions of several authors. Michel Foucault is one of them, with power-knowledge, biopolitics, the production of the abnormal, and the rational/irrational – inside/outside dualities that solidify in modernity as mechanisms of control. The others include Ibáñez, Herzog, Agamben, Deleuze, Elias and Bourdieu. See the [theoretical framework](docs/THEORETICAL_FRAMEWORK.md).

2. **Structured database**  
   - People (with biographical data, group affiliations, places, sources)  
   - Events (especially those that produce or reinforce marginality)  
   - Genealogical and probabilistic links  
   - Detailed primary-source references  
   See [docs/SCHEMA.md](docs/SCHEMA.md) and the [diagram](docs/DIAGRAM.md).

3. **Methodology**  
   Systematic extraction from digitized primary sources (protocols, inquisitorial records, parish books, account books, etc.) using multi-agent AI workflows, followed by critical verification and structuring.

4. **Future goals**  
   - Interactive map and timeline visualization  
   - Open, queryable dataset  
   - Clear documentation of uncertainty and source criticism

### The database today: release 6.0.100

| | |
|---|---|
| People | 33,121 (30,847 with a name) |
| Events | 10,451 |
| Statements, each with its source | 210,942 |
| Sources | 5,719 |
| Passages copied from documents | 77,649 |
| Sums of money | 3,036 |

People appear with their full names, as the sources give them.

### What kind of database this is

An AI-assisted historical research corpus whose claims can be traced to their sources, assembled under human direction. Its records keep documentary references, transcriptions, interpretations, inferences and doubts, each marked as what it is. Programs check that it holds together and look for contradictions, and AI models compare some readings with a second one. **It has not been systematically verified against the original documents by independent human researchers.** It is meant for exploratory historical research and for finding sources. It is not a statistically representative sample of any population.

[How sure this is](docs/UNCERTAINTY.md) ([en español](docs/UNCERTAINTY.es.md)) says what the claims rest on, what a second reading found and which contradictions remain, with figures made again at each release.

**Read this before counting anything.**

- It is what we have read, not a sample of the past. A rise in one decade may be a rise in our reading.
- A group name is what somebody called somebody. It does not say what the person was, and a surname proves nothing.
- Documents were read, entered and summarised by AI models under human direction. No person has checked most of it. The fields `verification`, `evidence`, `assumed` and `derived` say how far each row can be trusted.
- Most statements have no transcription yet: 173,621 are linked to words copied from a source, and for 147,661 it has been judged that those words support them. How everything was read is counted in [docs/PROVENANCE.md](docs/PROVENANCE.md).
- Summaries are in Spanish. The labels of the codes are in Spanish and English.
- Coordinates come from an AI model and have not been checked.

### Repository structure

- `data/` → the database: one SQLite file, the same tables as JSON Lines, a graph, and a dictionary. Start with [data/README.md](data/README.md)
- `prompts/` → [complete instructions, for an AI model or a person](prompts/README.md), to find and add people, events, groups, places and sources
- `docs/` → [how the database is built and why](docs/SCHEMA.md), [how each thing is entered](docs/EXTRACTION_GUIDE.md), [what to do in doubt](docs/DECISION_RULES.md), [every field and code](docs/data-dictionary.md), a [diagram of every table, field and join](docs/DIAGRAM.md), also [in Spanish](docs/DIAGRAM.es.md), and the [theoretical framework](docs/THEORETICAL_FRAMEWORK.md) with its [authors and terms](docs/AUTHORS_AND_TERMS.md), both also [in Spanish](docs/THEORETICAL_FRAMEWORK.es.md). [What is missing and why](docs/BLANK_SPACES.md), also [in Spanish](docs/BLANK_SPACES.es.md). [What is asked of every text](docs/READING_PASS.md), also [in Spanish](docs/READING_PASS.es.md). [How to read a silence](docs/SILENCES.md), also [in Spanish](docs/SILENCES.es.md). [How novels, plays and songs are recorded](docs/WORKS.md), apart from real people and events, also [in Spanish](docs/WORKS.es.md). [Who says what, and whether they affirm it or deny it](docs/SAYINGS.md), also [in Spanish](docs/SAYINGS.es.md). [What a word says and what it does](docs/SAYING_AND_DOING.md), on how to read a quotation, also [in Spanish](docs/SAYING_AND_DOING.es.md)
- `tools/` → `find.py` looks things up in the database; `check_batch.py` checks new material; `no_worse.py` checks that a change loses nothing; `verify_release.py` checks that your copy is whole; `provenance.py` counts how everything was read; `diagram.py` draws every table and join; `uncertainty.py` says what each claim, person or event rests on; `anomalies.py` looks for contradictions in the whole database; `blind_sample.py` draws records to be read again; `check_places.py` compares coordinates with a gazetteer. They need only Python 3
- `pipeline/` → [the program that builds the database](pipeline/README.md), with its tests
- `releases/` → [what each release holds and the result of its checks](releases/README.md), for programs and for people
- How it is made and how far it can be repeated: [building a release](docs/BUILDING_A_RELEASE.md), [history of the schema](docs/SCHEMA_HISTORY.md), [how sure it is](docs/UNCERTAINTY.md), also [in Spanish](docs/UNCERTAINTY.es.md), [where the data comes from](docs/PROVENANCE.md), also [in Spanish](docs/PROVENANCE.es.md), [how AI models read, enter and correct](docs/AI_METHOD.md), also [in Spanish](docs/AI_METHOD.es.md)
- `contributions/` → [new material, waiting to be loaded](contributions/README.md), with a worked example
- [CONTRIBUTING.md](CONTRIBUTING.md) → how to correct or add something

### Add to the database

Two rules come before all others, for people and for AI models: **only ever for the better** (nothing here may be made worse, smaller, less readable or distorted), and **go to the document** (primary sources come before what others say about them). They are in [AGENTS.md](AGENTS.md).

Give this to any AI assistant that can read the repository, with your own subject in the brackets:

> Read AGENTS.md and prompts/full-prompt.md. Then find and enter new material about [the people called agotes in the valley of Baztán, 1550 to 1650]. Stop after [three] documents and show me the result of the check.

### Status
The design has passed through five rounds of critical review. The data keeps growing and has known gaps.

### License
[Creative Commons Attribution-NonCommercial 4.0 International](LICENSE) (CC BY-NC 4.0). You may share and adapt the data and texts of this project if you give credit, and **not for commercial purposes**. For commercial use, ask first by opening an issue.

Words copied from archives and books keep the terms of whoever holds them.

### Citation
If you use this work, please cite the repository and acknowledge the project “Stories from the Margins – Spain”, release 6.0.100. For a single fact, cite its source (archive reference and page) and its identifier `H-…`.
