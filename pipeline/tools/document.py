#!/usr/bin/env python3
"""Writes schema/data-dictionary.md and schema/diagram.md (Mermaid) from schema_def.py, vocabulary.py and the built database,
schema/batch-keys.md from validate.py and schema/decisions.md from build.py. Run it after build.py. Do not edit those files by hand."""
import os,sys,sqlite3,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import schema_def as D, vocabulary as V, validate as VA, build as BU
from lib import BASE
DB=BASE+'generated/marginalia.sqlite'; db=sqlite3.connect('file:'+DB+'?mode=ro',uri=True)
TY=dict(T='text',I='whole number',R='number',J='JSON text',B='0 or 1',D='date')
esc=lambda s:str(s).replace('|','\\|').replace('\n',' ')

def example(t,c):
    if c['type']=='J' and c['name'] in('data',): return ''
    if t in('actors','records','names') and c['name'] in('name','label','wording','search_key') or t=='entities' and c['name']=='label': return {'name':'María Miró','label':'María Miró','wording':'María Miró','search_key':'maria miro'}[c['name']]
    q=f'SELECT "{c["name"]}" FROM "{t}" WHERE "{c["name"]}" IS NOT NULL AND "{c["name"]}"<>\'\''
    cs={x['name'] for x in D.TABLES[t]['columns']}
    r=db.execute(q+(f' AND length("{c["name"]}")<60' if c['type'] in 'TJ' else '')+' ORDER BY 1 LIMIT 1 OFFSET (SELECT COUNT(*)/3 FROM ('+q+(f' AND length("{c["name"]}")<60' if c['type'] in 'TJ' else '')+'))').fetchone()
    return esc(r[0]) if r else '—'
ORDERED=sorted(D.TABLES.items(),key=lambda x:(D.LAYER[x[0]] or 9))
o=['# Data dictionary','','*Generated from the code by `tools/document.py`. Do not edit by hand.*','',f'{len(D.TABLES)} tables and {len(D.VIEWS)} views, in `generated/marginalia.sqlite`. The same tables are in `generated/tables/` as JSON Lines.','',
'## How to read it','',
'- The centre is **`claims`**: one row says that one source says one thing about a person, an event or a collective. Read it as *subject, predicate, object or value*.',
'- **The sources are kept apart from everything we say about them.** `sources` lists the documents and `passages` holds words copied from them, never altered. What we say is in `claims` and the tables around it, and `passage_links` ties each statement to its words. `v_claim_evidence` shows a claim beside its words; `v_to_transcribe` lists what still lacks them.',
'- `actors` (people and collectives) and `events` are the things claims are about. `entities` lists them all, so that a claim can point to any of them. The old tables `persons`, `collectives` and `institutions` are views of `actors`.',
'- `money`, `measures`, `claim_codes`, `offences`, `outcomes`, `penalties` and `harms` hold the detail of a claim in columns that can be counted.',
'- **An empty field, or no row, means "not recorded". It never means "no" or zero.** Where a field is only for people, or only for collectives, its description says so, and there empty means that it does not apply.',
'- Names of tables, fields and codes are in English. Texts that end in `_es` are the Spanish original; `_en` holds a translation, when there is one, with its status. Quotations keep their own language.',
'- Counts say what has been read, not how common something was. Always look at the number of sources beside a count.','','## Contents','']
o+=sum(([f'**{D.LAYERS[k][0]}.** {D.LAYERS[k][1]}','']+[f'- [`{t}`](#{t}): {d["description"].split(". ")[0].rstrip(".")}.' for t,d in D.TABLES.items() if D.LAYER[t]==k]+[''] for k in(1,2,3,4,0)),[])+['**Ready-made**','']+['- [Views](#views)','- [Codes](#codes)','','## Tables','']
for t,d in ORDERED:
    n=db.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
    o+=[f'### {t}','',f'Layer: {D.LAYERS[D.LAYER[t]][0].lower()}. '+d['description'].rstrip('. ')+f'. Rows today: {n:,}.','','| Field | Type | Required | Meaning | Allowed values or link | Filled | Example |','|---|---|---|---|---|---|---|']
    for c in d['columns']:
        f=db.execute(f'SELECT COUNT(*) FROM "{t}" WHERE "{c["name"]}" IS NOT NULL AND "{c["name"]}" NOT IN (\'\',\'{{}}\',\'[]\')').fetchone()[0] if n else 0
        al=f'→ [`{c["fk"][0]}`](#{c["fk"][0]}).`{c["fk"][1]}`' if c['fk'] else 'codes: [groups](#groups)' if c['vocab']=='group' else f'codes: [{c["vocab"]}](#codes-{c["vocab"]})' if c['vocab'] else ''
        o.append(f'| `{c["name"]}`{" 🔑" if c["name"] in d["pk"] else ""} | {TY[c["type"]]} | {"yes" if c["required"] else ""} | {esc(c["description"])} | {al} | {'—' if not f else '<1%' if f*200<n else f'{round(100*f/n)}%'} | {example(t,c)} |')
    o.append('')
o+=['## Views','','Ready-made questions. They hold no data of their own.','']
for v,(d,s) in D.VIEWS.items():
    cs=[x[1] for x in db.execute(f'PRAGMA table_info({v})')]; o+=[f'### {v}','',d,'','Fields: '+', '.join(f'`{c}`' for c in cs)+'.','']
for v,(d,s) in D.PUBLIC_VIEWS.items(): o+=[f'### {v}','',d,'','Only in the public copy: its fields are in `data/DICTIONARY.md`.','']
o+=['## Codes','','Every code has a label in English and in Spanish; the table `vocabulary` holds them all, and `groups` holds the names that sources apply to people.','']
for v,L in V.VOCAB.items():
    o+=[f'### codes {v}','','| Code | Spanish label | Note |','|---|---|---|']+[f'| `{c}` | {esc(x[1])} | {esc(x[2] or "")} |' for c,x in L.items()]+['']
o+=['### codes groups','','| Code | English | Spanish | What it means here | What it does not include |','|---|---|---|---|---|']+[f'| `{k}` | {esc(g["name_en"])} | {esc(g["name_es"])} | {esc(g.get("definition_en") or "")} | {esc(g.get("not_included_en") or "")} |' for k,g in V.GROUPS.items()]+['']
t='\n'.join(o).replace('(#codes-','(#codes-'); os.makedirs(BASE+'schema/internal',exist_ok=True); open(BASE+'schema/data-dictionary.md','w',encoding='utf-8').write(t)
# diagrams: the core with its main fields, then everything as links only
ty=dict(T='text',I='int',R='number',J='json',B='bool',D='date')
CORE=['passages','passage_links','actors','records','names','events','claims','money','measures','offences','outcomes','penalties','harms','sources','places','entities']
def er(tabs,fields):
    s=['```mermaid','erDiagram']
    for t in tabs:
        for c in D.TABLES[t]['columns']:
            if c['fk'] and c['fk'][0] in tabs: s.append(f'  {c["fk"][0]} ||--{"o{" } {t} : "{c["name"]}"' if c['required'] else f'  {c["fk"][0]} |o--o{{ {t} : "{c["name"]}"')
    if fields:
        for t in tabs:
            s.append(f'  {t} {{'); 
            for c in D.TABLES[t]['columns']:
                if c['name'] in D.TABLES[t]['pk'] or c['fk'] or c['required']: s.append(f'    {ty[c["type"]]} {c["name"]}'+(' PK' if c['name'] in D.TABLES[t]['pk'] else ' FK' if c['fk'] else ''))
            s.append('  }')
    return s+['```']
rest=[t for t in D.TABLES if t not in CORE]
g=['# How the tables connect','','*Generated from the code by `tools/document.py`. Do not edit by hand.*','','Each line is a link declared in the database file. `||` = always there, `|o` = may be empty, `o{` = many rows. The word on the line is the field that holds the link. All fields are in the [data dictionary](data-dictionary.md).','','## The core','','Fields shown: keys, links and required fields.','']+er(CORE,1)+['','## Records, versions, places and book-keeping','','How each person or event keeps the records it was built from, and what was searched, corrected or decided.','']+er([t for t in D.TABLES if any(c['fk'] for c in D.TABLES[t]['columns']) or t in('groups','batches','entities','places')],0)+['','No declared links: '+', '.join(f'`{t}`' for t in D.TABLES if not any(c['fk'] for c in D.TABLES[t]['columns']) and t not in('groups','batches','entities','places'))+'. `decisions` keeps identifiers inside its field `data`. `corrections.about`, `withdrawn.id` and `hypothesis_evidence.target_id` hold identifiers of several kinds, also of things that are no longer there.','','## Reading a claim','','```mermaid','flowchart LR','  S["subject<br/>person, event or collective"] -->|predicate| O["object<br/>person, event or collective"]','  S -->|predicate| W["value<br/>text or code"]','  C(("one claim")) --- S','  C --> F["source and page"]','  F --> T["passage: the words copied"]','  C --> H["speaker, modality, stance, grounds"]','  C --> M["money, situations, offences,<br/>outcomes, penalties, harms"]','  C --> P["place and dates"]','  C --> E["status: current, disputed,<br/>superseded, corrected, refuted"]','```','']
open(BASE+'schema/diagram.md','w',encoding='utf-8').write('\n'.join(g))
# what may be written in a batch
TYPE={'t':'text','n':'number','%':'0 to 100','b':'true or false','d':'date','L':'list of texts','r':'key or identifier','w':'key, identifier or plain words','x':'block, see below'}
def ty_(x): return TYPE.get(x) or (f'list of [{x[1:]}](#{x[1:]})' if x[0]=='@' else ('list of codes ' if x[-1]=='*' else 'code ')+f'[{x.strip("#*")}](data-dictionary.md#codes-{"groups" if x.strip("#*")=="group" else x.strip("#*")})')
WHERE=dict(root='the file itself',source='`sources`, an object: key → source',person='`persons`, an object: key → person',collective='`collectives`, an object',event='`events`, an object',claim='`claims`, a list',name='`names` of a person',place='rival `places` of a claim or event',passage='`passages`, a list',link='`links`, a list: a claim or event joined to a passage that already exists',check='`checks`, a list: a second reading',reading='`readings`, a list',lead='`leads`, a list',source_remark='`source_remarks`, a list',search='`searches`, a list',rule_invoked='`rules_invoked`, a list',place_name='`place_names`, a list: how a place was called at a date',place_relation='`place_relations`, a list: what a place was part of, and who ruled it, at a date',institution='`institutions`, a list: what a collective is as an institution, and its names',institution_relation='`institution_relations`, a list: whom it answered to, where it sat, over what',institution_power='`institution_powers`, a list: what it could do',institution_act='`institution_acts`, a list: what it did in a claim or an event, through whom',source_maker='`source_makers`, a list: who made a document',group_basis='`group_bases`, a list',group_consequence='`group_consequences`, a list',group_attribute='`group_attributes`, a list',basis_reading='`basis_readings`, a list',primary_source='`primary_sources`, a list',correction='`corrections`, a list',novelty='`novelty`, a list',discarded='`discarded`, a list',objection='`objections`, a list',not_same='`not_same`, a list')
k=['# What may be written in a batch','','*Generated from the program that checks the batches, by `tools/document.py`. Do not edit by hand.*','','Any other key is refused. How to use them: [extraction guide](EXTRACTION_GUIDE.md).','']
for t,x in VA.S.items(): k+=[f'## {t}','',f'Goes in: {WHERE.get(t,"the claim or event that holds it")}.','','| Key | Type | Required |','|---|---|---|']+[f'| `{n}` | {ty_(a)} | {"yes" if r else ""} |' for n,(a,r) in x.items()]+['']
open(BASE+'schema/batch-keys.md','w',encoding='utf-8').write('\n'.join(k))
# one example of each decision, tried with the check that the build uses
P1,P2,H1,H2,E1,E2,C1,C2,T1=('P-0000000000a1','P-0000000000a2','H-0000000000b1','H-0000000000b2','E-0000000000c1','E-0000000000c2','C-0000000000d1','C-0000000000d2','T-0000000000e1')
EX=dict(same_person=dict(ids=[P1,P2],probability=97,reason='Same name, trade, wife and street in both documents'),same_life=dict(main=P1,probability=80,members=[dict(person=P2,linked_to=P1,link_probability=85,probability=80,arguments=['+ el mismo compañero de viaje las dos veces','- siete años sin noticias'])],reason='Vuelve la misma pareja de condes'),not_same=dict(ids=[P1,P2],reason='One was buried before the other was baptised'),same_event=dict(ids=[E1,E2],probability=98,reason='Same auto de fe'),not_same_event=dict(ids=[E1,E2],reason='Two trials of the same year'),
 same_collective=dict(ids=[C1,C2],probability=96,reason='The same hospital under two names'),not_same_collective=dict(ids=[C1,C2],reason='Two prisons of one city'),refute=dict(targets=[H1],reason='We misread the line: it says another name'),change_status=dict(targets=[H1],status='superseded',by=[H2],reason='The higher court changed the sentence'),
 tie=dict(subject=P1,predicate='sibling_of',object=P2,probability=80,arguments=['+ same parents named','- no document says it'],reason='Two baptisms with the same parents'),reassign=dict(targets=[H1],**{'from':P1,'to':P2},reason='The document is about the other person of that name'),
 text=dict(person=P1,records=[P1,P2],summary_es='…',reason='One summary from both documents'),withdraw=dict(targets=[H1,E1],reason='The document belongs to another collection'),cancel=dict(cancels='the-id-of-the-decision',reason='The second document shows two different men'))
r=['# Decisions, one example of each kind','','*Generated by `tools/document.py`, which tries each example with the check that the build uses. Do not edit by hand.*','','A decision goes in a list in `data/decisions/<any name>.json`. It always has an `id` of its own, `decided_on`, `author` and `reason`. Nothing is deleted: to undo a decision, add one of type `cancel`. The identifiers below are invented. The build stops if a decision points to something that does not exist, and changes nothing.','']
for t in V.VOCAB['decision_type']:
    x=dict(id=f'example-{t.replace("_","-")}',type=t,decided_on='2026-12-24',author='Name of the person',**EX.get(t,{})); bad=BU.check_decision(x)
    if t not in EX or bad: sys.exit(f'no valid example of the decision {t}: {bad}')
    r+=[f'## {t}','',str(V.VOCAB['decision_type'][t][2] or V.VOCAB['decision_type'][t][0])+'.','','```json',json.dumps(x,ensure_ascii=False,indent=1),'```','']
r+=['## To withdraw a whole batch','','Give `batch` instead of `targets`: `{"type":"withdraw","batch":"name-of-the-batch", …}`. Its records and claims leave the database, and the list `withdrawn` keeps their identifiers with the reason.','']
open(BASE+'schema/decisions.md','w',encoding='utf-8').write('\n'.join(r)); print(len(t),'…')
