# How the schema has changed

Every version of the structure of this database, what each step changed, by which means, and what was checked. The tables of today are in [SCHEMA.md](SCHEMA.md) and [data-dictionary.md](data-dictionary.md).

## Two numbers

- **Schema** (now 3): the shape of the files in which material is entered. It is the field `schema` of every batch and the row `schema` of the table `meta`. It changes only when old files can no longer be read as they are.
- **Release** (such as 6.0.43): one state of the data. A release may add tables, columns, views or codes without changing the number of the schema, because old files still enter.

Within schema 3, **what exists is not removed or given another meaning**. New things are added beside it. If something must go, it is announced here with the way to get the same answer.

## Before publication

The first four steps happened on 23 and 24 December 2026, before the first public release. The working files of those versions are kept and are not public. The exact list of tables, columns and codes of each step from schema 2 on is in [releases/schema-before-publication.json](../releases/schema-before-publication.json).

| Step | What changed | How | What was checked |
|---|---|---|---|
| **Schema 1** | The first version. Names of fields and codes in Spanish | | 257 entries at random against our reading reports: 6 errors, 19 inaccuracies |
| **1 to 2** | All tables, fields and codes renamed to English. No change in what the data says | One program, from one table of names: [SCHEMA_RENAMES.md](SCHEMA_RENAMES.md) | Every identifier kept |
| **2 to 3** (release 3.0) | From 36 tables to 44, from 410 columns to 475. The words of documents left the claims and became `passages`, with their place in `passage_locations`. Each version of an event stands beside the others (`versions`). New tables for penalties, measures, rival places, links between claims and what was withdrawn. Our words were put apart from those of the source (`our_words`, `term_unconfirmed`). New columns: who is on whose behalf, in what act something was said, the order and meaning of stops, calendars | One program that wrote schema 3 from schema 2, and nine short ones for places, routes, doubts and groups | Records and claims compared one by one with version 2. What could not be known stayed empty or was marked `assumed`, `derived` or `term_unconfirmed` |
| **3.0 to 4.0** | Second review. New: `compared_with`, `named_by`, `offences` of an event, `of_sex`, `found_by`; saved tables `stops` and `route_steps`. Some codes renamed, listed at the end of [SCHEMA_RENAMES.md](SCHEMA_RENAMES.md). 1,044 effects of events reread, 602 changed | One-use programs, safe to run twice | No identifier of a person, event, group or claim entered by a reader was lost. 32 claims made by the program itself went, because the name they gave was a charge |
| **4.0 to 5.0** | Third review. New: `translations`, `claim_trades`, `cases`, `event_sizes`, `group_counts`; `why`, `condition`, the speaker and source of each spelling. 1,210 names and 392 charges that were our wording were moved to fields that say so | The same | Each fault found became a permanent test |
| **5.0 to 6.0** | Fourth and fifth reviews. `another_stop_may_fall_between` in routes. The rule that hid names was removed, with its fields `sensitive` and `sensitive_level` and its table `passage_sensitivity`: every name is published as the papers give it | The same | The same people, rows and identifiers as before |

The answers to the reviews, point by point, are in the working files.

## Since the first public release

Made from the public files themselves: each release is compared with the one before. The full list of every release, with its commit, checksum and number of rows, is in [releases/releases.json](../releases/releases.json).

<!-- made by tools/release_files.py -->
| Release | Date | Tables | Columns | What changed |
|---|---|---|---|---|
| 6.0.0 | 2026-12-24 | 35 | 452 | First public release. The starting point |
| 6.0.1 to 6.0.3 | 2026-12-24 | 35 | 452 | Nothing |
| 6.0.4 | 2026-12-25 | 36 | 461 | new tables: `primary_sources` |
| 6.0.5 to 6.0.18 | 2026-12-25 | 36 | 461 | Nothing |
| 6.0.19 | 2026-12-25 | 36 | 461 | new views: `v_event_reach` |
| 6.0.20 | 2026-12-25 | 36 | 461 | Nothing |
| 6.0.21 | 2026-12-25 | 36 | 462 | new columns: `claims.arguments` |
| 6.0.22 to 6.0.32 | 2026-12-25 | 36 | 462 | Nothing |
| 6.0.33 | 2026-12-25 | 37 | 469 | new tables: `corrections` |
| 6.0.34 to 6.0.39 | 2026-12-25 | 37 | 469 | Nothing |
| 6.0.40 | 2026-12-25 | 42 | 562 | new tables: `life_clashes`, `life_persons`, `life_route_steps`, `life_stops`, `lives`; new views: `v_life_route_steps`, `v_life_stops`; new codes: `decision_type:same_life`, `life_clash:age`, `life_clash:date`, `life_clash:other`, `life_clash:place`, `life_clash:sex`; new columns: `persons.life_id` |
| 6.0.41 | 2026-12-25 | 46 | 620 | new tables: `argument_links`, `argument_readings`, `argument_texts`, `arguments`; new codes: `argument_act:asks`, `argument_act:doubts`, `argument_act:orders`, `argument_act:states`, `argument_kind:character`, `argument_kind:comparison`, `argument_kind:harm`, `argument_kind:measure`, `argument_kind:motive`, `argument_kind:origin`, `argument_kind:right`, `argument_kind:status`, `argument_kind:worth`, `argument_link_basis:inferred`, `argument_link_basis:stated`, `argument_link_kind:answers`, `argument_link_kind:decides_on`, `argument_link_kind:takes_up`, `argument_side:against`, `argument_side:for`, `argument_side:neither`, `argument_side:unclear`, `argument_text_kind:answer`, `argument_text_kind:appeal`, `argument_text_kind:claim`, `argument_text_kind:deed`, `argument_text_kind:letter`, `argument_text_kind:order`, `argument_text_kind:petition`, `argument_text_kind:power_of_attorney`, `argument_text_kind:reply`, `argument_text_kind:report`, `argument_text_kind:ruling`, `argument_text_kind:statement`, `argument_text_kind:testament`, `composed_by:authority`, `composed_by:lawyer`, `composed_by:not_stated`, `composed_by:party`, `reaches_us:copied`, `reaches_us:not_stated`, `reaches_us:retold`, `reading_level:cannot_tell`, `reading_level:document_tells`, `reading_level:words_show`, `reading_state:accepted`, `reading_state:proposal`, `reading_state:rejected`, `reasons_given:given`, `reasons_given:none_given`, `withdrawal:misread` |
| 6.0.42 | 2026-12-25 | 46 | 624 | new columns: `argument_texts.batch`, `argument_texts.position`, `arguments.batch`, `arguments.position` |
| 6.0.43 to 6.0.44 | 2026-12-25 | 46 | 624 | Nothing |
| 6.0.45 | 2026-12-26 | 46 | 626 | new views: `v_group_reading`, `v_six_questions`; new codes: `agent_kind:army_or_police`, `agent_kind:church`, `agent_kind:court`, `agent_kind:crown`, `agent_kind:guild_or_confraternity`, `agent_kind:inquisition`, `agent_kind:kin`, `agent_kind:neighbours`, `agent_kind:not_stated`, `agent_kind:other`, `agent_kind:owner_or_employer`, `agent_kind:town_council`, `concerns_because:charge`, `concerns_because:measure`, `concerns_because:name_in_source`, `concerns_because:name_our_reading`; new columns: `event_impacts.agent_kind`, `events.concerns_because` |
| 6.0.46 to 6.0.49 | 2026-12-26 | 46 | 626 | Nothing |
| 6.0.50 | 2026-12-26 | 46 | 626 | new views: `v_evidence_profile` |
| 6.0.51 to 6.0.52 | 2026-12-26 | 46 | 626 | Nothing |
| 6.0.53 | 2026-12-26 | 48 | 639 | new tables: `readings`, `source_remarks`; new views: `v_sources`; new codes: `claim_relation:answers`, `reasons_given:left_out_by_edition` |
| 6.0.54 | 2026-12-26 | 48 | 639 | Nothing |
| 6.0.55 | 2026-12-26 | 54 | 737 | new tables: `characters`, `episodes`, `portrayals`, `work_editions`, `work_passages`, `works`; new codes: `character_kind:fictional`, `character_kind:real_person_in_fiction`, `character_kind:unclear`, `character_sex:female`, `character_sex:group`, `character_sex:male`, `character_sex:unknown`, `discourse:administrative`, `discourse:legal`, `discourse:literary`, `discourse:oral`, `discourse:press`, `discourse:private`, `discourse:religious`, `discourse:scholarly`, `edition_kind:collected`, `edition_kind:facsimile`, `edition_kind:first`, `edition_kind:later`, `edition_kind:modern`, `edition_kind:unknown`, `name_use:applied`, `name_use:claimed`, `name_use:denied`, `name_use:given_up`, `name_use:mocked`, `voice_in_work:author`, `voice_in_work:character`, `voice_in_work:lyric`, `voice_in_work:narrator`, `voice_in_work:quoted_text`, `voice_in_work:stage_direction`, `work_form:essay`, `work_form:novel`, `work_form:other`, `work_form:play`, `work_form:poem`, `work_form:short_novel`, `work_form:sketch`, `work_form:song`, `work_form:tale`, `work_place_kind:invented`, `work_place_kind:not_located`, `work_place_kind:real`, `work_place_role:set_there`, `work_place_role:told_of`, `work_read:not_opened`, `work_read:part`, `work_read:whole`, `work_read_from:image`, `work_read_from:ocr`, `work_truth:fiction`, `work_truth:mixed`, `work_truth:presented_as_true` |
| 6.0.56 | 2026-12-26 | 58 | 820 | new tables: `group_attributes`, `group_bases`, `group_consequences`, `rules_invoked`; new views: `v_basis_name_consequence`, `v_denials`, `v_group_attributes`, `v_group_bases`; new codes: `attribute_of:all`, `attribute_of:not_all`, `attribute_of:these`, `attribute_stance:affirmed`, `attribute_stance:denied`, `attribute_stance:mocked`, `attribute_stance:reported`, `basis_told:in_the_name`, `basis_told:inferred`, `basis_told:stated`, `basis_use:against`, `basis_use:defines`, `basis_use:proof`, `basis_use:rejected`, `basis_use:sign`, `basis_use:supposed`, `chosen_by:not_known`, `chosen_by:random`, `chosen_by:reference`, `chosen_by:sequence`, `chosen_by:word`, `consequence_stance:asserted`, `consequence_stance:contested`, `consequence_stance:undone`, `extent_copied:extract`, `extent_copied:nothing`, `extent_copied:summary`, `extent_copied:whole`, `grounds:allegiance`, `grounds:blood`, `grounds:character`, `grounds:company`, `grounds:contact`, `grounds:culture`, `grounds:divine_curse`, `grounds:endogamy`, `grounds:legal_status`, `grounds:nation`, `grounds:other`, `grounds:race`, `grounds:upbringing`, `name_use:forbidden`, `name_use:replaced`, `name_use:untouched`, `role:countersigner`, `rule_given:copied`, `rule_given:named_only`, `rule_given:summarised`, `rule_read:not_found`, `rule_read:not_read`, `rule_read:read`, `stop_meaning:denied_took_part_in_event_as_countersigner`, `stop_meaning:took_part_in_event_as_countersigner`; new columns: `argument_texts.discourse`, `argument_texts.discourse_sure`, `argument_texts.discourse_why_en`, `argument_texts.discourse_why_es`, `portrayals.attributes`, `portrayals.bases`, `readings.copied`, `readings.not_copied`, `searches.chosen_by`, `searches.count_note`, `searches.unit` |
| 6.0.57 | 2026-12-26 | 59 | 831 | new tables: `basis_readings`; new views: `v_basis_readings`; new codes: `argument_kind:offence`, `basis_reading:said`, `basis_reading:silent`, `basis_reading:unclear`, `domain:customs`, `grounds:capture`, `grounds:sale`, `words_seen:all_we_hold`, `words_seen:around_the_name`, `words_seen:whole_document` |
| 6.0.58 | 2026-12-27 | 59 | 831 | Nothing |
<!-- end -->

The file of release 6.0.6 says inside that it is 6.0.5. That was a mistake. Since then the export refuses to write when the two numbers differ.

Two changes of meaning without a change of shape:

- **6.0.32**: when no reader had written whether a speaker affirms a group name, the database said *affirms*. It now says *not stated*, and *our filing* where the name is only ours. The value stored before is kept in the working files.
- **6.0.36**: an event counts as `marginalisation` also when the name of a group stands only in its own papers. Decided by the owner of the project.

## How a change is made from now on

1. Propose it in an issue or a pull request: the question that cannot be answered today, the field, and an example from a document.
2. The table or column goes in `pipeline/tools/schema_def.py`, its codes in `pipeline/tools/vocabulary.py`, the check of what is entered in `validate.py`, and the way it is worked out in `build.py`. A test that fails without it goes in `pipeline/tests/`.
3. A new column starts empty where nobody has read the answer. It is never filled by guessing from other fields, unless it is marked as derived.
4. `tools/no_worse.py` must report 0 losses against the release before.
5. The next release writes the change in the table above by itself. If a meaning changes, a sentence is added by hand.
