# How to record who says what

*[En español](SAYINGS.es.md)*

A document may say "he is no gitano". Somebody says it, to somebody, about somebody, and denies it. This page explains how a text is broken down so that those four things stay apart.

*Óscar, the owner of the project, asked for this and approved it on 27 December 2026, after three trials with 22 texts. The first file is [dichos-y-declaraciones-01](../contributions/dichos-y-declaraciones-01/report.md).*

**This is a step of every new text**, of a document and of a literary work alike, and not a job for later. Every passage is taken apart, or left out with one of four reasons: [One pass over each text](READING_PASS.md#what-may-be-left-out-of-the-taking-apart).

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

It goes in the folder of the contribution, with its report. If a passage is not in the database, it goes in a batch of the same folder, and a literary work goes in `works.json` of the same folder. `python3 tools/check_pass.py --ids contributions/<folder>` prints the identifier that each passage, character and portrayal will be given: write those.

| Field of a text | Meaning |
| --- | --- |
| `key` | Never used again for another text |
| `passages` or `work_passages` | The passages of one document, or of one edition of a work |
| `readers` | How many readers broke it down separately before it was agreed. 1 is an honest answer |
| `reader`, `read_on`, `note_en` | Who signs, when, and what was hard or left out |
| `sayings`, `statements`, `stances`, `markers`, `interpretations`, `unknowns` | The parts |

### Sayings

A new saying begins when the voice, the listener or the force changes. Exactly one stands inside no other: the voice of the document or of the narrator, also when only the heading shows it (then it has no `words`). A saying needs content. "They threaten them", with no word of the threat, is a deed told.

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

"Not allowed" and "banned" are two things, because the documents keep them apart: judges looked for trades outside those that "les estaban permitidos" to the gitanos, and for things that "les estaban vedadas". What is banned is not allowed. What is not allowed is not always banned.
- `amount`: `all`, `some`, `one`, `several` or a number, when the words count the subject. "Many people" is `several`.
- `pieces`: when, where, how, with what, for what, except.
- `subject_ids`, `subject_group` (and the same for `object`): who they are in the database. The group is the one that **the words name**. It puts nobody in it.
- `subject_statement`, `object_statement`: another statement. "She never said that he is a baker."
- `ideas`: a short list of ideas (`thief`, `poor`, `outcast`…), each with the word as written. For finding how the same idea is said in many ways. The words are the document's, and the idea is ours: «gente tan perniciosa» is `harmful`. **Add `"against": true` if whoever denies the statement says the idea by denying it.** Usually the statement is the contrary of the idea: «no tuue dineros» denies "I had money", so its idea `poor` goes `{"idea": "poor", "word": "no tuue dineros", "against": true}`. The view then shows it as somebody who affirms that they were poor, and not as somebody who denies it. It is also so when the idea is the reason of the denial: "could not get by, being poor". In an order it is `true` if to forbid the thing is to ask for the idea. When somebody denies a statement, each of its ideas says `against`, true or false: the check asks for it. Example: [ten laws on the gitanos, 1499-1783](../contributions/dichos-leyes-gitanos-01/report.md).
- **Property is not an animal.** `property` is for people who are sold, given, returned, priced or listed among goods: «Deles quals dites dues sclaves ferem gracia e merce», a king giving away two girls. `beast_or_thing` is for people who are called an animal or a thing, or likened to one. Words that do both take both: «Ellos te vendieron como si fueses ovelha». A text that only mentions that sales exist takes neither. For those who are enslaved or captive the idea is nearly in the name itself, so leave it out when you compare what is said of them with what is said of others, and say so.
- **Low birth is not contempt, and not a group.** `low_born` is for words that name the low rank somebody was born into: «Yo soi humilde, es verdad», «gente baxa», «pechero», «villano». It does not matter whether the voice reproaches it or only says it. "Villano", "ruin" or "baxeza" said of a deed or a character keep the idea of that fault. Descent from Jews, Muslims or Black people is `tainted` or `clean_blood`, lack of means is `poor`, and only "not a hidalgo" is `noble`, denied. «Humilde» as a virtue or a courtesy takes none. Words that also despise take both ideas. If a denied statement takes the low birth for granted, write `"against": true`: «Nunca en humildes sugetos … haze su assiento virtudes grandes» does not deny that they are humble.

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

#### How a question was met

Whoever asks holds power over what can be said, and people meet that in several ways. Juan, a French beggar tried in Toledo, three times gives the court no answer to what it asks: once it is taken for madness, once for disobedience and once for malice. So each question that you look at gets a row in `replies`, a field of the text:

`{"question": "y3", "answer": "y4", "met": "beside", "told_by": "text", "words": "no respondio cosa a proposito"}`

One row for each question and each answer to it. **A silence has a question and no answer.** Judge the main thing that was asked. `met` is the first of these that fits:

| `met` | The text shows that… |
| --- | --- |
| `not_told` | there is no reply here, and nothing says that they stayed quiet. It is no silence of theirs |
| `silent` | they said nothing, with no word of will or of ability |
| `wont_say` | they do not want to answer |
| `cannot_say` | they do not know, or are not able |
| `beside` | they say something, and what was asked is still not given |
| `answered` | what was asked is given, also if the judge does not believe it |

- **If the document never writes the question** («no quiso decir su nombre»), do not make a saying of it, because those words are the clerk's about the reply. Leave `question` out and write `asked_en`, what was asked as far as the words show ("her name"), and `asked`, who was asked, with `asked_id` if they are in the database. `asker` is for who asked, if the text says so.
- `told_by`: `text` if the clerk, a witness, the judge or the person's own reported words say how it was met («calló», «no quiso», «no sabe»). Then `words` has those words. `reader` if only you see it, by setting the reply beside the question. That the clerk calls a reply beside the point, and that we do, are two things.
- **What the judge made of it** goes in the stance of the judge, or in `note_en`, and never in `met`.
- A question without a row has not been looked at. **A reply that asks a question back** has no code of its own. The first was found on 29 December 2026 in Cervantes, *El retablo de las maravillas*: «¿Véisle vos, Castrado?», «Pues ¿no le había de ver?». Its words only ask, so its stance is `questions`. What it lets understand, here that he does see him, goes in an interpretation with its sureness. `met` is judged by that: `answered` here, or `beside` if it leaves the thing open.

*Tried on 27 December 2026 on ten questions, by two readers apart: they gave the same `met` in all ten, and the same `told_by` in nine. Both readers were the same AI and the cases were chosen, so this is weak evidence. `not_told` had no case.*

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

### The name of each voice

A reader names a speaker as the document lets them ("whoever petitions for the man who bought Catalina"), and other tables name them in Spanish. So that a list or a page can show them, a file may have `voices`, beside `texts` or without it:

`{"source": "F-…", "speaker": "Catalina", "name_es": "Catalina González", "name_en": "Catalina González", "stands": "own", "year": 1632, "through_es": "en el escrito de quien la compró", "through_en": "in the petition of the man who bought her"}`

- `speaker` is the name as `v_words_said` has it, letter by letter, in one document (`source`) or one literary work (`work`). It stays where it is. **Never show a vaguer name than the document gives.**
- `stands`: `own` if one of those whom the document or the work sets apart speaks, or their husband, wife or child; `for_them` if somebody speaks for them because it is their task, such as an attorney; `other`; `unclear`. It says who speaks, and puts nobody in a group: whoever answers that they are no gitano is an own voice too.
- **A voice may speak of several groups and stand on another side for each.** The Christian captives of a document of 1530 speak of Muslims: `own` for the captives, `other` for the Muslims. `stands` is one value for the whole document, so say the rest in `sides`, one row for each group: `{"source": "F-…", "speaker": "…", "group": "REL.MUSLIM", "stands": "other", "why_en": "They are Christian captives, and speak of those who hold them"}`. The check names each voice of your texts that speaks of more than one group and has no sides. In the view, `stands_here` is the side for the group of that phrase, and `side_judged` says whether a reader judged it or it only repeats `stands`.
- `through`: whose text carries the words to us, if it is not their own. For a literary work leave it out: the view gives the author, because every voice of a novel is the work of whoever wrote it.
- `year` is that of the words. Leave it out if the passage does not give it. It is **not** the year of the modern edition that copies them (Michel, 1847, prints words of 1517), nor the year in which the volume or the file begins (a register of 1530 to 1536 holds a petition of 1533). For somebody who speaks in several dated passages, put the earliest. If the passages are centuries apart, leave it out.

A voice without a row has an empty name in the view: nobody has looked at it yet. First file: [voces-de-la-red-01](../contributions/voces-de-la-red-01/report.md).

### Who the voice is

A file may have `voice_people`, which joins a voice to a person, a body or a character that already has a record:

`{"source": "F-…", "speaker": "Catalina", "id": "P-…", "how": "is"}`

- `how`: `is`; `one_of`, if several speak together and this is one of them; `through`, whoever carries the words because it is their task, such as an attorney; `for`, the one in whose name the voice speaks.
- «Daniel» and «Daniel Morton» are two voices and one character. What is known of the character is kept once, and both share it.
- Leave out a voice that is nobody in particular, such as a narrator, and one that is doubtful. Say in the report why. A shared name is not enough: they must be the same person in the same document or work, or the law or the book must name its author. First file: [gente-de-las-voces-01](../contributions/gente-de-las-voces-01/report.md).

### Sex, rank and living

A file may have `profiles`: one for each character, or for each voice that is no character.

`{"source": "F-…", "speaker": "Catalina", "sex": "female", "rank": "enslaved", "living": "slave_work", "end": {"rank": "freed", "living": "not_stated"}, "words": {"rank": "…"}}`

- For a character, give `"character": "CH-…"` instead of the speaker, and leave out `sex`, which is on its record.
- **Exactly one code from each list**, and the lists say what each means: `profile_sex`, `profile_rank`, `profile_living`. If two ranks fit, take the first in the order of the list. If somebody lives from several things, take the one that the text shows them living from most, and show it in `words`. `mixed` is only for a group.
- Judge only from what the text shows. **A surname, a way of speaking or the name of a group never gives a rank or a living.** Neither does an insult: to be called whore, thief or witch is not to live from it. `not_stated` is a good answer. `no_rank` and `no_living` are for whoever is no person: a city, a narrator, God.
- `end` is only for somebody who changes in the story, or who turns out to be somebody else. The first codes are then for how they first appear.
- `words`: the exact words that show it. Without them, the value rests on our summary.
- In a document this belongs to the voice in that document, and not to the person: the same person may be enslaved in one document and free in another.

### What a reader judges

A file may have `judgements`. These are ours, and not facts of the text:

`{"record": "SC-…", "matter": "favour", "reading_1": "good", "reading_2": "neither", "settled": "good", "why_en": "She is defended from a charge"}`

- `power`, of a phrase: what the speaker is to those spoken of, in the act of saying it. The first code of `judgement_power` that fits.
- `favour`, of a phrase: whether these words, in this place, favour those spoken of. **It is not judged from the word alone, nor as we would see it today.** To deny a charge is in favour. Mockery counts by what is meant.
- `treated`, of a character: how the work as a whole treats them, by what happens and what the narrator confirms. What other characters say is not enough: that stays in the phrases. It needs `covers`: `whole`, or `part` if the work was not read whole.
- `favour` and `treated` need two readings, the second made without seeing the first. If they differ, both are kept, with `settled` and the reason.
- `words` goes only with a claim, an event or an argument, which may keep several phrases.

### Under which group a phrase is shown

Many phrases speak of somebody and name no group: «declaramos al dicho diego moreno por onbre libre». `subject_group` stays empty, because it is for what the words name. So that the phrase can still be found, a file may have `placed`:

`{"record": "SC-…", "words": "…", "group": "ORI.NEGRO", "about": "person"}`

- `record` and `words` are those of a row of `v_words_said`, letter by letter. The view gives the group in `shown_under`.
- `about`: `group`, also for what is tied to it, such as its goods or what is done to it; `these`, several people; `person`. **What is said of one person is not said of the group.**
- **A phrase whose words name the group needs its row too**, with `about`: «Juan Perez su esclavo» names a group and speaks of one person. Until somebody judges it, `about` is empty in the view, and nobody should count it as said of the group. The check writes the row for each one, and you choose.
- It is for showing and finding, and puts nobody in a group. If it is not clear where a phrase goes, leave it out. First file: [red-de-palabras-02](../contributions/red-de-palabras-02/report.md).

### Interpretations

`says_en`, `why_en`, and `sure`: 1 a guess, 2 likely, 3 almost sure. They are proposals until a person accepts them.

If somebody answers a rule, add `rule_en` (which rule), `words` and `response`. Four of the answers come from Jesús Ibáñez, whose names are kept beside ours in `v_answers_to_rules`:

| `response` | What they do | Ibáñez |
| --- | --- | --- |
| `accepts` | Leave the rule standing: obey, say that it does not reach them, beg for mercy | conversa |
| `honours_not_applied` | Say that the order is respected, and that it is not to be carried out here, for whatever reason | no name |
| `refuses` | Do not comply, or turn its values round, without honouring it | perversa |
| `questions_ground` | Attack its reason, or the right to make it | subversiva |
| `shows_impossible` | Show that nobody can obey it, or that obeying leaves one guilty anyway | reversiva |
| `cannot_tell` | They answer, and it is not clear how | |

The names are those of his text of 1994 (*Por una sociología de la vida cotidiana*, pp. 243-248), where the perverse answer turns upside down what the law dictates. **In 1979 he divides them otherwise** (*Más allá de la sociología*, p. 205, read on the scan): «subversión» tries to abolish the law, and can be «irónica», when it asks, or «humorística», when it binds itself wholly to the law to show that it cannot be applied. «Perversión» is there «un juego con la ley, haciéndola dar un rodeo, estirándola», and it needs the law to remain. So `refuses` is not his only «perversa», and the names in the view are a help for whoever reads him, not a verdict on an answer.

**`accepts` joins positions that are not alike**, so `how` says which. It is a list, because one answer can do two things: «era pecado […] más que non era heregía» makes the fault small and says that the rule on heresy does not reach it.

| `how` | What they do | Example |
| --- | --- | --- |
| `carries_out` | Do what the rule orders, or help to | The alcalde of Legorreta, who expels the agotes |
| `asks_mercy` | Ask for mercy, permission or an exception, or make the fault small | «usaran con ella de mysericordia» |
| `outside_it` | Say that the rule does not reach this person or this deed | «no hera xitano sino castellano» |
| `other` | None of these | |

Two readers gave the same `how` in 7 of 8, and the same `response` in all ten.

**An order can be honoured and not carried out.** On 16 March 1651 the corregidor of Berlanga kisses a commission against gitanos, puts it on his head, and says that «en quanto a su cumplimiento no a lugar», because a certificate had narrowed the commission to Caracena. That is neither obeying nor refusing: `honours_not_applied`. He may be right about how far it reached: the value says nothing on that. If he denies that a body had the power, that is also a row of `institution_powers`, resting on the same words. It is one thing kept twice: count one of the two.

"He is no gitano" is a stance on a name, and may also be an answer to a rule (`outside_it`). Those are the same words too, and never two denials.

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

Seventeen tables: `saying_texts`, `sayings`, `saying_roles`, `statements`, `stances`, `stance_records`, `stance_markers`, `idea_words`, `interpretations`, `question_replies`, `voices`, `voice_sides`, `voice_people`, `profiles`, `judgements`, `phrase_groups` and `unknowns`. A key becomes an identifier. Ten views:

- `v_stances`: the easiest way in. Who, inside whose saying, says yes or no to what, with the words.
- `v_statement_voices`: the statements on which there is more than one stance.
- `v_questions_answers`: each thing said in an answer, beside its question. `brought_by_asker` is 1 if whoever asked had already said it.
- `v_questions_met`: how each question was met, silences too, with who asks whom and the words of both.
- `v_answers_to_rules`: how rules are answered.
- `v_tellings`: each voice that tells an event, with its words. `texts` is how many texts tell it.
- `v_kept_twice`: every argument and every portrayal, with the number of stances that rest on the same words. To count what is said, take these or the stances, never both.
- `v_idea_words`: the words used for each idea, and of whom. Its stance is towards the statement: read it with `against`, or take `v_words_said`, which has already turned it round.
- `v_voices`: one row for each voice, with who it is, sex, rank and living.
- `v_characters_shown`: one row for each character, with how the work treats them and, apart, how many phrases favour them.

A character of a novel has an identifier that begins with `CH-`, and is nobody real. Keep them apart in any figure: `edition_id` is filled for works and `source_id` for documents.

## How to add a file

    python3 tools/check_sayings.py --show contributions/<area>-<topic>-NN

It must report 0 errors. `--show` prints each text in plain lines: read them beside the words. The program cannot tell whether a voice is right, and that is where the trial readers failed most: in two texts both gave words to the wrong person.

**A value that was put wrong is changed where it is**, in the file that gave it, and `corrections` in the same file keeps the earlier one: `{"table": "voice", "id": "VO-…", "field": "stands", "before": "for_them", "after": "own", "reason_es": "…", "on": "2026-12-27"}`. The same goes for `profile` (`PF-…`) and `judgement` (`JD-…`). For the idea of a trait (`trait_ideas`): `"table": "trait"`, the `id` of its record (`PO-…`, `AG-…`), its `words`, `"field": "idea"`, and the idea before and after. With no idea after, the entry goes from `trait_ideas`. The check compares both with the file.

**One thing is said in one folder.** A document may be read in several folders. Then each voice, with its side, its person, its profile and its judgements, goes in one of them only, and a passage is taken apart in one or left out in one, never both. The check compares the folder with all the others and names both when they clash. `python3 tools/check_together.py` looks at all of them at once.

## What is not here yet

- **The order that is itself an event.** A royal letter does not tell the order: it gives it. No field ties a saying to the event that it carries out.
- **More interrogations.** Who asked has been tried on five texts, in [dichos-interrogatorios-01](../contributions/dichos-interrogatorios-01/report.md). Two readers tied the same 14 answers to the same questions.
- **What moves between people** (goods, people, messages). Two readers agreed in 6 texts of 20, so the rule has to be written again.
- **Most of the database.** Until 28 December 2026 only texts chosen for a trial or a question were broken down. Every new text is broken down when it is entered. `v_passages_apart` says how much is done of each text. Counts from these tables say nothing about the rest.
