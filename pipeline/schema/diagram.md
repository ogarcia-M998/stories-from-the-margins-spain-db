# How the tables connect

*Generated from the code by `tools/document.py`. Do not edit by hand.*

Each line is a link declared in the database file. `||` = always there, `|o` = may be empty, `o{` = many rows. The word on the line is the field that holds the link. All fields are in the [data dictionary](data-dictionary.md).

## The core

Fields shown: keys, links and required fields.

```mermaid
erDiagram
  sources ||--o{ passages : "source_id"
  sources |o--o{ passages : "read_in_source_id"
  passages ||--o{ passage_links : "passage_id"
  claims |o--o{ passage_links : "claim_id"
  events |o--o{ passage_links : "event_id"
  entities ||--o{ persons : "id"
  persons ||--o{ records : "person_id"
  records ||--o{ names : "record_id"
  persons ||--o{ names : "person_id"
  sources |o--o{ names : "source_id"
  entities ||--o{ events : "id"
  places |o--o{ events : "place_id"
  places |o--o{ events : "place_affected_id"
  sources ||--o{ events : "source_id"
  entities ||--o{ collectives : "id"
  places |o--o{ collectives : "place_id"
  sources |o--o{ collectives : "source_id"
  entities ||--o{ claims : "subject"
  entities |o--o{ claims : "object"
  places |o--o{ claims : "place_id"
  sources |o--o{ claims : "source_id"
  entities |o--o{ claims : "speaker_id"
  events |o--o{ claims : "said_in"
  claims ||--o{ money : "claim_id"
  entities |o--o{ money : "counterpart"
  entities |o--o{ money : "collected_by"
  claims ||--o{ measures : "claim_id"
  entities |o--o{ measures : "out_of_id"
  claims ||--o{ offences : "claim_id"
  claims ||--o{ outcomes : "claim_id"
  claims ||--o{ penalties : "claim_id"
  claims ||--o{ harms : "claim_id"
  passages {
    text id PK
    text source_id FK
    text read_in_source_id FK
    text text
    text words_by
    text words_by_basis
    text edition_id FK
  }
  passage_links {
    text passage_id FK
    text claim_id FK
    text event_id FK
    bool impact
    text relation
    text decided_by
  }
  persons {
    text id PK
    text label
    text level
    json groups
    bool story_to_check
    text verification
    int n_sources
    bool disputed
    text life_id FK
  }
  records {
    text id PK
    text person_id FK
    text batch FK
    text local_key
    text level
  }
  names {
    text record_id FK
    text person_id FK
    text wording
    text type
    text source_id FK
    text source_basis
    bool doubtful
    text search_key
    text loose_key
  }
  events {
    text id PK
    text title_es
    text type
    text date_text
    bool date_disputed
    text place_id FK
    text place_affected_id FK
    bool place_disputed
    text reality
    text concerns
    text level
    text description_es
    text source_id FK
    text status
    bool standing
    int n_versions
    text batch FK
  }
  collectives {
    text id PK
    text description_es
    bool type_disputed
    text place_id FK
    text source_id FK
    bool standing
    text batch FK
  }
  claims {
    text id PK
    text subject FK
    text predicate
    text object FK
    text place_id FK
    text source_id FK
    text modality
    text speaker_id FK
    text said_in FK
    text status
    bool standing
    text evidence
    bool exclude_from_dates
    text made_by
    text batch
    text subject_record
  }
  money {
    text id PK
    text claim_id FK
    text counterpart FK
    text collected_by FK
    text kind
    text amount
    bool system_inferred
    bool uncertain
    bool each
    bool part
  }
  measures {
    text id PK
    text claim_id FK
    text aspect
    text amount
    text unit
    bool uncertain
    text origin
    bool part
    text out_of_id FK
  }
  offences {
    text claim_id FK
    text code
    bool derived
  }
  outcomes {
    text claim_id FK
    text code
    bool derived
  }
  penalties {
    text claim_id FK
    text kind
    bool each
    text state
    bool derived
  }
  harms {
    text claim_id FK
    text code
  }
  sources {
    text id PK
    text reuse
    text found_by FK
  }
  places {
    text id PK
    text name
  }
  entities {
    text id PK
    text kind
    text label
  }
```

## Records, versions, places and book-keeping

How each person or event keeps the records it was built from, and what was searched, corrected or decided.

```mermaid
erDiagram
  entities ||--o{ persons : "id"
  lives |o--o{ persons : "life_id"
  persons ||--o{ lives : "main_person_id"
  lives ||--o{ life_persons : "life_id"
  persons ||--o{ life_persons : "person_id"
  persons |o--o{ life_persons : "linked_to"
  lives ||--o{ life_clashes : "life_id"
  persons |o--o{ life_clashes : "person_id"
  persons |o--o{ life_clashes : "other_person_id"
  claims |o--o{ life_clashes : "claim_id"
  claims |o--o{ life_clashes : "other_claim_id"
  persons ||--o{ records : "person_id"
  batches ||--o{ records : "batch"
  records ||--o{ names : "record_id"
  persons ||--o{ names : "person_id"
  sources |o--o{ names : "source_id"
  entities ||--o{ events : "id"
  places |o--o{ events : "place_id"
  places |o--o{ events : "place_affected_id"
  sources ||--o{ events : "source_id"
  batches ||--o{ events : "batch"
  entities ||--o{ versions : "entity_id"
  batches ||--o{ versions : "batch"
  sources |o--o{ versions : "source_id"
  events ||--o{ event_groups : "event_id"
  groups ||--o{ event_groups : "group_code"
  events ||--o{ event_impacts : "event_id"
  groups |o--o{ event_impacts : "group_code"
  entities ||--o{ collectives : "id"
  places |o--o{ collectives : "place_id"
  sources |o--o{ collectives : "source_id"
  batches ||--o{ collectives : "batch"
  entities ||--o{ claims : "subject"
  entities |o--o{ claims : "object"
  places |o--o{ claims : "place_id"
  sources |o--o{ claims : "source_id"
  entities |o--o{ claims : "speaker_id"
  events |o--o{ claims : "said_in"
  claims ||--o{ claim_links : "claim_id"
  claims ||--o{ place_readings : "claim_id"
  places |o--o{ place_readings : "place_id"
  claims ||--o{ money : "claim_id"
  entities |o--o{ money : "counterpart"
  entities |o--o{ money : "collected_by"
  claims ||--o{ measures : "claim_id"
  entities |o--o{ measures : "out_of_id"
  claims ||--o{ claim_codes : "claim_id"
  claims ||--o{ offences : "claim_id"
  claims ||--o{ outcomes : "claim_id"
  claims ||--o{ penalties : "claim_id"
  claims ||--o{ harms : "claim_id"
  sources ||--o{ source_read_in : "source_id"
  sources ||--o{ source_read_in : "read_in_source_id"
  batches ||--o{ source_read_in : "batch"
  sources ||--o{ source_remarks : "source_id"
  sources |o--o{ source_remarks : "other_source_id"
  batches ||--o{ source_remarks : "batch"
  claims |o--o{ primary_sources : "claim_id"
  events |o--o{ primary_sources : "event_id"
  sources ||--o{ primary_sources : "source_id"
  sources |o--o{ primary_sources : "primary_source_id"
  batches ||--o{ primary_sources : "batch"
  claims |o--o{ group_bases : "claim_id"
  events |o--o{ group_bases : "event_id"
  arguments |o--o{ group_bases : "argument_id"
  sources ||--o{ group_bases : "source_id"
  groups |o--o{ group_bases : "group_code"
  batches ||--o{ group_bases : "batch"
  claims |o--o{ basis_readings : "claim_id"
  events |o--o{ basis_readings : "event_id"
  arguments |o--o{ basis_readings : "argument_id"
  sources ||--o{ basis_readings : "source_id"
  groups |o--o{ basis_readings : "group_code"
  claims |o--o{ basis_readings : "same_words_as"
  batches ||--o{ basis_readings : "batch"
  claims |o--o{ group_consequences : "claim_id"
  events |o--o{ group_consequences : "event_id"
  arguments |o--o{ group_consequences : "argument_id"
  sources ||--o{ group_consequences : "source_id"
  groups |o--o{ group_consequences : "group_code"
  group_consequences |o--o{ group_consequences : "undoes_id"
  batches ||--o{ group_consequences : "batch"
  claims |o--o{ group_attributes : "claim_id"
  events |o--o{ group_attributes : "event_id"
  arguments |o--o{ group_attributes : "argument_id"
  sources ||--o{ group_attributes : "source_id"
  groups |o--o{ group_attributes : "group_code"
  batches ||--o{ group_attributes : "batch"
  claims |o--o{ rules_invoked : "claim_id"
  events |o--o{ rules_invoked : "event_id"
  sources ||--o{ rules_invoked : "source_id"
  events |o--o{ rules_invoked : "rule_event_id"
  sources |o--o{ rules_invoked : "rule_source_id"
  batches ||--o{ rules_invoked : "batch"
  sources ||--o{ passages : "source_id"
  sources |o--o{ passages : "read_in_source_id"
  work_editions |o--o{ passages : "edition_id"
  passages ||--o{ passage_locations : "passage_id"
  passages ||--o{ passage_checks : "passage_id"
  passages |o--o{ passage_checks : "second_passage_id"
  passages |o--o{ passage_checks : "preferred_passage_id"
  sources ||--o{ readings : "source_id"
  batches |o--o{ readings : "batch"
  passages ||--o{ passage_links : "passage_id"
  claims |o--o{ passage_links : "claim_id"
  events |o--o{ passage_links : "event_id"
  claims |o--o{ unverified_quotes : "claim_id"
  events |o--o{ unverified_quotes : "event_id"
  sources ||--o{ unverified_quotes : "source_id"
  claims ||--o{ support_gaps : "claim_id"
  claims ||--o{ claim_trades : "claim_id"
  places |o--o{ place_wordings : "place_id"
  places |o--o{ place_names : "place_id"
  sources ||--o{ place_names : "source_id"
  batches ||--o{ place_names : "batch"
  places |o--o{ place_relations : "place_id"
  places |o--o{ place_relations : "other_place_id"
  collectives |o--o{ place_relations : "collective_id"
  events |o--o{ place_relations : "event_id"
  sources ||--o{ place_relations : "source_id"
  batches ||--o{ place_relations : "batch"
  collectives ||--o{ institutions : "collective_id"
  batches ||--o{ institutions : "batch"
  institutions ||--o{ institution_names : "collective_id"
  batches ||--o{ institution_names : "batch"
  institutions ||--o{ institution_relations : "institution_id"
  institutions |o--o{ institution_relations : "other_id"
  places |o--o{ institution_relations : "place_id"
  events |o--o{ institution_relations : "event_id"
  sources ||--o{ institution_relations : "source_id"
  batches ||--o{ institution_relations : "batch"
  institutions ||--o{ institution_powers : "institution_id"
  events |o--o{ institution_powers : "rule_event_id"
  sources ||--o{ institution_powers : "source_id"
  batches ||--o{ institution_powers : "batch"
  claims |o--o{ institution_acts : "claim_id"
  events |o--o{ institution_acts : "event_id"
  institutions |o--o{ institution_acts : "institution_id"
  persons |o--o{ institution_acts : "person_id"
  sources ||--o{ institution_acts : "source_id"
  batches ||--o{ institution_acts : "batch"
  institutions ||--o{ institution_mentions : "institution_id"
  sources ||--o{ page_numbers : "source_id"
  sources ||--o{ source_makers : "source_id"
  institutions |o--o{ source_makers : "institution_id"
  batches ||--o{ source_makers : "batch"
  entities ||--o{ novelty : "about"
  batches ||--o{ novelty : "batch"
  batches ||--o{ discarded : "batch"
  batches ||--o{ leads : "batch"
  sources ||--o{ argument_texts : "source_id"
  places |o--o{ argument_texts : "place_id"
  argument_texts ||--o{ arguments : "text_id"
  sources ||--o{ arguments : "source_id"
  arguments ||--o{ argument_links : "from_id"
  arguments ||--o{ argument_links : "to_id"
  sources ||--o{ work_editions : "source_id"
  persons |o--o{ characters : "real_person_id"
  places |o--o{ episodes : "place_id"
  passages ||--o{ portrayals : "passage_id"
  characters |o--o{ portrayals : "speaker_id"
  sources ||--o{ saying_texts : "source_id"
  work_editions |o--o{ saying_texts : "edition_id"
  saying_texts ||--o{ sayings : "text_id"
  sayings |o--o{ sayings : "inside_id"
  sayings |o--o{ sayings : "answers_id"
  sayings ||--o{ saying_roles : "saying_id"
  groups |o--o{ saying_roles : "who_group"
  groups |o--o{ statements : "subject_group"
  statements |o--o{ statements : "subject_statement_id"
  groups |o--o{ statements : "object_group"
  statements |o--o{ statements : "object_statement_id"
  statements |o--o{ statements : "from_id"
  statements |o--o{ statements : "to_id"
  saying_texts ||--o{ stances : "text_id"
  sayings ||--o{ stances : "saying_id"
  statements ||--o{ stances : "statement_id"
  claims |o--o{ stances : "claim_id"
  stances ||--o{ stance_records : "stance_id"
  saying_texts ||--o{ stance_records : "text_id"
  saying_texts ||--o{ stance_markers : "text_id"
  stances ||--o{ stance_markers : "stance_id"
  saying_texts ||--o{ idea_words : "text_id"
  statements ||--o{ idea_words : "statement_id"
  saying_texts ||--o{ interpretations : "text_id"
  saying_texts ||--o{ question_replies : "text_id"
  sayings |o--o{ question_replies : "question_id"
  sayings |o--o{ question_replies : "answer_id"
  sources |o--o{ voices : "source_id"
  voices ||--o{ voice_sides : "voice_id"
  groups ||--o{ voice_sides : "group_code"
  voices ||--o{ voice_people : "voice_id"
  groups ||--o{ phrase_groups : "group_code"
  saying_texts ||--o{ unknowns : "text_id"
  sources |o--o{ reading_pass : "source_id"
```

No declared links: `withdrawn`, `translations`, `vocabulary`, `corrections`, `searches`, `argument_readings`, `works`, `trait_ideas`, `profiles`, `judgements`, `passages_left_out`, `hypotheses`, `objections`, `decisions`, `meta`. `decisions` keeps identifiers inside its field `data`. `corrections.about`, `withdrawn.id` and `hypothesis_evidence.target_id` hold identifiers of several kinds, also of things that are no longer there.

## Reading a claim

```mermaid
flowchart LR
  S["subject<br/>person, event or collective"] -->|predicate| O["object<br/>person, event or collective"]
  S -->|predicate| W["value<br/>text or code"]
  C(("one claim")) --- S
  C --> F["source and page"]
  F --> T["passage: the words copied"]
  C --> H["speaker, modality, stance, grounds"]
  C --> M["money, situations, offences,<br/>outcomes, penalties, harms"]
  C --> P["place and dates"]
  C --> E["status: current, disputed,<br/>superseded, corrected, refuted"]
```
