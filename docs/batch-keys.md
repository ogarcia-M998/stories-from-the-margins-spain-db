# What may be written in a batch

> **In this repository**, new material goes in a folder of `contributions/`, is checked with `tools/check_batch.py`, and is loaded by whoever keeps the database. `tools/build.py`, `tools/correct.py` and `data/decisions/` belong to the working files: to correct or join what is already here, use `corrections` in your batch, or open an issue. Start with the [full prompt](../prompts/full-prompt.md).

*Generated from the program that checks the batches, by `tools/document.py`. Do not edit by hand.*

Any other key is refused. How to use them: [extraction guide](EXTRACTION_GUIDE.md).

## root

Goes in: the file itself.

| Key | Type | Required |
|---|---|---|
| `schema` | number | yes |
| `batch` | text | yes |
| `study` | code [study](data-dictionary.md#codes-study) | yes |
| `created_on` | text | yes |
| `created_by` | text | yes |
| `model` | text |  |
| `reports` | list of texts | yes |
| `notes` | text |  |
| `sources` | block, see below |  |
| `persons` | block, see below |  |
| `collectives` | block, see below |  |
| `events` | block, see below |  |
| `claims` | block, see below |  |
| `corrections` | block, see below |  |
| `novelty` | block, see below |  |
| `discarded` | block, see below |  |
| `not_same` | block, see below |  |
| `passages` | block, see below |  |
| `links` | block, see below |  |
| `checks` | block, see below |  |
| `readings` | block, see below |  |
| `source_remarks` | block, see below |  |
| `primary_sources` | block, see below |  |
| `leads` | block, see below |  |
| `objections` | block, see below |  |
| `searches` | block, see below |  |
| `rules_invoked` | block, see below |  |
| `group_bases` | block, see below |  |
| `group_consequences` | block, see below |  |
| `group_attributes` | block, see below |  |
| `basis_readings` | block, see below |  |
| `place_names` | block, see below |  |
| `place_relations` | block, see below |  |
| `institutions` | block, see below |  |
| `institution_relations` | block, see below |  |
| `institution_powers` | block, see below |  |
| `institution_acts` | block, see below |  |
| `source_makers` | block, see below |  |

## source

Goes in: `sources`, an object: key → source.

| Key | Type | Required |
|---|---|---|
| `id` | text |  |
| `shelfmark` | text |  |
| `title` | text |  |
| `type` | code [source_type](data-dictionary.md#codes-source_type) |  |
| `date` | date |  |
| `url` | text |  |
| `pares_id` | text |  |
| `method` | code [method](data-dictionary.md#codes-method) | yes |
| `page` | text |  |
| `note` | text |  |
| `copy_of` | key or identifier |  |
| `read_in` | list of texts |  |
| `reuse` | code [reuse](data-dictionary.md#codes-reuse) |  |
| `credit` | text |  |
| `found_by` | text |  |
| `role` | code [source_role](data-dictionary.md#codes-source_role) |  |

## person

Goes in: `persons`, an object: key → person.

| Key | Type | Required |
|---|---|---|
| `id` | text |  |
| `name` | text |  |
| `descriptor` | text |  |
| `sex` | code [sex](data-dictionary.md#codes-sex) |  |
| `level` | code [level](data-dictionary.md#codes-level) | yes |
| `reason` | text |  |
| `study` | list of codes [study](data-dictionary.md#codes-study) |  |
| `spellings` | list of texts |  |
| `aliases` | list of texts |  |
| `names` | list of [name](#name) |  |
| `summary_es` | text |  |
| `summary_en` | text |  |
| `life_story_es` | text |  |
| `life_story_en` | text |  |
| `translation_status` | text |  |
| `not_to_confuse_with` | text |  |
| `note` | text |  |

## name

Goes in: `names` of a person.

| Key | Type | Required |
|---|---|---|
| `wording` | text | yes |
| `type` | code [name_type](data-dictionary.md#codes-name_type) | yes |
| `source` | key or identifier |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `date` | date |  |
| `doubtful` | true or false |  |

## collective

Goes in: `collectives`, an object.

| Key | Type | Required |
|---|---|---|
| `id` | text |  |
| `description_es` | text | yes |
| `description_en` | text |  |
| `life_story_es` | text |  |
| `life_story_en` | text |  |
| `type` | code [collective_type](data-dictionary.md#codes-collective_type) |  |
| `sex` | code [sex](data-dictionary.md#codes-sex) |  |
| `place` | text |  |
| `date` | date |  |
| `groups` | list of codes [group](data-dictionary.md#codes-groups) |  |
| `level` | code [level](data-dictionary.md#codes-level) |  |
| `source` | key or identifier |  |
| `page` | text |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `speaker_id` | key, identifier or plain words |  |
| `note` | text |  |

## event

Goes in: `events`, an object.

| Key | Type | Required |
|---|---|---|
| `id` | text |  |
| `title_es` | text | yes |
| `title_en` | text |  |
| `type` | code [event_type](data-dictionary.md#codes-event_type) | yes |
| `subtype` | text |  |
| `freedom` | code [freedom](data-dictionary.md#codes-freedom) |  |
| `date` | date | yes |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `date_as_written` | text |  |
| `calendar` | code [calendar](data-dictionary.md#codes-calendar) |  |
| `date_basis` | code [date_basis](data-dictionary.md#codes-date_basis) |  |
| `place` | text |  |
| `place_role` | code [place_role](data-dictionary.md#codes-place_role) |  |
| `place_words` | text |  |
| `place_confidence` | 0 to 100 |  |
| `places` | list of [place](#place) |  |
| `place_affected` | text |  |
| `places_affected` | list of [place](#place) |  |
| `reality` | code [reality](data-dictionary.md#codes-reality) | yes |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `speaker_id` | key, identifier or plain words |  |
| `level` | code [level](data-dictionary.md#codes-level) | yes |
| `reason` | text |  |
| `groups` | list of codes [group](data-dictionary.md#codes-groups) |  |
| `absent_groups` | list of codes [group](data-dictionary.md#codes-groups) |  |
| `offences` | list of codes [offence](data-dictionary.md#codes-offence) |  |
| `impacts` | list of [impact](#impact) |  |
| `description_es` | text | yes |
| `description_en` | text |  |
| `translation_status` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `method` | code [method](data-dictionary.md#codes-method) |  |
| `quote` | text |  |
| `quote_language` | text |  |
| `quote_en` | text |  |
| `reading_confidence` | 0 to 100 |  |
| `interpretation_confidence` | 0 to 100 |  |
| `status` | code [status](data-dictionary.md#codes-status) |  |
| `response` | code [response](data-dictionary.md#codes-response) |  |
| `assumed` | list of texts |  |
| `note` | text |  |

## impact

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `group_code` | code [group](data-dictionary.md#codes-groups) |  |
| `domain` | code [domain](data-dictionary.md#codes-domain) | yes |
| `direction` | code [direction](data-dictionary.md#codes-direction) | yes |
| `mechanism` | code [mechanism](data-dictionary.md#codes-mechanism) |  |
| `grounds` | list of codes [grounds](data-dictionary.md#codes-grounds) |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `applies_to_sex` | code [sex](data-dictionary.md#codes-sex) |  |
| `scope_ordered` | code [scope](data-dictionary.md#codes-scope) |  |
| `scope_documented` | code [scope](data-dictionary.md#codes-scope) |  |
| `basis` | code [impact_basis](data-dictionary.md#codes-impact_basis) | yes |
| `compared_with` | text |  |
| `target` | text |  |
| `agent` | text |  |
| `agent_kind` | code [agent_kind](data-dictionary.md#codes-agent_kind) |  |
| `quote` | text |  |
| `note` | text |  |

## claim

Goes in: `claims`, a list.

| Key | Type | Required |
|---|---|---|
| `id` | text |  |
| `key` | text |  |
| `subject` | key or identifier | yes |
| `predicate` | code [predicate](data-dictionary.md#codes-predicate) | yes |
| `object` | key or identifier |  |
| `value` | text |  |
| `term` | text |  |
| `term_unconfirmed` | text |  |
| `contrast` | text |  |
| `tie_kind` | code [tie_kind](data-dictionary.md#codes-tie_kind) |  |
| `date` | date |  |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `date_said` | date |  |
| `date_as_written` | text |  |
| `calendar` | code [calendar](data-dictionary.md#codes-calendar) |  |
| `date_basis` | code [date_basis](data-dictionary.md#codes-date_basis) |  |
| `sequence` | number |  |
| `duration` | text |  |
| `why` | text |  |
| `place` | text |  |
| `place_words` | text |  |
| `place_confidence` | 0 to 100 |  |
| `places` | list of [place](#place) |  |
| `presence` | code [presence](data-dictionary.md#codes-presence) |  |
| `journey` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `method` | code [method](data-dictionary.md#codes-method) |  |
| `quote` | text |  |
| `quote_language` | text |  |
| `quote_en` | text |  |
| `reading_confidence` | 0 to 100 |  |
| `interpretation_confidence` | 0 to 100 |  |
| `modality` | code [modality](data-dictionary.md#codes-modality) |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `speaker_id` | key, identifier or plain words |  |
| `on_behalf_of` | key, identifier or plain words |  |
| `heard_from` | key, identifier or plain words |  |
| `said_in` | key or identifier |  |
| `decided_by` | key, identifier or plain words |  |
| `coercion` | code [coercion](data-dictionary.md#codes-coercion) |  |
| `stance` | code [stance](data-dictionary.md#codes-stance) |  |
| `grounds` | list of codes [grounds](data-dictionary.md#codes-grounds) |  |
| `basis` | code [basis](data-dictionary.md#codes-basis) |  |
| `probability` | 0 to 100 |  |
| `arguments` | list of texts |  |
| `status` | code [status](data-dictionary.md#codes-status) |  |
| `reason` | text |  |
| `superseded_by` | list of texts |  |
| `rests_on` | list of texts |  |
| `answers` | list of texts |  |
| `answered_by` | list of texts |  |
| `rival_of` | list of texts |  |
| `same_statement` | list of texts |  |
| `alternative_reading` | text |  |
| `exclude_from_dates` | true or false |  |
| `assumed` | list of texts |  |
| `money` | list of [money](#money) |  |
| `measures` | list of [measure](#measure) |  |
| `codes` | block, see below |  |
| `offences` | list of [offence](#offence) |  |
| `outcomes` | list of [outcome](#outcome) |  |
| `penalties` | list of [penalty](#penalty) |  |
| `harms` | list of [harm](#harm) |  |
| `note` | text |  |

## place

Goes in: rival `places` of a claim or event.

| Key | Type | Required |
|---|---|---|
| `place` | text | yes |
| `confidence` | 0 to 100 |  |
| `reason` | text |  |

## money

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `kind` | code [money_kind](data-dictionary.md#codes-money_kind) | yes |
| `amount` | text | yes |
| `system` | code [money_system](data-dictionary.md#codes-money_system) |  |
| `system_inferred` | true or false |  |
| `direction` | code [money_direction](data-dictionary.md#codes-money_direction) |  |
| `per` | code [per](data-dictionary.md#codes-per) |  |
| `times` | number |  |
| `for_how_many` | number |  |
| `payment` | code [payment](data-dictionary.md#codes-payment) |  |
| `asset` | code [asset](data-dictionary.md#codes-asset) |  |
| `part` | true or false |  |
| `of_sex` | code [sex](data-dictionary.md#codes-sex) |  |
| `joint` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `counterpart` | key or identifier |  |
| `each` | true or false |  |
| `collected_by` | key or identifier |  |
| `paid_by` | code [payer](data-dictionary.md#codes-payer) |  |

## measure

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `aspect` | code [aspect](data-dictionary.md#codes-aspect) | yes |
| `amount` | text | yes |
| `origin` | code [figure_origin](data-dictionary.md#codes-figure_origin) | yes |
| `formula` | text |  |
| `per` | code [per](data-dictionary.md#codes-per) |  |
| `sex` | code [sex](data-dictionary.md#codes-sex) |  |
| `part` | true or false |  |
| `out_of` | text |  |
| `out_of_id` | key or identifier |  |
| `words` | text |  |
| `our_words` | text |  |

## offence

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `code` | code [offence](data-dictionary.md#codes-offence) | yes |
| `words` | text |  |
| `our_words` | text |  |
| `act` | text |  |
| `degree` | code [degree](data-dictionary.md#codes-degree) |  |
| `derived` | true or false |  |

## outcome

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `code` | code [outcome](data-dictionary.md#codes-outcome) | yes |
| `date` | date |  |
| `words` | text |  |
| `our_words` | text |  |
| `derived` | true or false |  |

## harm

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `code` | code [harm](data-dictionary.md#codes-harm) | yes |
| `words` | text |  |
| `our_words` | text |  |

## penalty

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `kind` | code [penalty](data-dictionary.md#codes-penalty) | yes |
| `amount` | text |  |
| `each` | true or false |  |
| `joint` | text |  |
| `places` | list of texts |  |
| `place_sense` | code [presence](data-dictionary.md#codes-presence) |  |
| `state` | code [penalty_state](data-dictionary.md#codes-penalty_state) | yes |
| `condition` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `derived` | true or false |  |

## code

Goes in: the claim or event that holds it.

| Key | Type | Required |
|---|---|---|
| `code` | text | yes |
| `words` | text |  |

## passage

Goes in: `passages`, a list.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `source` | key or identifier | yes |
| `read_in_source` | key or identifier |  |
| `page` | text |  |
| `folio` | text |  |
| `image_from` | number |  |
| `image_to` | number |  |
| `position` | code [position](data-dictionary.md#codes-position) |  |
| `hand` | text |  |
| `text` | text | yes |
| `languages` | list of texts |  |
| `words_by` | code [words_by](data-dictionary.md#codes-words_by) | yes |
| `read_from` | code [read_from](data-dictionary.md#codes-read_from) | yes |
| `reader` | code [reader](data-dictionary.md#codes-reader) |  |
| `read_on` | text |  |
| `transcription_rules` | list of codes [transcription_rule](data-dictionary.md#codes-transcription_rule) |  |
| `image_hash` | text |  |

## link

Goes in: `links`, a list: a claim or event joined to a passage that already exists.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `passage` | text | yes |
| `relation` | code [relation](data-dictionary.md#codes-relation) | yes |
| `words` | text |  |
| `words_en` | text |  |
| `page` | text |  |
| `reason` | text | yes |

## check

Goes in: `checks`, a list: a second reading.

| Key | Type | Required |
|---|---|---|
| `passage` | text | yes |
| `second_passage` | text |  |
| `blind` | true or false |  |
| `result` | code [check_result](data-dictionary.md#codes-check_result) | yes |
| `differing_words` | text |  |
| `preferred` | text |  |
| `reason` | text |  |
| `reader` | code [reader](data-dictionary.md#codes-reader) | yes |
| `checked_on` | text | yes |

## reading

Goes in: `readings`, a list.

| Key | Type | Required |
|---|---|---|
| `source` | key or identifier | yes |
| `images_read` | text |  |
| `images_not_read` | text |  |
| `not_found` | text |  |
| `copied` | code [extent_copied](data-dictionary.md#codes-extent_copied) |  |
| `not_copied` | text |  |
| `reader` | code [reader](data-dictionary.md#codes-reader) |  |
| `read_on` | text |  |
| `report` | text |  |

## lead

Goes in: `leads`, a list.

| Key | Type | Required |
|---|---|---|
| `what` | text | yes |
| `groups` | list of codes [group](data-dictionary.md#codes-groups) |  |
| `date` | date |  |
| `place` | text |  |
| `seen_in` | text | yes |
| `cited_work` | text |  |
| `note` | text |  |

## source_remark

Goes in: `source_remarks`, a list.

| Key | Type | Required |
|---|---|---|
| `source` | key or identifier | yes |
| `kind` | code [remark](data-dictionary.md#codes-remark) | yes |
| `value` | text |  |
| `other_source` | key or identifier |  |
| `words` | text |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) |  |
| `reason` | text |  |

## search

Goes in: `searches`, a list.

| Key | Type | Required |
|---|---|---|
| `id` | text | yes |
| `question` | text | yes |
| `where_searched` | text | yes |
| `series` | text |  |
| `territory` | list of texts |  |
| `period` | text | yes |
| `route` | text |  |
| `terms` | list of texts |  |
| `chosen_by` | code [chosen_by](data-dictionary.md#codes-chosen_by) | yes |
| `unit` | text |  |
| `units_total` | number |  |
| `units_read` | number |  |
| `units_with_findings` | number |  |
| `count_note` | text |  |
| `status` | code [search_status](data-dictionary.md#codes-search_status) | yes |
| `limits` | text |  |
| `groups` | list of codes [group](data-dictionary.md#codes-groups) |  |
| `report` | text |  |

## rule_invoked

Goes in: `rules_invoked`, a list.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `rule` | text | yes |
| `rule_event` | key or identifier |  |
| `rule_source` | key or identifier |  |
| `given_as` | code [rule_given](data-dictionary.md#codes-rule_given) | yes |
| `rule_read` | code [rule_read](data-dictionary.md#codes-rule_read) | yes |
| `words` | text |  |
| `our_words` | text |  |
| `invoked_by` | code [speaker](data-dictionary.md#codes-speaker) | yes |
| `invoked_by_name` | text |  |
| `only_known_from_this_side` | true or false |  |
| `note` | text |  |

## group_basis

Goes in: `group_bases`, a list.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `argument` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `group` | code [group](data-dictionary.md#codes-groups) |  |
| `group_named` | text |  |
| `basis` | code [grounds](data-dictionary.md#codes-grounds) | yes |
| `words` | text | yes |
| `told` | code [basis_told](data-dictionary.md#codes-basis_told) | yes |
| `use` | code [basis_use](data-dictionary.md#codes-basis_use) | yes |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) | yes |
| `speaker_name` | text |  |
| `sure` | number | yes |
| `found_by` | number |  |
| `note` | text |  |

## group_consequence

Goes in: `group_consequences`, a list.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `claim` | text |  |
| `event` | text |  |
| `argument` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `group` | code [group](data-dictionary.md#codes-groups) |  |
| `group_named` | text |  |
| `domain` | code [domain](data-dictionary.md#codes-domain) |  |
| `direction` | code [direction](data-dictionary.md#codes-direction) | yes |
| `words` | text | yes |
| `told` | code [basis_told](data-dictionary.md#codes-basis_told) | yes |
| `stance` | code [consequence_stance](data-dictionary.md#codes-consequence_stance) | yes |
| `even_if` | true or false |  |
| `undoes` | text |  |
| `basis_words` | text |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) | yes |
| `speaker_name` | text |  |
| `act_by` | text |  |
| `only_known_from_this_side` | true or false |  |
| `sure` | number | yes |
| `found_by` | number |  |
| `note` | text |  |

## group_attribute

Goes in: `group_attributes`, a list.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `argument` | text |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `group` | code [group](data-dictionary.md#codes-groups) |  |
| `group_named` | text |  |
| `what_es` | text | yes |
| `what_en` | text | yes |
| `words` | text | yes |
| `told` | code [basis_told](data-dictionary.md#codes-basis_told) | yes |
| `stance` | code [attribute_stance](data-dictionary.md#codes-attribute_stance) | yes |
| `of_whom` | code [attribute_of](data-dictionary.md#codes-attribute_of) |  |
| `speaker` | code [speaker](data-dictionary.md#codes-speaker) | yes |
| `speaker_name` | text |  |
| `sure` | number | yes |
| `found_by` | number |  |
| `note` | text |  |

## basis_reading

Goes in: `basis_readings`, a list.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `argument` | text |  |
| `source` | key or identifier | yes |
| `group` | code [group](data-dictionary.md#codes-groups) |  |
| `group_named` | text |  |
| `result` | code [basis_reading](data-dictionary.md#codes-basis_reading) | yes |
| `words_seen` | code [words_seen](data-dictionary.md#codes-words_seen) | yes |
| `same_words_as` | text |  |
| `found_by` | number |  |
| `note` | text |  |

## place_name

Goes in: `place_names`, a list: how a place was called at a date.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `place` | text | yes |
| `name` | text | yes |
| `language` | text |  |
| `kind` | code [place_name_kind](data-dictionary.md#codes-place_name_kind) | yes |
| `date` | date |  |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `words` | text |  |
| `note` | text |  |

## place_relation

Goes in: `place_relations`, a list: what a place was part of, and who ruled it, at a date.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `place` | text | yes |
| `relation` | code [place_relation](data-dictionary.md#codes-place_relation) | yes |
| `other_place` | text |  |
| `collective` | key or identifier |  |
| `date` | date |  |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `event` | key or identifier |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `sure` | number | yes |
| `note` | text |  |

## institution

Goes in: `institutions`, a list: what a collective is as an institution, and its names.

| Key | Type | Required |
|---|---|---|
| `collective` | key or identifier | yes |
| `kind` | code [institution_kind](data-dictionary.md#codes-institution_kind) | yes |
| `unit` | code [institution_unit](data-dictionary.md#codes-institution_unit) | yes |
| `names` | list of texts |  |
| `note` | text |  |

## institution_relation

Goes in: `institution_relations`, a list: whom it answered to, where it sat, over what.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `institution` | key or identifier | yes |
| `relation` | code [institution_relation](data-dictionary.md#codes-institution_relation) | yes |
| `other` | key or identifier |  |
| `place` | text |  |
| `matter` | text |  |
| `date` | date |  |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `event` | key or identifier |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `sure` | number | yes |
| `note` | text |  |

## institution_power

Goes in: `institution_powers`, a list: what it could do.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `institution` | key or identifier | yes |
| `power` | code [power](data-dictionary.md#codes-power) | yes |
| `stance` | code [power_stance](data-dictionary.md#codes-power_stance) | yes |
| `over` | text |  |
| `limits` | text |  |
| `date` | date |  |
| `date_end` | date |  |
| `date_kind` | code [date_kind](data-dictionary.md#codes-date_kind) |  |
| `rule_event` | key or identifier |  |
| `source` | key or identifier | yes |
| `page` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `sure` | number | yes |
| `note` | text |  |

## institution_act

Goes in: `institution_acts`, a list: what it did in a claim or an event, through whom.

| Key | Type | Required |
|---|---|---|
| `key` | text |  |
| `claim` | text |  |
| `event` | text |  |
| `institution` | key or identifier |  |
| `body_named` | text |  |
| `office` | text |  |
| `person` | key or identifier |  |
| `person_named` | text |  |
| `role` | code [institution_role](data-dictionary.md#codes-institution_role) | yes |
| `basis` | code [act_basis](data-dictionary.md#codes-act_basis) | yes |
| `source` | key or identifier | yes |
| `page` | text |  |
| `words` | text |  |
| `our_words` | text |  |
| `sure` | number | yes |
| `note` | text |  |

## source_maker

Goes in: `source_makers`, a list: who made a document.

| Key | Type | Required |
|---|---|---|
| `source` | key or identifier | yes |
| `institution` | key or identifier |  |
| `kind` | code [institution_kind](data-dictionary.md#codes-institution_kind) |  |
| `role` | code [maker_role](data-dictionary.md#codes-maker_role) | yes |
| `basis` | code [act_basis](data-dictionary.md#codes-act_basis) | yes |
| `words` | text |  |
| `sure` | number | yes |
| `note` | text |  |

## primary_source

Goes in: `primary_sources`, a list.

| Key | Type | Required |
|---|---|---|
| `claim` | text |  |
| `event` | text |  |
| `source` | key or identifier | yes |
| `primary_source` | key or identifier |  |
| `reference` | text |  |
| `page` | text |  |
| `url` | text |  |
| `stated_by` | code [speaker](data-dictionary.md#codes-speaker) | yes |
| `note` | text |  |

## correction

Goes in: `corrections`, a list.

| Key | Type | Required |
|---|---|---|
| `about` | key or identifier | yes |
| `what` | text | yes |
| `before` | text |  |
| `after` | text |  |
| `cause` | code [correction_cause](data-dictionary.md#codes-correction_cause) | yes |
| `reason` | text |  |
| `file` | text |  |
| `corrected_on` | text |  |

## novelty

Goes in: `novelty`, a list.

| Key | Type | Required |
|---|---|---|
| `about` | key or identifier | yes |
| `probability` | 0 to 100 |  |
| `scope` | text |  |
| `note` | text |  |
| `published_in` | text |  |

## discarded

Goes in: `discarded`, a list.

| Key | Type | Required |
|---|---|---|
| `what` | text | yes |
| `reason` | text |  |

## objection

Goes in: `objections`, a list.

| Key | Type | Required |
|---|---|---|
| `about` | text | yes |
| `kind` | code [objection](data-dictionary.md#codes-objection) | yes |
| `raised_by` | text |  |
| `raised_on` | text | yes |
| `text` | text | yes |
| `answer` | text |  |
| `state` | code [objection_state](data-dictionary.md#codes-objection_state) | yes |

## not_same

Goes in: `not_same`, a list.

| Key | Type | Required |
|---|---|---|
| `ids` | list of texts | yes |
| `reason` | text | yes |
