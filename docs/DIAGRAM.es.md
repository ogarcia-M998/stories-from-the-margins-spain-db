# Diagrama de toda la base

*Lo escribe `tools/diagram.py` a partir de la definición de las tablas. No se edita a mano.* [In English](DIAGRAM.md).

Tiene 101 tablas, 1333 campos y 316 uniones. De las tablas, 90 están publicadas en [`data/`](../data/README.md). Las otras 11 son de los archivos de trabajo: se describen aquí para que cualquiera vea cómo se hace la base, pero sus filas no se publican.

Qué significa cada campo está en el [diccionario de datos](data-dictionary.md), y por qué la base está hecha así, en [SCHEMA.md](SCHEMA.md) (los dos, en inglés). Si un campo se añadió después de la última versión, aquí ya sale dibujado y sus datos llegan con la siguiente.

## Todo en una imagen

Ábrela para ampliarla y buscar en ella una tabla o un campo.

[![Todas las tablas, los campos y las uniones de la base](diagram.svg)](https://raw.githubusercontent.com/ogarcia-M998/stories-from-the-margins-spain-db/main/docs/diagram.svg)

## Cómo se apoyan unas partes en otras

La flecha va de la parte que tiene el campo a la parte a la que lleva. El número dice cuántos campos lo hacen. No se cuentan los archivos de trabajo.

```mermaid
flowchart TB
  sources["<b>Los documentos y las palabras copiadas de ellos</b><br/>15 tablas"]
  claims["<b>Lo que dice una fuente: las afirmaciones</b><br/>13 tablas"]
  people["<b>Personas, colectivos y vidas unidas</b><br/>7 tablas"]
  events["<b>Los hechos y lo que hicieron</b><br/>4 tablas"]
  places["<b>Lugares y recorridos</b><br/>7 tablas"]
  institutions["<b>Las instituciones: juzgados, consejos, tribunales, parroquias</b><br/>5 tablas"]
  groups["<b>Los nombres de los grupos y las razones que se dan</b><br/>7 tablas"]
  sayings["<b>Quién dice qué, y si lo afirma</b><br/>19 tablas"]
  arguments["<b>Los argumentos</b><br/>4 tablas"]
  works["<b>Las obras literarias, con personajes y escenas que no son nadie real</b><br/>5 tablas"]
  codes["<b>Códigos, traducciones y datos de la versión</b><br/>3 tablas"]
  sources -->|4| claims
  sources -->|3| events
  sources -->|1| groups
  sources -->|1| works
  claims -->|11| people
  claims -->|2| places
  claims -->|4| sources
  claims -->|2| events
  claims -->|2| arguments
  claims -->|3| works
  claims -->|2| sayings
  people -->|1| groups
  people -->|2| places
  people -->|2| sources
  people -->|2| claims
  events -->|1| people
  events -->|2| places
  events -->|1| sources
  events -->|2| groups
  places -->|4| sources
  places -->|8| people
  places -->|3| events
  places -->|6| claims
  institutions -->|7| people
  institutions -->|1| places
  institutions -->|4| events
  institutions -->|4| sources
  institutions -->|2| claims
  groups -->|7| claims
  groups -->|7| events
  groups -->|5| arguments
  groups -->|6| sources
  groups -->|1| works
  sayings -->|7| sources
  sayings -->|13| works
  sayings -->|5| people
  sayings -->|5| groups
  sayings -->|3| claims
  sayings -->|3| arguments
  sayings -->|3| events
  arguments -->|2| sources
  arguments -->|1| people
  arguments -->|1| places
  works -->|3| groups
  works -->|3| sources
  works -->|2| people
  works -->|1| places
  style sources fill:#2f6f8f,color:#fff,stroke:#2f6f8f
  style claims fill:#8a4b2a,color:#fff,stroke:#8a4b2a
  style people fill:#6b4c9a,color:#fff,stroke:#6b4c9a
  style events fill:#a33b4a,color:#fff,stroke:#a33b4a
  style places fill:#3d7a4a,color:#fff,stroke:#3d7a4a
  style institutions fill:#7a5230,color:#fff,stroke:#7a5230
  style groups fill:#9a7a1c,color:#fff,stroke:#9a7a1c
  style sayings fill:#1f7a78,color:#fff,stroke:#1f7a78
  style arguments fill:#4a5fa5,color:#fff,stroke:#4a5fa5
  style works fill:#a0508a,color:#fff,stroke:#a0508a
  style codes fill:#5f6368,color:#fff,stroke:#5f6368
```

## Parte por parte, con todos los campos

`||` quiere decir que el campo está siempre lleno y `|o` que puede estar vacío; `o{`, muchas filas. La línea de puntos es una unión que SQLite no declara. Una tabla dibujada sin campos es de otra parte. `not published` señala un campo que se queda en los archivos de trabajo, y `required`, uno que siempre está lleno.

### Los documentos y las palabras copiadas de ellos

- [`sources`](data-dictionary.md#sources), [`samples`](data-dictionary.md#samples), [`sample_places`](data-dictionary.md#sample_places), [`source_read_in`](data-dictionary.md#source_read_in), [`source_remarks`](data-dictionary.md#source_remarks), [`primary_sources`](data-dictionary.md#primary_sources), [`readings`](data-dictionary.md#readings), [`searches`](data-dictionary.md#searches), [`page_numbers`](data-dictionary.md#page_numbers), [`passages`](data-dictionary.md#passages), [`passage_locations`](data-dictionary.md#passage_locations), [`passage_checks`](data-dictionary.md#passage_checks), [`passage_links`](data-dictionary.md#passage_links), [`unverified_quotes`](data-dictionary.md#unverified_quotes), [`support_gaps`](data-dictionary.md#support_gaps).

```mermaid
erDiagram
  searches |o--o{ sources : "found_by"
  samples ||--o{ sample_places : "sample_id"
  sources |o--o{ sample_places : "source_id"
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
  sources ||--o{ readings : "source_id"
  batches |o--o{ readings : "batch"
  groups |o..o{ searches : "groups"
  sources ||--o{ page_numbers : "source_id"
  sources ||--o{ passages : "source_id"
  sources |o--o{ passages : "read_in_source_id"
  work_editions |o--o{ passages : "edition_id"
  passages ||--o{ passage_locations : "passage_id"
  passages ||--o{ passage_checks : "passage_id"
  passages |o--o{ passage_checks : "second_passage_id"
  passages |o--o{ passage_checks : "preferred_passage_id"
  passages ||--o{ passage_links : "passage_id"
  claims |o--o{ passage_links : "claim_id"
  events |o--o{ passage_links : "event_id"
  claims |o--o{ unverified_quotes : "claim_id"
  events |o--o{ unverified_quotes : "event_id"
  sources ||--o{ unverified_quotes : "source_id"
  claims ||--o{ support_gaps : "claim_id"
  sources {
    text id PK
    text shelfmark
    text title
    text type
    text date
    text url
    text pares_id
    json variants
    date date_from
    date date_to
    text reuse "required"
    text credit
    text found_by FK
    text role
    text role_from
  }
  samples {
    text id PK
    text batch "not published, required"
    text name_en "required"
    text name_es "required"
    text unit_en "required"
    int population "required"
    int size "required"
    text list_en "required"
    text list_url "required"
    date list_taken_on "required"
    text left_out_en
    text rule_en "required"
    text rule_es "required"
    text seed "required"
    date drawn_on "required"
    text limits_en "required"
    text limits_es "required"
  }
  sample_places {
    text id PK
    text batch "not published, required"
    text sample_id FK "required"
    int position "required"
    text how "required"
    json classes "required"
    text drawn_ref "required"
    text drawn_shelfmark
    text drawn_title
    text drawn_dates
    text read_ref
    text read_shelfmark
    text read_title
    text read_dates
    text why_empty_en
    text source_id FK
  }
  source_read_in {
    text source_id PK, FK
    text read_in_source_id PK, FK
    text batch FK "not published, required"
  }
  source_remarks {
    text source_id FK "required"
    text kind "required"
    text value
    text other_source_id FK
    text words
    text speaker
    text reason
    text batch FK "not published, required"
  }
  primary_sources {
    text claim_id FK
    text event_id FK
    text source_id FK "required"
    text primary_source_id FK
    text reference
    text page
    text url
    text stated_by "required"
    text note
    text batch FK "not published, required"
  }
  readings {
    text source_id FK "required"
    text images_read
    text images_not_read
    text not_found
    text copied
    text not_copied
    text reader
    text read_on
    text report "not published"
    text batch FK "not published"
  }
  searches {
    text id PK
    text question "required"
    text where_searched
    text series
    json territory
    date date_from
    date date_to
    text route
    json terms
    int units_total
    int units_read
    int units_with_findings
    text chosen_by
    text unit
    text count_note
    text status
    text limits
    json groups FK "not published"
    text report "not published"
  }
  page_numbers {
    text source_id PK, FK
    text page PK
    text counts "required"
    text how
    int printed
    int in_file
  }
  passages {
    text id PK
    text source_id FK "required"
    text read_in_source_id FK
    text text "required"
    json languages
    text words_by "required"
    text words_by_basis "not published, required"
    text read_from
    text report "not published"
    text report_hash "not published"
    text recorded_on "not published"
    text edition_id FK
    int file_order
    text text_state "required"
  }
  passage_locations {
    text passage_id FK "required"
    text page
    text folio
    int image_from
    int image_to
    text position
    text hand
    text image_hash "not published"
    json transcription_rules "required"
    text reader
    text read_on
    text added_on "not published"
  }
  passage_checks {
    text passage_id FK "required"
    text second_passage_id FK
    bool blind
    text result "required"
    text differing_words
    text preferred_passage_id FK
    text reason "not published"
    text reader "not published, required"
    text checked_on
  }
  passage_links {
    text passage_id FK "required"
    text claim_id FK
    text event_id FK
    bool impact "required"
    text relation "required"
    text words
    text words_en
    text page
    text names_person
    text decided_by "not published, required"
    text reason "not published"
  }
  unverified_quotes {
    text claim_id FK
    text event_id FK
    text source_id FK "required"
    text page
    text text "not published, required"
    text why "required"
  }
  support_gaps {
    text claim_id PK, FK
    text code "required"
    text decided_by "required"
    text report
  }
```

### Lo que dice una fuente: las afirmaciones

- [`claims`](data-dictionary.md#claims), [`claim_links`](data-dictionary.md#claim_links), [`claim_codes`](data-dictionary.md#claim_codes), [`claim_trades`](data-dictionary.md#claim_trades), [`place_readings`](data-dictionary.md#place_readings), [`offences`](data-dictionary.md#offences), [`outcomes`](data-dictionary.md#outcomes), [`penalties`](data-dictionary.md#penalties), [`harms`](data-dictionary.md#harms), [`money`](data-dictionary.md#money), [`measures`](data-dictionary.md#measures), `cases`, [`corrections`](data-dictionary.md#corrections).

```mermaid
erDiagram
  entities ||--o{ claims : "subject"
  entities |o--o{ claims : "object"
  places |o--o{ claims : "place_id"
  sources |o--o{ claims : "source_id"
  entities |o--o{ claims : "speaker_id"
  entities |o..o{ claims : "on_behalf_of"
  events |o--o{ claims : "said_in"
  entities |o..o{ claims : "decided_by"
  entities |o..o{ claims : "heard_from"
  records |o..o{ claims : "subject_record"
  records |o..o{ claims : "object_record"
  claims ||--o{ claim_links : "claim_id"
  claims |o..o{ claim_links : "other_id"
  claims ||--o{ claim_codes : "claim_id"
  claims ||--o{ claim_trades : "claim_id"
  claims ||--o{ place_readings : "claim_id"
  places |o--o{ place_readings : "place_id"
  claims ||--o{ offences : "claim_id"
  claims ||--o{ outcomes : "claim_id"
  claims ||--o{ penalties : "claim_id"
  claims ||--o{ harms : "claim_id"
  claims ||--o{ money : "claim_id"
  entities |o--o{ money : "counterpart"
  entities |o--o{ money : "collected_by"
  claims ||--o{ measures : "claim_id"
  entities |o--o{ measures : "out_of_id"
  entities |o..o{ cases : "who_id"
  events |o..o{ cases : "event_id"
  claims |o..o{ cases : "claim_id"
  sources |o..o{ cases : "source_id"
  entities |o..o{ corrections : "about"
  sources |o..o{ corrections : "about"
  claims |o..o{ corrections : "about"
  passages |o..o{ corrections : "about"
  argument_texts |o..o{ corrections : "about"
  arguments |o..o{ corrections : "about"
  works |o..o{ corrections : "about"
  characters |o..o{ corrections : "about"
  portrayals |o..o{ corrections : "about"
  saying_texts |o..o{ corrections : "about"
  interpretations |o..o{ corrections : "about"
  claims {
    text id PK
    text subject FK "required"
    text predicate "required"
    text object FK
    text value
    text term
    text term_unconfirmed
    text contrast
    text tie_kind
    text date_text
    date date_from
    date date_to
    text date_kind
    text date_end
    date date_end_to
    text date_said
    date said_from
    date said_to
    text date_as_written
    text calendar
    text date_basis
    int sequence
    text presence
    text journey
    text why
    text duration
    date sort_date
    text place_words
    text place_text
    text place_id FK
    number place_confidence
    text source_id FK
    text page
    text method
    number reading_confidence
    number interpretation_confidence
    text modality "required"
    text speaker
    text speaker_id FK
    text speaker_name
    text on_behalf_of FK
    text coercion
    text stance
    json grounds
    text said_in FK
    text decided_by FK
    text basis
    number probability
    json arguments
    text status "required"
    text undermined
    bool standing "required"
    text evidence "required"
    text reason
    bool exclude_from_dates "not published, required"
    text heard_from FK
    text alternative_reading
    json assumed
    text note "not published"
    text made_by "required"
    text batch "not published, required"
    text subject_record FK "not published, required"
    text object_record FK "not published"
    text voice
  }
  claim_links {
    text claim_id FK "required"
    text relation "required"
    text other_id FK "required"
  }
  claim_codes {
    text claim_id FK "required"
    text code "required"
    number figure
    text words
  }
  claim_trades {
    text claim_id PK, FK
    text code PK
    text basis "required"
  }
  place_readings {
    text claim_id FK "required"
    text place_text "required"
    text place_id FK
    number confidence
    text reason
  }
  offences {
    text claim_id FK "required"
    text code "required"
    text words
    text our_words
    text act
    text degree
    bool derived "required"
  }
  outcomes {
    text claim_id FK "required"
    text code "required"
    text date_text
    text words
    text our_words
    bool derived "required"
  }
  penalties {
    text claim_id FK "required"
    text kind "required"
    text amount
    number quantity_min
    number quantity_max
    text unit
    bool each "required"
    text joint
    text state "required"
    text condition
    text words
    text our_words
    bool derived "required"
  }
  harms {
    text claim_id FK "required"
    text code "required"
    text words
    text our_words
  }
  money {
    text id PK
    text claim_id FK "required"
    text counterpart FK
    text collected_by FK
    text paid_by
    text kind "required"
    text direction
    text amount "required"
    number quantity_min
    number quantity_max
    text unit
    text system
    bool system_inferred "required"
    bool uncertain "required"
    text per
    text of_sex
    number for_how_many
    bool each "required"
    number times
    text payment
    text asset
    bool part "required"
    text joint
    text words
    text our_words
  }
  measures {
    text id PK
    text claim_id FK "required"
    text aspect "required"
    text amount "required"
    number quantity_min
    number quantity_max
    text unit "required"
    bool uncertain "required"
    text origin "required"
    text formula
    text per
    text sex
    bool part "required"
    text out_of
    number out_of_min
    number out_of_max
    text out_of_id FK
    text words
    text our_words
  }
  cases {
    value measure
    text code
    text amount
    number quantity_min
    number quantity_max
    text unit
    value detail
    text joint
    bool derived
    text words
    text our_words
    text who_id FK
    value who_kind
    text sex
    text event_id FK
    value event_found_by_us
    date date_from
    date date_to
    text office
    value office_basis
    value papers_of
    text claim_id FK
    text source_id FK
    text page
    text status
    bool standing
    text modality
    text speaker
    value voice
    text stance
  }
  corrections {
    text about FK "required"
    text what
    text before
    text after
    text cause "required"
    text reason
    text file "not published"
    text corrected_on
    text batch "not published"
  }
```

### Personas, colectivos y vidas unidas

- [`entities`](data-dictionary.md#entities), [`actors`](data-dictionary.md#actors), [`names`](data-dictionary.md#names), `redirects`, [`lives`](data-dictionary.md#lives), [`life_persons`](data-dictionary.md#life_persons), [`life_clashes`](data-dictionary.md#life_clashes).

```mermaid
erDiagram
  entities ||--o{ actors : "id"
  groups |o..o{ actors : "groups"
  lives |o--o{ actors : "life_id"
  places |o--o{ actors : "place_id"
  sources |o--o{ actors : "source_id"
  batches ||--o{ actors : "batch"
  batches ||--o{ actors : "institution_batch"
  actors ||--o{ names : "actor_id"
  actors |o--o{ names : "person_id"
  records |o--o{ names : "record_id"
  sources |o--o{ names : "source_id"
  batches |o--o{ names : "batch"
  records |o..o{ redirects : "record_id"
  versions |o..o{ redirects : "record_id"
  actors |o..o{ redirects : "person_id"
  entities |o..o{ redirects : "entity_id"
  places |o..o{ redirects : "entity_id"
  actors ||--o{ lives : "main_person_id"
  lives ||--o{ life_persons : "life_id"
  actors ||--o{ life_persons : "person_id"
  actors |o--o{ life_persons : "linked_to"
  lives ||--o{ life_clashes : "life_id"
  actors |o--o{ life_clashes : "person_id"
  actors |o--o{ life_clashes : "other_person_id"
  claims |o--o{ life_clashes : "claim_id"
  claims |o--o{ life_clashes : "other_claim_id"
  entities {
    text id PK
    text kind "required"
    text label "required"
  }
  actors {
    text id PK, FK
    text kind "required"
    text form "required"
    text label "required"
    text label_en
    text label_status
    text name
    text sex
    text level
    json study
    json groups FK "required"
    date active_from
    date active_to
    date mentioned_until "not published"
    text verification "required"
    int n_sources "required"
    bool disputed "required"
    text summary_es
    text summary_en
    text life_story_es
    text life_story_en
    text translation_status
    text not_to_confuse_with
    text note "not published"
    date birth_from
    date birth_to
    text birth_basis
    date death_from
    date death_to
    text death_basis
    bool story_to_check "not published, required"
    text life_id FK
    text type
    bool type_disputed "not published, required"
    text place
    text place_id FK
    text date_text
    date date_from
    date date_to
    text source_id FK
    bool standing "required"
    text batch FK "not published, required"
    text institution_kind
    text institution_unit "required"
    text institution_note_es
    text institution_note_en
    text institution_batch FK "not published, required"
  }
  names {
    text actor_id FK "required"
    text person_id FK
    text record_id FK "not published"
    text wording "required"
    text type "required"
    text source_id FK
    text source_basis "required"
    text speaker
    text date_text
    bool doubtful "required"
    text search_key "required"
    text loose_key "required"
    text batch FK "not published"
  }
  redirects {
    text record_id PK, FK
    text person_id FK
    text entity_id FK
    text kind
  }
  lives {
    text id PK
    text main_person_id FK "required"
    text name "required"
    number probability "required"
    text reason "required"
    int n_persons "required"
    text decided_on "required"
    text author "not published, required"
  }
  life_persons {
    text life_id PK, FK
    text person_id PK, FK
    int position "required"
    bool is_main "required"
    number probability "required"
    text linked_to FK
    number link_probability
    json arguments
  }
  life_clashes {
    text life_id FK "required"
    text kind "required"
    text person_id FK
    text other_person_id FK
    text claim_id FK
    text other_claim_id FK
    text note
    text found_by "required"
  }
```

### Los hechos y lo que hicieron

- [`events`](data-dictionary.md#events), [`event_groups`](data-dictionary.md#event_groups), [`event_impacts`](data-dictionary.md#event_impacts), `event_sizes`.

```mermaid
erDiagram
  entities ||--o{ events : "id"
  places |o--o{ events : "place_id"
  places |o--o{ events : "place_affected_id"
  sources ||--o{ events : "source_id"
  batches ||--o{ events : "batch"
  events ||--o{ event_groups : "event_id"
  groups ||--o{ event_groups : "group_code"
  events ||--o{ event_impacts : "event_id"
  versions |o..o{ event_impacts : "version_id"
  groups |o--o{ event_impacts : "group_code"
  events |o..o{ event_sizes : "event_id"
  events {
    text id PK, FK
    text title_es "required"
    text title_en
    text type "required"
    text subtype
    text freedom
    text date_text "required"
    date date_from
    date date_to
    date date_end_to
    text date_kind
    bool date_disputed "required"
    date sort_date
    text place
    text place_id FK
    text place_role
    text place_affected
    text place_affected_id FK
    bool place_disputed "required"
    text reality "required"
    text concerns "required"
    json concerns_because
    json offences
    text speaker
    text speaker_name "not published"
    text level "required"
    text description_es "required"
    text description_en
    text translation_status
    text source_id FK "required"
    text page
    text method
    text status "required"
    text undermined "not published"
    bool standing "required"
    int n_versions "required"
    text response
    text note "not published"
    text batch FK "not published, required"
  }
  event_groups {
    text event_id PK, FK
    text group_code PK, FK
    text basis "required"
    text named_by "required"
  }
  event_impacts {
    text id PK
    text event_id FK "required"
    text version_id FK "not published, required"
    text group_code FK
    text applies_to_sex
    text compared_with
    text domain "required"
    text direction "required"
    text mechanism
    json grounds
    text speaker
    text scope_ordered
    text scope_documented
    text basis "required"
    text target
    text agent
    text agent_kind
    text note "not published"
  }
  event_sizes {
    text event_id FK
    text aspect
    text unit
    text per
    text sex
    text reach
    value lowest
    value highest
    value open_below
    value open_above
    value approximate
    value different_figures
    value speakers
    value sources
    value origins
    text state
  }
```

### Lugares y recorridos

- [`places`](data-dictionary.md#places), [`place_names`](data-dictionary.md#place_names), [`place_relations`](data-dictionary.md#place_relations), `stops`, `route_steps`, `life_stops`, `life_route_steps`.

```mermaid
erDiagram
  places |o--o{ place_names : "place_id"
  sources ||--o{ place_names : "source_id"
  batches ||--o{ place_names : "batch"
  places |o--o{ place_relations : "place_id"
  places |o--o{ place_relations : "other_place_id"
  actors |o--o{ place_relations : "collective_id"
  events |o--o{ place_relations : "event_id"
  sources ||--o{ place_relations : "source_id"
  batches ||--o{ place_relations : "batch"
  entities |o..o{ stops : "who_id"
  places |o..o{ stops : "place_id"
  events |o..o{ stops : "event_id"
  claims |o..o{ stops : "claim_id"
  sources |o..o{ stops : "source_id"
  entities |o..o{ route_steps : "who_id"
  places |o..o{ route_steps : "from_place_id"
  places |o..o{ route_steps : "to_place_id"
  claims |o..o{ route_steps : "from_claim_id"
  claims |o..o{ route_steps : "to_claim_id"
  lives |o..o{ life_stops : "who_id"
  places |o..o{ life_stops : "place_id"
  events |o..o{ life_stops : "event_id"
  claims |o..o{ life_stops : "claim_id"
  sources |o..o{ life_stops : "source_id"
  actors |o..o{ life_stops : "person_id"
  lives |o..o{ life_route_steps : "who_id"
  places |o..o{ life_route_steps : "from_place_id"
  places |o..o{ life_route_steps : "to_place_id"
  claims |o..o{ life_route_steps : "from_claim_id"
  claims |o..o{ life_route_steps : "to_claim_id"
  actors |o..o{ life_route_steps : "from_person_id"
  actors |o..o{ life_route_steps : "to_person_id"
  places {
    text id PK
    text name "required"
    text name_en
    text type
    text province
    text province_en
    text region
    text region_en
    text country
    text country_en
    number lat
    number lon
    number radius_km
    bool checked
    text note "not published"
  }
  place_names {
    text id PK
    text place_id FK
    text place_text "required"
    text name "required"
    text language
    text kind "required"
    text date_text
    date date_from
    date date_to
    text date_kind
    text date_end
    date date_end_to
    text source_id FK "required"
    text page
    text words
    text note
    text batch FK "not published, required"
  }
  place_relations {
    text id PK
    text place_id FK
    text place_text "required"
    text relation "required"
    text other_place_id FK
    text other_text
    text collective_id FK
    text date_text
    date date_from
    date date_to
    text date_kind
    text date_end
    date date_end_to
    text event_id FK
    text source_id FK "required"
    text page
    text words
    text our_words
    int sure "required"
    text note
    text batch FK "not published, required"
  }
  stops {
    text who_id FK
    value who_kind
    int position
    value order_from
    value meaning
    value was_there
    text stance
    text date_text
    date date_from
    date date_to
    value began_by
    text date_kind
    text date_said
    int sequence
    text duration
    text journey
    text place_words
    text place_text
    text place_id FK
    text place
    value place_type
    number lat
    number lon
    number radius_km
    number place_confidence
    value is_one_of_rival_places
    value meaning_assumed
    text event_id FK
    text claim_id FK
    text source_id FK
    text page
    text modality
    text status
    bool standing
    text speaker_label
    value voice
    text stands
  }
  route_steps {
    text who_id FK
    value who_kind
    value track
    value from_position
    value to_position
    value from_place
    value to_place
    value from_place_id FK
    value to_place_id FK
    value from_lat
    value from_lon
    value to_lat
    value to_lon
    value from_meaning
    value to_meaning
    value from_date
    value to_date
    value to_date_from
    value to_date_to
    text how
    value draw
    value another_stop_may_fall_between
    value weakest_presence
    value lowest_place_confidence
    value meaning_assumed
    value same_record
    value from_claim_id FK
    value to_claim_id FK
  }
  life_stops {
    text who_id FK
    value who_kind
    int position
    value order_from
    value meaning
    value was_there
    text stance
    text date_text
    date date_from
    date date_to
    value began_by
    text date_kind
    text date_said
    int sequence
    text duration
    text journey
    text place_words
    text place_text
    text place_id FK
    text place
    value place_type
    number lat
    number lon
    number radius_km
    number place_confidence
    value is_one_of_rival_places
    value meaning_assumed
    text event_id FK
    text claim_id FK
    text source_id FK
    text page
    text modality
    text status
    bool standing
    text speaker_label
    value voice
    text stands
    text person_id FK
  }
  life_route_steps {
    text who_id FK
    value who_kind
    value track
    value from_position
    value to_position
    value from_place
    value to_place
    value from_place_id FK
    value to_place_id FK
    value from_lat
    value from_lon
    value to_lat
    value to_lon
    value from_meaning
    value to_meaning
    value from_date
    value to_date
    value to_date_from
    value to_date_to
    text how
    value draw
    value another_stop_may_fall_between
    value weakest_presence
    value lowest_place_confidence
    value meaning_assumed
    value same_record
    value from_claim_id FK
    value to_claim_id FK
    value from_person_id FK
    value to_person_id FK
    value rests_on_join
  }
```

### Las instituciones: juzgados, consejos, tribunales, parroquias

- [`institution_relations`](data-dictionary.md#institution_relations), [`institution_powers`](data-dictionary.md#institution_powers), [`institution_acts`](data-dictionary.md#institution_acts), [`institution_mentions`](data-dictionary.md#institution_mentions), [`source_makers`](data-dictionary.md#source_makers).

```mermaid
erDiagram
  actors ||--o{ institution_relations : "institution_id"
  actors |o--o{ institution_relations : "other_id"
  places |o--o{ institution_relations : "place_id"
  events |o--o{ institution_relations : "event_id"
  sources ||--o{ institution_relations : "source_id"
  batches ||--o{ institution_relations : "batch"
  actors ||--o{ institution_powers : "institution_id"
  events |o--o{ institution_powers : "rule_event_id"
  sources ||--o{ institution_powers : "source_id"
  batches ||--o{ institution_powers : "batch"
  claims |o--o{ institution_acts : "claim_id"
  events |o--o{ institution_acts : "event_id"
  actors |o--o{ institution_acts : "institution_id"
  actors |o--o{ institution_acts : "person_id"
  sources ||--o{ institution_acts : "source_id"
  batches ||--o{ institution_acts : "batch"
  actors ||--o{ institution_mentions : "institution_id"
  claims |o..o{ institution_mentions : "record_id"
  event_impacts |o..o{ institution_mentions : "record_id"
  sources ||--o{ source_makers : "source_id"
  actors |o--o{ source_makers : "institution_id"
  batches ||--o{ source_makers : "batch"
  institution_relations {
    text id PK
    text institution_id FK "required"
    text relation "required"
    text other_id FK
    text place_id FK
    text place_text
    text matter
    text date_text
    date date_from
    date date_to
    text date_kind
    text date_end
    date date_end_to
    text event_id FK
    text source_id FK "required"
    text page
    text words
    text our_words
    int sure "required"
    text note
    text batch FK "not published, required"
  }
  institution_powers {
    text id PK
    text institution_id FK "required"
    text power "required"
    text stance "required"
    text over_whom
    text limits
    text date_text
    date date_from
    date date_to
    text date_kind
    text date_end
    date date_end_to
    text rule_event_id FK
    text source_id FK "required"
    text page
    text words
    text our_words
    int sure "required"
    text note
    text batch FK "not published, required"
  }
  institution_acts {
    text id PK
    text claim_id FK
    text event_id FK
    text institution_id FK
    text body_named
    text office
    text person_id FK
    text person_named
    text role "required"
    text basis "required"
    text source_id FK "required"
    text page
    text words
    text our_words
    int sure "required"
    text note
    text batch FK "not published, required"
  }
  institution_mentions {
    text institution_id PK, FK
    text field PK
    text record_id PK, FK
    text words
  }
  source_makers {
    text source_id FK "required"
    text institution_id FK
    text kind
    text role "required"
    text basis "required"
    text words
    int sure "required"
    text note
    text batch FK "not published, required"
  }
```

### Los nombres de los grupos y las razones que se dan

- [`groups`](data-dictionary.md#groups), [`group_bases`](data-dictionary.md#group_bases), [`basis_readings`](data-dictionary.md#basis_readings), [`group_consequences`](data-dictionary.md#group_consequences), [`group_attributes`](data-dictionary.md#group_attributes), [`trait_ideas`](data-dictionary.md#trait_ideas), [`rules_invoked`](data-dictionary.md#rules_invoked).

```mermaid
erDiagram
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
  claims |o..o{ trait_ideas : "record_id"
  events |o..o{ trait_ideas : "record_id"
  arguments |o..o{ trait_ideas : "record_id"
  portrayals |o..o{ trait_ideas : "record_id"
  claims |o--o{ rules_invoked : "claim_id"
  events |o--o{ rules_invoked : "event_id"
  sources ||--o{ rules_invoked : "source_id"
  events |o--o{ rules_invoked : "rule_event_id"
  sources |o--o{ rules_invoked : "rule_source_id"
  batches ||--o{ rules_invoked : "batch"
  groups {
    text code PK
    text name_en "required"
    text name_es "required"
    text definition_en
    text definition_es
    text not_included_en
    text not_included_es
    text who_uses_the_word_en
    text who_uses_the_word_es
    bool reviewed "required"
  }
  group_bases {
    text claim_id FK
    text event_id FK
    text argument_id FK
    text source_id FK "required"
    text page
    text group_code FK
    text group_named
    text basis "required"
    text words "required"
    text told "required"
    text use "required"
    text speaker "required"
    text speaker_name
    int sure "required"
    int found_by "required"
    text note
    text batch FK "not published, required"
  }
  basis_readings {
    text claim_id FK
    text event_id FK
    text argument_id FK
    text source_id FK "required"
    text group_code FK
    text group_named
    text result "required"
    text words_seen "required"
    text same_words_as FK
    int found_by "required"
    text note
    text batch FK "not published, required"
  }
  group_consequences {
    text id PK
    text claim_id FK
    text event_id FK
    text argument_id FK
    text source_id FK "required"
    text page
    text group_code FK
    text group_named
    text domain
    text direction "required"
    text words "required"
    text told "required"
    text stance "required"
    bool even_if "required"
    text undoes_id FK
    text basis_words
    text speaker "required"
    text speaker_name
    text act_by
    bool only_known_from_this_side "required"
    int sure "required"
    int found_by "required"
    text note
    text batch FK "not published, required"
  }
  group_attributes {
    text claim_id FK
    text event_id FK
    text argument_id FK
    text source_id FK "required"
    text page
    text group_code FK
    text group_named
    text what_es "required"
    text what_en "required"
    text words "required"
    text told "required"
    text stance "required"
    text of_whom
    text speaker "required"
    text speaker_name
    int sure "required"
    int found_by "required"
    text note
    text batch FK "not published, required"
  }
  trait_ideas {
    text record_id PK, FK
    text words PK
    text idea PK
    bool against "required"
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  rules_invoked {
    text claim_id FK
    text event_id FK
    text source_id FK "required"
    text page
    text rule "required"
    text rule_event_id FK
    text rule_source_id FK
    text given_as "required"
    text rule_read "required"
    text words
    text our_words
    text invoked_by "required"
    text invoked_by_name
    bool only_known_from_this_side "required"
    text note
    text batch FK "not published, required"
  }
```

### Quién dice qué, y si lo afirma

- [`saying_texts`](data-dictionary.md#saying_texts), [`sayings`](data-dictionary.md#sayings), [`saying_roles`](data-dictionary.md#saying_roles), [`statements`](data-dictionary.md#statements), [`stances`](data-dictionary.md#stances), [`stance_records`](data-dictionary.md#stance_records), [`stance_markers`](data-dictionary.md#stance_markers), [`idea_words`](data-dictionary.md#idea_words), [`interpretations`](data-dictionary.md#interpretations), [`question_replies`](data-dictionary.md#question_replies), [`voices`](data-dictionary.md#voices), [`voice_sides`](data-dictionary.md#voice_sides), [`voice_people`](data-dictionary.md#voice_people), [`profiles`](data-dictionary.md#profiles), [`judgements`](data-dictionary.md#judgements), [`phrase_groups`](data-dictionary.md#phrase_groups), [`unknowns`](data-dictionary.md#unknowns), [`reading_pass`](data-dictionary.md#reading_pass), [`passages_left_out`](data-dictionary.md#passages_left_out).

```mermaid
erDiagram
  sources ||--o{ saying_texts : "source_id"
  work_editions |o--o{ saying_texts : "edition_id"
  passages |o..o{ saying_texts : "passage_ids"
  passages |o..o{ saying_texts : "work_passage_ids"
  saying_texts ||--o{ sayings : "text_id"
  sayings |o--o{ sayings : "inside_id"
  sayings |o--o{ sayings : "answers_id"
  sayings ||--o{ saying_roles : "saying_id"
  entities |o..o{ saying_roles : "who_id"
  characters |o..o{ saying_roles : "who_id"
  groups |o--o{ saying_roles : "who_group"
  entities |o..o{ statements : "subject_ids"
  characters |o..o{ statements : "subject_ids"
  groups |o--o{ statements : "subject_group"
  statements |o--o{ statements : "subject_statement_id"
  entities |o..o{ statements : "object_ids"
  characters |o..o{ statements : "object_ids"
  groups |o--o{ statements : "object_group"
  statements |o--o{ statements : "object_statement_id"
  statements |o--o{ statements : "from_id"
  statements |o--o{ statements : "to_id"
  saying_texts ||--o{ stances : "text_id"
  sayings ||--o{ stances : "saying_id"
  statements ||--o{ stances : "statement_id"
  claims |o--o{ stances : "claim_id"
  stances ||--o{ stance_records : "stance_id"
  arguments |o..o{ stance_records : "record_id"
  portrayals |o..o{ stance_records : "record_id"
  events |o..o{ stance_records : "record_id"
  saying_texts ||--o{ stance_records : "text_id"
  saying_texts ||--o{ stance_markers : "text_id"
  stances ||--o{ stance_markers : "stance_id"
  saying_texts ||--o{ idea_words : "text_id"
  statements ||--o{ idea_words : "statement_id"
  saying_texts ||--o{ interpretations : "text_id"
  saying_texts |o..o{ interpretations : "about_id"
  sayings |o..o{ interpretations : "about_id"
  statements |o..o{ interpretations : "about_id"
  stances |o..o{ interpretations : "about_id"
  saying_texts ||--o{ question_replies : "text_id"
  sayings |o--o{ question_replies : "question_id"
  entities |o..o{ question_replies : "asked_who_id"
  characters |o..o{ question_replies : "asked_who_id"
  sayings |o--o{ question_replies : "answer_id"
  sources |o--o{ voices : "source_id"
  works |o--o{ voices : "work_id"
  voices ||--o{ voice_sides : "voice_id"
  groups ||--o{ voice_sides : "group_code"
  voices ||--o{ voice_people : "voice_id"
  entities |o..o{ voice_people : "who_id"
  characters |o..o{ voice_people : "who_id"
  characters |o..o{ profiles : "about_id"
  voices |o..o{ profiles : "about_id"
  stances |o..o{ judgements : "record_id"
  portrayals |o..o{ judgements : "record_id"
  claims |o..o{ judgements : "record_id"
  events |o..o{ judgements : "record_id"
  arguments |o..o{ judgements : "record_id"
  characters |o..o{ judgements : "record_id"
  stances |o..o{ phrase_groups : "record_id"
  claims |o..o{ phrase_groups : "record_id"
  events |o..o{ phrase_groups : "record_id"
  arguments |o..o{ phrase_groups : "record_id"
  portrayals |o..o{ phrase_groups : "record_id"
  groups ||--o{ phrase_groups : "group_code"
  saying_texts ||--o{ unknowns : "text_id"
  saying_texts |o..o{ unknowns : "about_id"
  sayings |o..o{ unknowns : "about_id"
  statements |o..o{ unknowns : "about_id"
  stances |o..o{ unknowns : "about_id"
  sources |o--o{ reading_pass : "source_id"
  works |o--o{ reading_pass : "work_id"
  passages |o..o{ passages_left_out : "passage_id"
  passages |o..o{ passages_left_out : "like_id"
  saying_texts {
    text id PK
    text batch "required"
    int position "required"
    text source_id FK "required"
    text edition_id FK
    json passage_ids FK
    json work_passage_ids FK
    int readers "required"
    text reader "required"
    date read_on "required"
    text note_en
  }
  sayings {
    text id PK
    text text_id FK "required"
    int position "required"
    text inside_id FK
    text words
    text force "required"
    text obtained
    text grammatical_voice
    text answers_id FK
  }
  saying_roles {
    text saying_id PK, FK
    text role PK
    int position PK
    text who "required"
    text who_id FK
    text who_group FK
  }
  statements {
    text id PK
    text scope
    text subject
    json subject_ids FK
    text subject_group FK
    text subject_statement_id FK
    text relation "required"
    text object
    json object_ids FK
    text object_group FK
    text object_statement_id FK
    text kind "required"
    text holds
    text norm
    text amount
    json pieces
    json ideas
    text from_id FK
    bool from_denied
    text to_id FK
    bool to_denied
  }
  stances {
    text id PK
    text text_id FK "required"
    int position "required"
    text saying_id FK "required"
    text statement_id FK "required"
    text stance "required"
    text words "required"
    text claim_id FK
  }
  stance_records {
    text stance_id PK, FK
    text record_id PK, FK
    text how PK
    text text_id FK "required"
  }
  stance_markers {
    text id PK
    text text_id FK "required"
    text words "required"
    text effect "required"
    text stance_id PK, FK
    text reach "required"
  }
  idea_words {
    text text_id PK, FK
    text statement_id PK, FK
    text idea PK
    text word PK
    bool against "required"
  }
  interpretations {
    text id PK
    text text_id FK "required"
    int position "required"
    text about_id FK "required"
    text says_en "required"
    text why_en "required"
    int sure "required"
    text rule_en
    text response
    json accepts_how
    text words
    text reader "required"
    date read_on "required"
    text state "required"
    text checked_by
    date checked_on
  }
  question_replies {
    text id PK
    text text_id FK "required"
    int position "required"
    text question_id FK
    text asked_en
    text asker
    text asked
    text asked_who_id FK
    text answer_id FK
    text met "required"
    text told_by "required"
    text words
    text reader "required"
    date read_on "required"
    text note_en
  }
  voices {
    text id PK
    text source_id FK
    text work_id FK
    text speaker "required"
    text name_es "required"
    text name_en "required"
    text stands "required"
    int year
    text through_es
    text through_en
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  voice_sides {
    text voice_id PK, FK
    text group_code PK, FK
    text stands "required"
    text why_en "required"
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  voice_people {
    text voice_id PK, FK
    text who_id PK, FK
    text how "required"
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  profiles {
    text id PK
    text about_id FK "required"
    text aspect "required"
    text phase "required"
    text value "required"
    text words
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  judgements {
    text id PK
    text record_id FK "required"
    text words
    text matter "required"
    text value "required"
    text reading_1 "required"
    text reading_2
    text covers
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  phrase_groups {
    text id PK
    text record_id FK "required"
    text words "required"
    text group_code FK "required"
    text about "required"
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  unknowns {
    text id PK
    text text_id FK "required"
    int position "required"
    text about_id FK "required"
    text what_en "required"
    text mark "required"
    text note_en
  }
  reading_pass {
    text id PK
    text source_id FK
    text work_id FK
    text section "required"
    text answer "required"
    text why_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
  passages_left_out {
    text passage_id PK, FK
    text why "required"
    text like_id FK
    text note_en
    text reader "required"
    date read_on "required"
    text batch "not published, required"
  }
```

### Los argumentos

- [`argument_texts`](data-dictionary.md#argument_texts), [`arguments`](data-dictionary.md#arguments), [`argument_links`](data-dictionary.md#argument_links), [`argument_readings`](data-dictionary.md#argument_readings).

```mermaid
erDiagram
  sources ||--o{ argument_texts : "source_id"
  actors |o..o{ argument_texts : "speaker_persons"
  places |o--o{ argument_texts : "place_id"
  argument_texts |o..o{ argument_texts : "answers"
  argument_texts ||--o{ arguments : "text_id"
  sources ||--o{ arguments : "source_id"
  arguments ||--o{ argument_links : "from_id"
  arguments ||--o{ argument_links : "to_id"
  arguments |o..o{ argument_readings : "argument_ids"
  argument_texts {
    text id PK
    text batch "required"
    int position "required"
    text source_id FK "required"
    json images "required"
    text speaker_label "required"
    json speaker_persons FK
    text composed_by "required"
    text reaches_us "required"
    text kind "required"
    text for_whom
    text to_whom
    text date_text
    date date_from
    date date_to
    text place
    text place_id FK
    json answers FK
    text reasons
    text discourse
    int discourse_sure
    text discourse_why_es
    text discourse_why_en
    text asks_es
    text asks_en
    text note_es
    text note_en
  }
  arguments {
    text id PK
    text batch "required"
    int position "required"
    text text_id FK "required"
    text source_id FK "required"
    int image "required"
    text words "required"
    text gist_es "required"
    text gist_en
    text group_named
    text kind "required"
    text side "required"
    text act "required"
    bool even_if "required"
    int sure "required"
    int found_by "required"
    text differences
    text note_es
  }
  argument_links {
    text id PK
    text batch "not published, required"
    text from_id FK "required"
    text to_id FK "required"
    text kind "required"
    text basis "required"
    int found_by "required"
    text note_es
  }
  argument_readings {
    text id PK
    text batch "not published, required"
    json argument_ids FK "required"
    text level "required"
    text does_es "required"
    text does_en
    text against_es "required"
    text against_en
    text would_disprove_es "required"
    text would_disprove_en
    text reader "required"
    date read_on "required"
    text state "required"
    text checked_by
    date checked_on
  }
```

### Las obras literarias, con personajes y escenas que no son nadie real

- [`works`](data-dictionary.md#works), [`work_editions`](data-dictionary.md#work_editions), [`characters`](data-dictionary.md#characters), [`episodes`](data-dictionary.md#episodes), [`portrayals`](data-dictionary.md#portrayals).

```mermaid
erDiagram
  groups |o..o{ works : "groups"
  works ||--o{ work_editions : "work_id"
  sources ||--o{ work_editions : "source_id"
  works ||--o{ characters : "work_id"
  groups |o..o{ characters : "groups"
  actors |o--o{ characters : "real_actor_id"
  actors |o--o{ characters : "real_person_id"
  works ||--o{ episodes : "work_id"
  characters |o..o{ episodes : "by_ids"
  characters |o..o{ episodes : "to_ids"
  places |o--o{ episodes : "place_id"
  passages |o..o{ episodes : "passage_ids"
  works ||--o{ portrayals : "work_id"
  passages ||--o{ portrayals : "passage_id"
  characters |o--o{ portrayals : "speaker_id"
  characters |o..o{ portrayals : "about_ids"
  groups |o..o{ portrayals : "groups"
  works {
    text id PK
    text batch "required"
    int position "required"
    text title "required"
    text part_of
    text author "required"
    text form "required"
    text language "required"
    text written
    text first_printed
    text dates_note_es
    text truth "required"
    text discourse "required"
    text read "required"
    text read_note_es "required"
    json groups FK
    text summary_es "required"
    text summary_en "required"
    json refers_to
  }
  work_editions {
    text id PK
    text batch "required"
    int position "required"
    text work_id FK "required"
    text title "required"
    text place "required"
    text printer "required"
    text year "required"
    text edition_kind "required"
    text url "required"
    text page_images_es "required"
    date opened_on "required"
    text read_from "required"
    text reuse "required"
    text holder
    text source_id FK "required"
    text note_es
  }
  characters {
    text id PK
    text batch "required"
    int position "required"
    text work_id FK "required"
    text name "required"
    json other_names
    text kind "required"
    text sex "required"
    text age
    json groups FK
    text summary_es "required"
    text summary_en "required"
    text pages "required"
    text turns_out_es
    text turns_out_en
    text real_actor_id FK
    text real_person_id FK
    text real_person_basis_es
  }
  episodes {
    text id PK
    text batch "required"
    int position "required"
    text work_id FK "required"
    int story_order "required"
    text title_es "required"
    text title_en "required"
    text what_es "required"
    text what_en "required"
    json by_ids FK
    json to_ids FK
    json acts
    text place "required"
    text place_kind "required"
    text place_role "required"
    text place_id FK
    text story_time
    text pages "required"
    json passage_ids FK
  }
  portrayals {
    text id PK
    text batch "required"
    int position "required"
    text work_id FK "required"
    text passage_id FK "required"
    text words "required"
    text voice_in_work "required"
    text speaker_id FK
    text speaker_es
    json about_ids FK
    json groups FK
    text group_named
    text race_word
    text name_use "required"
    json attributes
    json bases
    text gist_es "required"
    text gist_en "required"
    int sure "required"
    int found_by "required"
    text note_es
  }
```

### Códigos, traducciones y datos de la versión

- [`vocabulary`](data-dictionary.md#vocabulary), [`translations`](data-dictionary.md#translations), [`meta`](data-dictionary.md#meta).

```mermaid
erDiagram
  vocabulary {
    text vocabulary PK
    text code PK
    text label_en "required"
    text label_es "required"
    text definition_en
    text family
  }
  translations {
    text text_es PK
    text text_en "required"
    text status "required"
    text kind PK
  }
  meta {
    text key PK
    text value
  }
```

### Archivos de trabajo: se describen aquí y no se publican

- [`records`](data-dictionary.md#records), [`versions`](data-dictionary.md#versions), [`batches`](data-dictionary.md#batches), [`decisions`](data-dictionary.md#decisions), [`withdrawn`](data-dictionary.md#withdrawn), [`discarded`](data-dictionary.md#discarded), [`novelty`](data-dictionary.md#novelty), [`leads`](data-dictionary.md#leads), [`hypotheses`](data-dictionary.md#hypotheses), [`hypothesis_evidence`](data-dictionary.md#hypothesis_evidence), [`objections`](data-dictionary.md#objections), [`place_wordings`](data-dictionary.md#place_wordings).

```mermaid
erDiagram
  actors ||--o{ records : "person_id"
  batches ||--o{ records : "batch"
  entities ||--o{ versions : "entity_id"
  batches ||--o{ versions : "batch"
  sources |o--o{ versions : "source_id"
  decisions |o..o{ withdrawn : "by_decision"
  batches ||--o{ discarded : "batch"
  entities ||--o{ novelty : "about"
  batches ||--o{ novelty : "batch"
  groups |o..o{ leads : "groups"
  batches ||--o{ leads : "batch"
  hypotheses ||--o{ hypothesis_evidence : "hypothesis_id"
  claims |o..o{ hypothesis_evidence : "target_id"
  events |o..o{ hypothesis_evidence : "target_id"
  entities |o..o{ objections : "about"
  places |o--o{ place_wordings : "place_id"
  records {
    text id PK
    text person_id FK "required"
    text batch FK "required"
    text local_key "required"
    text name
    text descriptor
    text sex
    text level "required"
    text reason
    text summary_es
    text life_story_es
    text not_to_confuse_with
    text note
  }
  versions {
    text id PK
    text entity_id FK "required"
    text batch FK "required"
    text local_key "required"
    text title_es "required"
    text description_es
    text source_id FK
    text page
    text method
    text speaker
    text speaker_name
    number reading_confidence
    number interpretation_confidence
    text status "required"
    text note
  }
  batches {
    text batch PK
    text study
    text created_on "required"
    text created_by "required"
    text model
    json reports
    text notes
  }
  decisions {
    text id PK
    text type "required"
    text decided_on "required"
    text author "required"
    number probability
    text reason
    json data "required"
    bool in_force "required"
  }
  withdrawn {
    text id PK
    text kind "required"
    text code
    text reason "required"
    text text
    text by_decision FK
    text withdrawn_on
  }
  discarded {
    text what "required"
    text reason
    text batch FK "required"
  }
  novelty {
    text about FK "required"
    number probability
    text scope
    text note
    text published_in
    text batch FK "required"
  }
  leads {
    text what "required"
    json groups FK
    text date_text
    text place
    text seen_in "required"
    text cited_work
    text note
    text batch FK "required"
  }
  hypotheses {
    text id PK
    text topic "required"
    text kind
    text thesis "required"
    text period
    json rivals
    text what_would_change_it
    text status "required"
  }
  hypothesis_evidence {
    text hypothesis_id FK "required"
    text side "required"
    text target_id FK
    text text
    bool fallen "required"
  }
  objections {
    text id PK
    text about FK "required"
    text kind "required"
    text raised_by
    text raised_on
    text text
    text answer
    text state "required"
  }
  place_wordings {
    text wording "required"
    int n "required"
    text place_id FK
    number confidence
    text reason
  }
```

## Uniones que SQLite no declara

No se pueden declarar un campo con una lista de identificadores, uno que puede llevar a varias tablas ni las tablas que se guardan a partir de una vista. Unen igualmente.

| Campo | Lleva a |
|---|---|
| `institution_mentions.record_id` | `claims`, `event_impacts` |
| `redirects.record_id` | `records`, `versions` |
| `redirects.person_id` | `actors` |
| `redirects.entity_id` | `entities`, `places` |
| `claim_links.other_id` | `claims` |
| `claims.on_behalf_of` | `entities`, o palabras sueltas |
| `claims.decided_by` | `entities`, o palabras sueltas |
| `claims.heard_from` | `entities`, o palabras sueltas |
| `claims.subject_record` | `records` |
| `claims.object_record` | `records` |
| `actors.groups` | `groups` |
| `works.groups` | `groups` |
| `characters.groups` | `groups` |
| `portrayals.groups` | `groups` |
| `searches.groups` | `groups` |
| `leads.groups` | `groups` |
| `event_impacts.version_id` | `versions` |
| `argument_texts.speaker_persons` | `actors` |
| `argument_texts.answers` | `argument_texts` |
| `argument_readings.argument_ids` | `arguments` |
| `episodes.by_ids` | `characters` |
| `episodes.to_ids` | `characters` |
| `episodes.passage_ids` | `passages` |
| `portrayals.about_ids` | `characters` |
| `passages_left_out.passage_id` | `passages` |
| `passages_left_out.like_id` | `passages` |
| `saying_texts.passage_ids` | `passages` |
| `saying_texts.work_passage_ids` | `passages` |
| `saying_roles.who_id` | `entities`, `characters` |
| `voice_people.who_id` | `entities`, `characters` |
| `profiles.about_id` | `characters`, `voices` |
| `judgements.record_id` | `stances`, `portrayals`, `claims`, `events`, `arguments`, `characters` |
| `question_replies.asked_who_id` | `entities`, `characters` |
| `statements.subject_ids` | `entities`, `characters` |
| `statements.object_ids` | `entities`, `characters` |
| `stance_records.record_id` | `arguments`, `portrayals`, `events` |
| `interpretations.about_id` | `saying_texts`, `sayings`, `statements`, `stances` |
| `unknowns.about_id` | `saying_texts`, `sayings`, `statements`, `stances` |
| `trait_ideas.record_id` | `claims`, `events`, `arguments`, `portrayals` |
| `phrase_groups.record_id` | `stances`, `claims`, `events`, `arguments`, `portrayals` |
| `corrections.about` | `entities`, `sources`, `claims`, `passages`, `argument_texts`, `arguments`, `works`, `characters`, `portrayals`, `saying_texts`, `interpretations`, o cualquier otra ficha con identificador |
| `objections.about` | `entities` |
| `hypothesis_evidence.target_id` | `claims`, `events` |
| `withdrawn.by_decision` | `decisions` |
| `cases.who_id` | `entities` |
| `cases.event_id` | `events` |
| `cases.claim_id` | `claims` |
| `cases.source_id` | `sources` |
| `event_sizes.event_id` | `events` |
| `stops.who_id` | `entities` |
| `stops.place_id` | `places` |
| `stops.event_id` | `events` |
| `stops.claim_id` | `claims` |
| `stops.source_id` | `sources` |
| `life_stops.who_id` | `lives` |
| `life_stops.place_id` | `places` |
| `life_stops.event_id` | `events` |
| `life_stops.claim_id` | `claims` |
| `life_stops.source_id` | `sources` |
| `life_stops.person_id` | `actors` |
| `route_steps.who_id` | `entities` |
| `route_steps.from_place_id` | `places` |
| `route_steps.to_place_id` | `places` |
| `route_steps.from_claim_id` | `claims` |
| `route_steps.to_claim_id` | `claims` |
| `life_route_steps.who_id` | `lives` |
| `life_route_steps.from_place_id` | `places` |
| `life_route_steps.to_place_id` | `places` |
| `life_route_steps.from_claim_id` | `claims` |
| `life_route_steps.to_claim_id` | `claims` |
| `life_route_steps.from_person_id` | `actors` |
| `life_route_steps.to_person_id` | `actors` |

Hay dos uniones más que van por el texto y no por un identificador. Un campo con códigos se une a `vocabulary` por el nombre de la lista y el código. Un texto nuestro en español se une a `translations.text_es` por el propio texto, con `kind` = `ours`, y las palabras citadas de un documento con `kind` = `quotation`.

## Tablas que se guardan a partir de una vista

- `redirects`: todos los identificadores que ha tenido una persona, y los de los hechos, colectivos y lugares que se unieron a otro. Sale de las tablas de trabajo `records` y `versions` y de la lista de lugares unidos.
- `cases`: la vista `v_cases`, guardada.
- `event_sizes`: la vista `v_event_size_range`, guardada.
- `stops`: la vista `v_stops`, guardada.
- `route_steps`: la vista `v_route_steps`, guardada.
- `life_stops`: la vista `v_life_stops`, guardada.
- `life_route_steps`: la vista `v_life_route_steps`, guardada.

Las 75 vistas no tienen datos propios y no se dibujan. Están en el [diccionario de datos](data-dictionary.md#views).
