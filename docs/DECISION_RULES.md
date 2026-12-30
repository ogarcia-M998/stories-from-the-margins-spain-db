# When you doubt between two ways: decision rules

> **In this repository**, new material goes in a folder of `contributions/`, is checked with `tools/check_batch.py`, and is loaded by whoever keeps the database. `tools/build.py`, `tools/correct.py` and `data/decisions/` belong to the working files: to correct or join what is already here, use `corrections` in your batch, or open an issue. Start with the [full prompt](../prompts/full-prompt.md).

These are the forks where two careful people entered the same document differently. Follow the rule even if you would have chosen otherwise: agreement matters more than elegance.

| The doubt | Rule |
|---|---|
| Claim or event? | If it has participants with different parts, or changes something for others, it is an event. Births, marriages, deaths, trades and stays are claims |
| One event or several? | One for each decision or day that the source separates. An arrest, a sentence and an appeal are three, joined by `part_of` or `follows` |
| Several notices in one issue of a gazette | One event for each notice, with its own court. People wanted by two courts are not in one case because they were printed on the same day |
| Which date does a trial have? | The one of the step you are entering. The whole trial, if you need it: `date` and `date_end` |
| `accused` or `convicted`? | `convicted` only if you have seen the ruling, or somebody reports it. The offence goes with that role |
| Complaint: `alleged` or `charged`? | `charged` once it is lodged with a judge. Before that, `alleged` |
| The court states a fact about a person | `recorded` if it is its own act; `ruled` if it declares it proven; `alleged` if it repeats somebody |
| `outcomes` or `penalties`? | How it ended: outcome. What was imposed: penalty. A fine is a penalty, and its sum goes in `amount`; add `money` only if somebody paid it or owes it |
| Reconciled by the Inquisition | Outcome `reconciled`. Sambenito, prison and confiscation are penalties |
| Ordered or done? | `ordered` unless a source says that it was done |
| Wanted by a court, never found | Event with subtype `requisitoria`, `place_role: decided`, for the court. Where they were sought: `was_in` with `presence: sought_in` |
| `resides_in`, `vecino_of` or `was_in`? | "Vecino de": `vecino_of`. Lives there or has a house: `resides_in`. Anything else: `was_in` with `presence` |
| Only a town after the name ("Juan Núñez, de Ocaña") | `vecino_of` for a free adult. It is a domicile, not a presence. Never `resides_in` with the day of the document |
| The text shows that they were there and does not say it | In an event: `presence: present` on `takes_part_in`. Otherwise `was_in` or `resides_in`, `modality: deduced`, `basis: inferred`, with `probability` and `arguments` |
| Tried by a court: were they at its seat? | Only if the text brings them there: a hearing, a prison, a sentence heard. Then `presence: present`. A notice that looks for them never does |
| Two documents tell one journey differently | The same `journey`, each with its own numbers and source: the program draws one line for each |
| Sent to the galleys or to a presidio | Penalty with `places` and `place_sense: sent_to`. If a source finds them there: also `stays_in` |
| Order of stops not told | Leave `sequence` out. The order of the lines on the page is not an order in time |
| Decided in one town for another | `place` with `place_role: decided` for the seat, and `places_affected` for where it fell. Never only the seat |
| Two possible places | `places` with both, and in `value` the words that hold for either ("Lima o Cuzco"). Never choose |
| Somebody is called gitano, and is a gypsy blacksmith | `group` with the word in `term`, and `occupation` with the word of the trade. Two claims |
| A charge that sounds like a name ("hechicera") | Charged with it, or sentenced for it: `charged_with` or `offences`. Called so by a neighbour, a witness or a document: `group`, with the word in `term`. The word for the act ("hechicería", "amancebamiento") is never a name. `called` is for words that are in no group |
| What is the case about? | `offences` on the event: a list of codes, no speaker. Never `groups` for a charge |
| Which means (`mechanism`)? | Arrest before the sentence: `confine`. The sentence: `punish`. A denunciation or an inquiry: `accuse`. Blows, rape or killing with no sentence: `attack`. Goods or pay taken with no sentence: `dispossess`. Bad words: `insult`. Forced to live there, or forbidden to leave: `settle`. Asked and refused: `refuse`. None fits: leave it out |
| Does it concern marginalisation? | Only if a group name, a charge or a measure against a group stands behind it. Setting apart, and undoing it, both count. A woman who reports an assault, with no name on anybody: `life` |
| Said ironically | `stance: ironic` |
| A word that the speaker only repeats from others | `stance: reports` |
| Torture during a trial | Effect `attack`, never `punish`; on the claim of the person, the harm `torture`. A sentence comes after |
| A wedding by proxy | `spouse_of` with its place, and for whoever was absent one more claim: `was_in` with that place and date, `presence: not_there` |
| The place where a letter, licence or safe-conduct was issued | Only in the event, with `place_role: decided`. Never `was_in` for whoever received it |
| A levy that everybody pays | An effect with no `mechanism`. `tax` is only a tribute because of who they are, and names the group |
| Two witnesses tell a journey in a different order | Each their own numbers, with their own `speaker` and `speaker_id`. Never one order made from the two |
| We work out that somebody belonged to a group | `speaker: researcher`, `modality: deduced`. Never the voice of the document |
| Two sentences, one after the other | Two claims. `superseded_by` on the one that no longer stands, never on both |
| We think that somebody belonged to a group | `speaker: researcher`, `modality: deduced`, `grounds`, `probability` and `arguments`. A surname is not a ground |
| "De la Calle" (Mallorca) | As the name of the group, by a judge, a witness or the person: `group` with `term`. Only where they live: `resides_in` |
| Owner of an enslaved person, or employer? | `master_of` for slavery and for service without a free contract; `employer_of` for paid work |
| Owner who pays, enslaved person who works | The wage goes on whoever earned it; `collected_by` is the owner |
| Two witnesses say the same | Two claims with `speaker_id`. If one only repeats the other: `heard_from` |
| A witness is asked if somebody was gitano | The question is `modality: asked`. The answer is another claim, joined to it with `answers` |
| Two sources give different figures | Two claims. Never an average |
| "More than 300" | `300.. person`. "About 300": `300~ person` |
| A number of rows that you counted yourself in a list | `origin: calculated`, with `formula` |
| A parent known only as "the mother of" | A person with a `descriptor`, and the tie |
| Illegible word | Quote up to there, `[...]` and `gap_unread` |
| A word translated or modernised by the report | `our_words` or `term_unconfirmed` |
| `affected` or `accused`? | `accused` only if somebody lays a charge, before a judge or in a complaint. An order, a tax, a search or an expulsion that falls on somebody with no charge: `affected` |
| A judge asks the accused something that accuses them | `charged_with`, `modality: asked`, and the judge as speaker. What they answer is another claim, joined to it with `answers` |
| "Se ignora su vecindad", "sin domicilio conocido" | The document says that it does not know. A claim with those words, and never `stance: denies` nor "had no home" |
| A law read in the Novísima, without its motives | The Novísima is the source, by its name. `reasons: left_out_by_edition`. Look for the register or a print of the time |
| Words crossed out | A passage with `position: crossed_out`, apart from the text that stands |
| Whoever writes the statement down | The clerk is a participant with value `clerk`, never the speaker |
| A person denies a charge | Two claims `charged_with`: the charge, and the same with `stance: denies` and them as speaker. Do not add outcomes or penalties to the denial |
| Bigamy, theft or any offence told in passing in a statement | `alleged`, not `charged`, until a judge or a complaint makes it a charge. The second marriage is also a claim `spouse_of` |
| Selling goods that were not allowed | `smuggling` only if the document speaks of contraband or of goods brought in without paying. Otherwise `other`, with the words |
| Money obtained by threats | `robbery`. By deceit: `fraud_forgery` |
| "Tiene la misma gracia", "cura con palabras" | `occupation` only if somebody calls it their trade or they are paid for it. Otherwise `testimony` or `called`, with the words |
| The report proposes that two records are one person | `possibly_same`, the speaker `researcher` and the probability that the report gives. If the doubt is that of the source: its speaker and `stance: doubts`, with no probability |
| Letters copied inside a trial | One event for each letter, if somebody is judged or decides because of it. Otherwise only its folio, in `page` |
| A place that the source leaves vague and a scholar identifies | `place_words` as in the source, `place` as the scholar says, `speaker` whoever said the fact, and the scholar in `note` with `place_confidence` |
| A catalogue gives a wrong date | `source_remarks` with `misdated`. The right date goes on the event. Not `refuted`, which is for our own mistakes |
| A tax that a court removes | The tax is an event with an effect `tax`. The ruling is another, with an effect `exempt` or `recognise`. If a name was denied with it, the claim `group` becomes `overruled` |
| Taken by corsairs, then sold | `LEG.CAPTIVE` while somebody may ransom them; `LEG.ENSLAVED` once they are sold, or the document says esclavo. Both, if the document uses both |
| Were they a member, or did they only offer to join? | What somebody offered or promised is `testimony`. A `group` needs a speaker who calls them so |
| A study tells the fact and cites the document | Look for the document and read it. If you cannot reach it: the study is the source (`method: study`, `speaker: scholar` where the fact is the scholar's), and the document goes in `primary_sources` with `stated_by: scholar` |
| Is it better to correct or to leave as it is? | Correct only with a reason that somebody can check. A change that cuts, blurs or simplifies what is here is not a correction |
| Is `life_story_es` compulsory? | Yes for `main`. For the rest, `summary_es` is enough |
| The field you need does not exist | `other`, or a `note`. Tell whoever keeps the schema. Do not bend another field |
