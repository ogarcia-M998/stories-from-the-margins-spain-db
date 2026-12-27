# How to record who says what

*[En español](SAYINGS.es.md)*

A paper may say "he is no gitano". Somebody says it, to somebody, about somebody, and denies it. This page explains how a text is broken down so that those four things stay apart.

*Óscar, the owner of the project, asked for this and approved it on 27 December 2026, after three trials with 22 texts. The first file is [dichos-y-declaraciones-01](../contributions/dichos-y-declaraciones-01/report.md).*

## The parts

| Part | What it is | In "el dicho Francisco Hernandez no hera xitano" |
| --- | --- | --- |
| **Saying** | Somebody says something to somebody. It can stand inside another | The lawyer speaks to the judge, inside a royal letter |
| **Statement** | One thing that can be said, apart from who says it and from yes or no | Francisco Hernandez / is / xitano |
| **Stance** | What a saying does with a statement, with the exact words | The lawyer **denies** it: «no hera xitano» |
| **Marker** | A word that weakens or strengthens a stance | «en caso negado»: contrary to fact |
| **Interpretation** | What a reader infers and the words do not say. Signed | He leaves the law standing: he says that it does not reach him |
| **Unknown** | What the text leaves unanswered, and why | Whether it also says «español»: undecided |

## Eight rules

1. **None of this is a claim of the database.** These tables read again words that are already there. No figure adds them to `claims`. If a stance and a claim say the same from the same words, `claim` joins them, and they are one thing said once.
2. **A statement is not true for being here.** It is only something that somebody can affirm, deny, ask or order.
3. **The main denial goes in the stance, and nowhere else.** "Nobody was there" is *some were there*, denied. "Not all" is *all*, denied. This holds only if the people and the deed are the same: "none of the witnesses" does not deny "some of the accused". Denials inside a word or a phrase stay in the statement: "without a licence", "refuse", "ceased".
4. **An order is not affirmed.** What a speaker orders or asks for is `calls_for`. What a speaker orders not to be done is `forbids`. These two direct somebody: they say nothing about whether it is so. "Release him, although he is guilty" calls for the release and affirms the guilt.
5. **Nothing inferred is a stance.** Irony, a hint, a link that no word marks: `interpretations`.
6. **Every stance shows its words**, letter by letter, from a passage that is in the database.
7. **A gap is noted.** `not_stated`, `illegible`, `undecided` and `not_read` are four different things.
8. **How somebody answers a rule belongs to those words, and never to the person.**

## `sayings.json`

It goes in the folder of the contribution, with its report. If a passage is not in the database, it goes in a batch of the same folder.

| Field of a text | Meaning |
| --- | --- |
| `key` | Never used again for another text |
| `passages` or `work_passages` | The passages of one document, or of one edition of a work |
| `readers` | How many readers broke it down separately before it was agreed. 1 is an honest answer |
| `reader`, `read_on`, `note_en` | Who signs, when, and what was hard or left out |
| `sayings`, `statements`, `stances`, `markers`, `interpretations`, `unknowns` | The parts |

### Sayings

A new saying begins when the voice, the listener or the force changes. Exactly one stands inside no other: the voice of the paper or of the narrator, also when only the heading shows it (then it has no `words`). A saying needs content. "They threaten them", with no word of the threat, is a deed told.

- `force`: `tells`, `asks`, `orders`, `requests`, `promises`, `threatens`, `exclaims`. An accusation or an answer is `tells`.
- `roles`: `speaker`, `composer` (made the words), `writer` (wrote them down), `for_whom`, `addressee`. `id` leads to a person or a character. If nobody is named, write "not named".
- `obtained`: how the words were got: `confession` (somebody accused is made to speak of themself), `inquiry` (a witness), `examination` (what somebody knows or does is tested), `unasked`, `not_stated`. Once in each text, on the first saying of the person whose words were got. An order or a poem has none.
- `answers`: the key of the saying that this one answers. See [Questions and answers](#questions-and-answers).
- `voice`: `yo`, `we_group`, `we_office` (the we of a king or a court), `nobody`.

### Statements

`subject`, `relation` and `object`, in English. Names, and words that class people (gitano, agote, negre), stay as written. One statement for each verb or quality. Two words for one deed make one; two deeds make two.

| `kind` | Test, in this order | |
| --- | --- | --- |
| `called` | The words say what name somebody has, uses or is given: "se dizen Egipçianas", "si te llamaras Camborio" | is |
| `classed` | Somebody is put in a kind of people: a people, a faith, an estate, a colour. "No hera xitano", "ni legítimo Camborio" | is |
| `becomes` | Turns into, starts or stops | does |
| `undergoes` | Something happens to the subject | does |
| `acts` | The subject does, says or behaves | does |
| `tied` | Placed with respect to somebody or something: son of, lives in, holds an office, is a member of a confraternity | is |
| `like` | How the subject is: a quality, a condition, a state of mind | is |
| `link` | Joins two statements | |
| `unclear` | None fits, or two fit equally | |

- `holds`: one answer, the first that the words show, in this order. If they show a second one, it goes in `pieces`.
  1. `by_nature`: a trait or a deed presented as born, inseparable or destined: "nacieron en el mundo para ser ladrones".
  2. How often: `once`, `often`. "They steal by night" is `often`, and not `by_nature`: a habit is not a trait of birth.
  3. How long: `for_now`, `lasting`. If the text gives an end ("until today, when she confesses it"), it is `for_now`. Descent is `lasting`: from a person or a family it is `tied`, and from a people ("de raza de agotes") it is `classed`.
  4. `not_said`: none of them, or you would have to argue for it. "Never" belongs to the denial, and says nothing here.
- `norm`: only if the text *tells* of a rule. An order that somebody gives needs none.

| `norm` | The text tells that… | Denied |
| --- | --- | --- |
| `must` | it is a duty | need not |
| `may` | it is allowed: "permitido hera a qualquiera persona el andar por el rreyno" | not allowed, and nobody says whether there is a ban |
| `banned` | there is an express ban: "prohibido", "vedado", "que ninguno sea osado" | there is no such ban |
| `power` | it holds in law if they do it | it has no effect: "el clerigo no podia declinar" |
| `can` | they are able to | unable |

"Not allowed" and "banned" are two things, because the papers keep them apart: judges looked for trades outside those that "les estaban permitidos" to the gitanos, and for things that "les estaban vedadas". What is banned is not allowed. What is not allowed is not always banned.
- `amount`: `all`, `some`, `one`, `several` or a number, when the words count the subject. "Many people" is `several`.
- `pieces`: when, where, how, with what, for what, except.
- `subject_ids`, `subject_group` (and the same for `object`): who they are in the database. The group is the one that **the words name**. It puts nobody in it.
- `subject_statement`, `object_statement`: another statement. "She never said that he is a baker."
- `ideas`: a short list of ideas (`thief`, `poor`, `outcast`…), each with the word as written. For finding how the same idea is said in many ways. The words are the document's, and the idea is ours: «gente tan perniciosa» is `harmful`. Example: [ten laws on the gitanos, 1499-1783](../contributions/dichos-leyes-gitanos-01/report.md).

**Equal parts make one statement**, so whoever affirms it and whoever denies it meet there. A statement belongs to its document, unless it speaks of somebody identified and says something that can be compared. Statements that are nearly alike are not joined: a reader decides that.

### Links

A link is a statement with two ends, `from` and `to`, and needs a stance like any other. `from_denied` and `to_denied` say which end is taken as denied. An end that the text asks for is `?`. Relations: `reason_for`, `even_if`, `instead_of`, `follows`, `contradicts`, `explains`, `example_of`, `more_exact_than`, `compares`, `condition_for`, `purpose_of`, `contrasts`, `fulfils`.

- "Not A but B": B `instead_of` A, with A denied.
- "They did nothing wrong, except that…": the first is denied, what is excepted is affirmed, and `contrasts` joins them.
- "If A, then B": three things. The tie `condition_for` is affirmed. A is `conditional`, and so is B, which means that the speaker says neither yes nor no to them. The condition is written without its denial: "if he does not appear" is *he appears*, `conditional`, and `from_denied` in the link.

### Stances and markers

`affirms`, `denies`, `conditional`, `questions`, `leaves_open`, `calls_for`, `forbids`. The outer voice takes no stance on what another says unless its words do.

A marker has an `effect` (`weakens`, `strengthens`, `hearsay`, `contrary_to_fact`) and says which stances it reaches, `stated` or `open`.

**"If" has several uses**, and `conditional` is never a suspicion or an admission:

| Words | How it is recorded |
| --- | --- |
| Open: "si sauen que lo a descubierto le an de matar" | Both ends `conditional`, the tie affirmed |
| An order that hangs on an "if": «hallandoles transgressores […] les impusiessen las penas» | The condition is `conditional`, the order keeps `calls_for`, and the tie is affirmed |
| In form an order, in sense an "if": "haced á uno un beneficio, y teneis á su tribu" | Like the open one |
| Against the fact: "si te llamaras Camborio, hubieras hecho una fuente" | The same, with the marker `contrary_to_fact` |
| Even if: "en caso negado que fuera xitano no por esso abia de ser castigado" | He is xitano: `conditional`. The tie is `even_if`. The second half does not hang on the first, so it keeps its own stance: here, denied |
| It already happens: "sy aquellos que gelo demandan no gelo dan amenazan e desafían" | The condition `conditional`. The threats are told as fact: affirmed |

**An order can do three things:**

| What it does | How it is recorded |
| --- | --- |
| Makes a rule: those who come to Guipúzcoa, "que fueran hombres hixosdalgo" | `calls_for`, on what they must be or do |
| Enforces a duty already told: "s'en deu fer Justicia summaria", and then "façau prompte Justicia" | Two statements: the duty, `must` and affirmed; the order, `calls_for` |
| Directs one act: "comparecerá ante el Juzgado" | `calls_for`, `once`, with no `norm` |

If somebody else tells the order and does not give it, there are two ways. With the words of whoever ordered, it is a saying inside another. Without them, it is a rule that is told: `must` or `banned`.

**A name used in passing is a stance of its own.** In «lo dit negre es tant pobre» the king says that the man is poor, and only repeats that he is called negre: `hearsay`. **An explanation in brackets** belongs to whoever tells or writes it. **"Se dizen", "llamado"**: who gives the name is `undecided`.

### Questions and answers

In an interrogation, whoever asks decides what is spoken of. So the question is kept apart from the answer:

- **Each question is a saying** (`asks`), and each answer is another (`tells`), both inside the voice of the clerk. The answer says in `answers` which question it answers. Several questions in a row, with one answer after them, are one saying. Pressing somebody ("fuele dicho que no es verisimil…") is `tells`, and what they say to it also `answers` it.
- **Yes or no: one statement, with two stances.** «Preguntado si es christiano. Dixo que es christiano»: *he is christiano* is `questions` for the judge and `affirms` for him. «Dixo que non»: `denies`, with those words. So it shows that the judge brought the idea, and not he.
- **An open question** ("how long", "who") has `?` in the place asked for. The answer is a statement of its own, with that place filled.
- **A short yes with more behind it** ("he is baptised, and it was twelve years ago in Seville"): one statement for the yes, which meets the question, and another for what is added.
- **An order to find out** ("let them see whether they speak gerigonza") asks too: `calls_for` on the finding out, and `questions` on each thing. Nobody has said that it is so.
- **"It is not likely that…"** is `denies`, with a marker that `weakens`.
- **What a question takes for granted** is no stance of whoever asks. "How long did she hold the law of the moros to be good?" takes for granted that she did. If it matters, write an interpretation about the question.
- **If the question is not in the text** ("a la primera pregunta dixo…"), leave `answers` out, and note as unknown what was asked, `not_read`.

### What is already kept elsewhere

The same words may already be in another table. They are tied, and nothing is said twice:

| Field of a stance | What it names | When |
| --- | --- | --- |
| `claim` | A claim, `H-…` | It rests on the same words and says the same |
| `same_as` | Arguments (`AG-…`) and portrayals in literary works (`PO-…`) | They rest on the same words. One of them often has several stances, because it was kept as one sentence |
| `tells` | Events, `E-…` | This voice tells that event: its deed, or a part of it. Not for an order that is itself the event |

- **The program looks for what is already there.** For each argument or portrayal with words in the passages, it prints a note until a stance is tied to it, or `left_apart` names it with the reason (`{"id": "AG-…", "why_en": "…"}`). It also prints a note if a trait of the portrayal is in none of the stances, or if a trait that was kept as denied is denied by none.
- **Two accounts of one deed stay two.** Each keeps its own statement, in its own words, and both tell the same event. Example: a priest buried a vaquero in La Espina in 1774. In the lawsuit of 1776 he acts "contraviniendo á esa costumbre". In an article of 1925 he "señaló […] sepultura de hidalgo". The deed is one, and one voice tells a fault and the other an honour ([dichos-relatos-01](../contributions/dichos-relatos-01/report.md)).
- **If it is not sure that two texts tell the same deed**, tie them only if the event as described takes in both, and note the doubt as an unknown.

### Ideas for traits that are kept elsewhere

The database already keeps traits said of a group: `group_attributes`, and the attributes of `portrayals`. A file may put each one under an idea, in `trait_ideas`, beside `texts` or without it: `{"record": "AG-…", "words": "…", "idea": "honest", "against": true}`. `words` are those of the trait, as kept. `against` is for a trait that says the contrary of the idea: "non biven linpiamente", under `honest`. The trait stays where it is, and a trait that fits no idea is left without one.

The view `v_words_said` puts these beside the words of the texts broken down: who says what of whom, under which idea, and whether they say yes or no. It is the network of words of each group.

### Interpretations

`says_en`, `why_en`, and `sure`: 1 a guess, 2 likely, 3 almost sure. They are proposals until a person accepts them.

If somebody answers a rule, add `rule_en` (which rule), `words` and `response`. The four answers come from Jesús Ibáñez, whose names are kept beside ours in `v_answers_to_rules`:

| `response` | What they do | Ibáñez |
| --- | --- | --- |
| `accepts` | Leave the rule standing: obey, say that it does not reach them, beg for mercy | conversa |
| `refuses` | Do not comply, or turn its values round | perversa |
| `questions_ground` | Attack its reason, or the right to make it | subversiva |
| `shows_impossible` | Show that nobody can obey it, or that obeying leaves one guilty anyway | reversiva |
| `cannot_tell` | They answer, and it is not clear how | |

Using a rule in one's own favour is not an answer to it: that goes in `rules_invoked`, in the batch.

## When a text leaves something open

**The database never decides what the source leaves uncertain.** That somebody said or thought a thing does not make it so, and what a passage hints at is not something that it says. Ask four questions, in this order:

| Question | Where it goes |
| --- | --- |
| What do the words say? | A statement and a stance |
| Who says, thinks or reports it? | The saying, its roles, and `hearsay` |
| What do we think that it means? | An interpretation, signed, with how sure and why |
| What can nobody settle from here? | An unknown, `undecided` |

- **One doubtful passage is one piece of evidence.** Never write a stance for each possible reading. Write one that all the readings share, note what is open, and put the best reading in an interpretation.
- **If it is not clear who is meant**, the subject says so, and no group or identifier is filled.
- **"How sure" is about our reading, never about the source.** `why_en` also says what speaks against it.
- **Look at the rest of the document before leaving something open**, and cite the passage that helps.

Five cases:

| Words | What is recorded |
| --- | --- |
| Garcés, 1626: «[…] diciendo tienen entre ellos por raçón de estado y pacto no descubrir los delitos» | Garcés affirms that there is a pact. Whether he passes on the words of others is `undecided`: there is a gap before «diciendo». It is not entered as a statement of the gitanos |
| The same: «no an de decir la verdad» | One statement, whose subject is "those who will not tell the truth". Who they are is `undecided`. That they are the gitanos who know the case is an interpretation (2) |
| Jovellanos: «no serán jamás merecedoras de la mano de un rústico labriego» | The judgement, as his words give it. Two interpretations: he is being ironic (3), and he aims at the farmers (2). One can accept the first and not the second |
| Úbeda, 1915: «siendo su aspecto bueno y no pareciendo gitano» | Two statements. That the court links them is an interpretation (2). One notice does not show how a court thinks |
| The Caribs, 1602: «pensando que era mulato» | They thought it: affirmed. He was one: `leaves_open`. That he was not is an interpretation (2), which rests on another passage: «por ser muy moreno le dexaron entendiendo ser mulato» |

**Not every doubt deserves the same work.** If the words and the voice are clear, record them and go on. If a doubt changes what the passage means, add the unknown and the best reading. If it changes somebody's group, their legal standing, an accusation or what happened, say so in the report, so that a person who knows the period can look at it.

## In the database

Ten tables: `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words`, `interpretations` and `unknowns`. A key becomes an identifier. Seven views:

- `v_stances`: the easiest way in. Who, inside whose saying, says yes or no to what, with the words.
- `v_statement_voices`: the statements on which there is more than one stance.
- `v_questions_answers`: each thing said in an answer, beside its question. `brought_by_asker` is 1 if whoever asked had already said it.
- `v_answers_to_rules`: how rules are answered.
- `v_tellings`: each voice that tells an event, with its words. `texts` is how many texts tell it.
- `v_kept_twice`: every argument and every portrayal, with the number of stances that rest on the same words. To count what is said, take these or the stances, never both.
- `v_idea_words`: the words used for each idea, and of whom.

A character of a novel has an identifier that begins with `CH-`, and is nobody real. Keep them apart in any figure: `edition_id` is filled for works and `source_id` for documents.

## How to add a file

    python3 tools/check_sayings.py --show contributions/<area>-<topic>-NN

It must report 0 errors. `--show` prints each text in plain lines: read them beside the words. The program cannot tell whether a voice is right, and that is where the trial readers failed most: in two texts both gave words to the wrong person.

## What is not here yet

- **The order that is itself an event.** A royal letter does not tell the order: it gives it. No field ties a saying to the event that it carries out.
- **More interrogations.** Who asked has been tried on five texts, in [dichos-interrogatorios-01](../contributions/dichos-interrogatorios-01/report.md). Two readers tied the same 14 answers to the same questions.
- **What moves between people** (goods, people, messages). Two readers agreed in 6 texts of 20, so the rule has to be written again.
- **Most of the database.** Only the trial texts are broken down. Counts from these tables say nothing about the rest.
