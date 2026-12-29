#!/usr/bin/env python3
"""The diagram of the whole database: every table, every field and every join.
  python3 tools/diagram.py            writes docs/DIAGRAM.md, docs/DIAGRAM.es.md and docs/diagram.svg
  python3 tools/diagram.py check      says whether those files are the ones the program gives, whether docs/SCHEMA.md names every
                                      published table and docs/data-dictionary.md every table, field and code of this release,
                                      and whether every join drawn leads somewhere in the data
It reads the definition of the tables (pipeline/tools/schema_def.py) and the list of what is published (PUBLIC in export_public.py). Nothing is
drawn by hand but two things, and the program stops if they fall behind: the THEME of each table, and the joins that SQLite cannot declare (SOFT)."""
import sys,os,re,json,sqlite3,tempfile,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import packed
from xml.sax.saxutils import escape
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sys.path.insert(0,R+'pipeline/tools'); sys.dont_write_bytecode=True
import schema_def as D, export_public as X, vocabulary as V

# theme: colour, title, what it holds (English, Spanish), tables. A table with no theme stops the program
THEME=dict(
 sources=('#2f6f8f','Documents and the words copied from them','Los documentos y las palabras copiadas de ellos','sources source_read_in source_remarks primary_sources readings searches page_numbers passages passage_locations passage_checks passage_links unverified_quotes support_gaps'),
 claims=('#8a4b2a','What a source says: the claims','Lo que dice una fuente: las afirmaciones','claims claim_links claim_codes claim_trades place_readings offences outcomes penalties harms money measures cases corrections'),
 people=('#6b4c9a','People, collectives and joined lives','Personas, colectivos y vidas unidas','entities persons names redirects lives life_persons life_clashes collectives'),
 events=('#a33b4a','Events and what they did','Los hechos y lo que hicieron','events event_groups event_impacts event_sizes'),
 places=('#3d7a4a','Places and routes','Lugares y recorridos','places place_names place_relations stops route_steps life_stops life_route_steps'),
 institutions=('#7a5230','Institutions: courts, councils, tribunals, parishes','Las instituciones: juzgados, consejos, tribunales, parroquias','institutions institution_names institution_relations institution_powers institution_acts institution_mentions source_makers'),
 groups=('#9a7a1c','Names of groups, and the reasons given for them','Los nombres de los grupos y las razones que se dan','groups group_bases basis_readings group_consequences group_attributes trait_ideas rules_invoked'),
 sayings=('#1f7a78','Who says what, and whether they affirm it','Quién dice qué, y si lo afirma','saying_texts sayings saying_roles statements stances stance_records stance_markers idea_words interpretations question_replies voices voice_sides voice_people profiles judgements phrase_groups unknowns reading_pass passages_left_out'),
 arguments=('#4a5fa5','Arguments','Los argumentos','argument_texts arguments argument_links argument_readings'),
 works=('#a0508a','Literary works, with characters and scenes that are nobody real','Las obras literarias, con personajes y escenas que no son nadie real','works work_editions characters episodes portrayals'),
 codes=('#5f6368','Codes, translations and data of the release','Códigos, traducciones y datos de la versión','vocabulary translations meta'),
 working=('#8d8d8d','Working files: described here, not published','Archivos de trabajo: se describen aquí y no se publican','records versions batches decisions withdrawn discarded novelty leads hypotheses hypothesis_evidence objections place_wordings'))
# joins that no declaration holds: lists of identifiers, fields that may point to several tables, and the tables saved from a view
E=['entities']; EC=['entities','characters']
SOFT={'institution_mentions.record_id':['claims','event_impacts'],'redirects.record_id':['records','versions'],'redirects.person_id':['persons'],'redirects.entity_id':['entities','places'],'claim_links.other_id':['claims'],'claims.on_behalf_of':E,'claims.decided_by':E,'claims.heard_from':E,'claims.subject_record':['records'],'claims.object_record':['records'],
 'persons.groups':['groups'],'works.groups':['groups'],'characters.groups':['groups'],'portrayals.groups':['groups'],'searches.groups':['groups'],'leads.groups':['groups'],'event_impacts.version_id':['versions'],
 'argument_texts.speaker_persons':['persons'],'argument_texts.answers':['argument_texts'],'argument_readings.argument_ids':['arguments'],
 'episodes.by_ids':['characters'],'episodes.to_ids':['characters'],'episodes.passage_ids':['passages'],'portrayals.about_ids':['characters'],
 'passages_left_out.passage_id':['passages'],'passages_left_out.like_id':['passages'],'saying_texts.passage_ids':['passages'],'saying_texts.work_passage_ids':['passages'],'saying_roles.who_id':EC,'voice_people.who_id':EC,'profiles.about_id':['characters','voices'],'judgements.record_id':['stances','portrayals','claims','events','arguments','characters'],'question_replies.asked_who_id':EC,'statements.subject_ids':EC,'statements.object_ids':EC,'stance_records.record_id':['arguments','portrayals','events'],
 'interpretations.about_id':['saying_texts','sayings','statements','stances'],'unknowns.about_id':['saying_texts','sayings','statements','stances'],'trait_ideas.record_id':['claims','events','arguments','portrayals'],'phrase_groups.record_id':['stances','claims','events','arguments','portrayals'],
 'corrections.about':['entities','sources','claims','passages','argument_texts','arguments','works','characters','portrayals','saying_texts','interpretations'],'objections.about':E,'hypothesis_evidence.target_id':['claims','events'],'withdrawn.by_decision':['decisions'],
 'cases.who_id':E,'cases.event_id':['events'],'cases.claim_id':['claims'],'cases.source_id':['sources'],'event_sizes.event_id':['events'],
 **{f'{p}stops.{k}':v for p in('','life_') for k,v in dict(who_id=['lives'] if p else E,place_id=['places'],event_id=['events'],claim_id=['claims'],source_id=['sources']).items()},'life_stops.person_id':['persons'],
 **{f'{p}route_steps.{k}':v for p in('','life_') for k,v in dict(who_id=['lives'] if p else E,from_place_id=['places'],to_place_id=['places'],from_claim_id=['claims'],to_claim_id=['claims']).items()},'life_route_steps.from_person_id':['persons'],'life_route_steps.to_person_id':['persons']}
OR_WORDS={'claims.on_behalf_of','claims.decided_by','claims.heard_from'}   # an identifier, or plain words
ANY={'corrections.about'}   # whatever has an identifier; SOFT gives the tables met so far
TY=dict(T='text',I='int',R='number',J='json',B='bool',D='date')
KEYS={'redirects':['record_id']}
SAVED={'redirects':'records',**{t:v for v,(t,_) in D.SAVED.items() if t in X.PUBLIC}}

def tables():
    """-> {table: {theme, public, fields:[{name,type,key,required,public,to:[table],soft}]}}, in the order of THEME"""
    kinds=collections.defaultdict(collections.Counter)
    for d in D.TABLES.values():
        for c in d['columns']: kinds[c['name']][c['type']]+=1
    placed=[t for *_,ts in THEME.values() for t in ts.split()]; want=set(D.TABLES)|set(X.PUBLIC)
    if set(placed)!=want or len(placed)!=len(want): sys.exit(f'tools/diagram.py: give a THEME to {sorted(want-set(placed))}; no longer exist: {sorted(set(placed)-want)}')
    O={}
    for k,(*_,ts) in THEME.items():
        for t in ts.split():
            pub=X.PUBLIC.get(t,'').split() if t!='entities' else ['id','kind','label']; d=D.TABLES.get(t); F=[]
            for c in d['columns'] if d else [dict(name=n,type=(kinds[n].most_common(1) or [('?',)])[0][0],required=False,fk=None) for n in pub]:
                s=SOFT.get(f'{t}.{c["name"]}'); assert not(s and c['fk']),(t,c)
                F.append(dict(name=c['name'],type=TY.get(c['type'],'value'),key=c['name'] in (d['pk'] if d else KEYS.get(t,[])),required=c['required'],public=not pub or c['name'] in pub,to=[c['fk'][0]] if c['fk'] else s or [],soft=bool(s)))
            for n in X.EXTRA.get(t,[])+[n for n in pub if d and n not in {f['name'] for f in F}]: F.append(dict(name=n,type='text',key=False,required=n in X.EXTRA.get(t,[]),public=True,to=[],soft=False))
            O[t]=dict(theme=k,public=bool(pub),fields=F)
    lost=[x for x in SOFT if x.split('.')[0] not in O or x.split('.')[1] not in {f['name'] for f in O[x.split('.')[0]]['fields']}]
    if lost: sys.exit(f'tools/diagram.py: SOFT names fields that no longer exist: {lost}')
    return O
def joins(O): return [(t,f,g) for t,d in O.items() for f in d['fields'] for g in f['to']]
def mermaid(O,k):
    mine=[t for t in O if O[t]['theme']==k]; s=['```mermaid','erDiagram']
    for t,f,g in joins(O):
        if t in mine: s.append(f'  {g} {"||" if f["required"] and not f["soft"] else "|o"}{".." if f["soft"] else "--"}o{{ {t} : "{f["name"]}"')
    for t in mine:
        s.append(f'  {t} {{')
        for f in O[t]['fields']:
            mark=(['PK'] if f['key'] else [])+(['FK'] if f['to'] else []); say=([] if f['public'] or not O[t]['public'] else ['not published'])+(['required'] if f['required'] and not f['key'] else [])
            s.append(f'    {f["type"]} {f["name"]}'+(' '+', '.join(mark) if mark else '')+(f' "{", ".join(say)}"' if say else ''))
        s.append('  }')
    return s+['```']
def overview(O,es):
    n=collections.Counter((O[t]['theme'],O[g]['theme']) for t,f,g in joins(O) if 'working' not in(O[t]['theme'],O[g]['theme'])); T=2 if es else 1
    s=['```mermaid','flowchart TB']+[f'  {k}["<b>{v[T]}</b><br/>{sum(O[t]["theme"]==k for t in O)} {"tablas" if es else "tables"}"]' for k,v in THEME.items() if k!='working']
    s+=[f'  {a} -->|{m}| {b}' for (a,b),m in n.items() if a!=b]
    return s+[f'  style {k} fill:{v[0]},color:#fff,stroke:{v[0]}' for k,v in THEME.items() if k!='working']+['```']

W,GAP,ROW,HEAD,COLS,LEFT=330,46,16,24,7,62
INKS=['#b3261e','#1a5fb4','#26734d','#a15c00','#7b3fa0','#0b7285','#5c4033','#ad1457']   # one for each table that receives lines inside a theme
def poster(O):
    """One picture with everything. Each field that leads to another table names it; if that table is in the same part, a line goes there as well: along the gap beside
    the box, up to a lane above the boxes and down to the table. No line passes behind a box."""
    y=150; out=[]; full=COLS*(W+GAP)-GAP
    for k,(colour,en,es,_) in THEME.items():
        mine=[t for t in O if O[t]['theme']==k]; wide=lambda t:1+(len(O[t]['fields'])>30); rows=lambda t:-(-len(O[t]['fields'])//wide(t)); high=lambda t:HEAD+ROW*rows(t)+8; at={}
        goals=[g for g in mine if any(g in f['to'] for t in mine for f in O[t]['fields'])]; first=y+58+6*len(goals); tops=[first]*COLS
        for t in sorted(mine,key=lambda t:-high(t)*wide(t)):
            w=wide(t); i=min(range(COLS-w+1),key=lambda i:(max(tops[i:i+w]),i)); b=max(tops[i:i+w]); at[t]=(LEFT+i*(W+GAP),b); tops[i:i+w]=[b+high(t)+GAP-14]*w
        bottom=max(tops); out.append(f'<rect x="12" y="{y}" width="{full+2*(LEFT-12)}" height="{bottom-y}" rx="10" fill="{colour}" fill-opacity=".06" stroke="{colour}" stroke-opacity=".35"/><text x="{LEFT}" y="{y+33}" font-size="21" font-weight="700" fill="{colour}">{escape(en)}<tspan font-weight="400" font-size="16" dx="14">{escape(es)}</tspan></text>')
        lines=[]; boxes=[]; reach=collections.defaultdict(list); lane=lambda g:y+50+6*goals.index(g); off=lambda g:6+min(goals.index(g),7)*4.6
        for t in mine:
            x,b=at[t]; d=O[t]; dash='' if d['public'] else ' stroke-dasharray="5 3"'; w=wide(t); full_w=w*W+(w-1)*GAP; n=rows(t); part=full_w/w
            boxes.append(f'<g><rect x="{x}" y="{b}" width="{full_w}" height="{high(t)}" rx="4" fill="#fff" stroke="{colour}"{dash}/><path d="M{x} {b+HEAD}V{b+4}q0-4 4-4H{x+full_w-4}q4 0 4 4V{b+HEAD}z" fill="{colour}"/><text x="{x+9}" y="{b+17}" font-size="14" font-weight="700" fill="#fff">{t}</text>')
            for i,f in enumerate(d['fields']):
                half=i//n; l=x+half*part; r=b+HEAD+ROW*(i%n)+14; shown=f['public'] or not d['public']; ink='#222' if shown else '#767676'
                boxes.append(f'<text x="{l+9:g}" y="{r}" font-size="11.5" fill="{ink}"'+(' font-weight="700"' if f['key'] else '')+('' if shown else ' font-style="italic"')+f'>{f["name"]}{"*" if f["required"] else ""}<tspan fill="#767676" font-weight="400" font-size="10" dx="6">{f["type"]}{" key" if f["key"] else ""}</tspan></text>')
                if f['to']:
                    boxes.append(f'<text x="{l+part-8:g}" y="{r}" font-size="10.5" text-anchor="end" fill="{THEME[O[f["to"][0]]["theme"]][0]}"'+(' font-style="italic"' if f['soft'] else '')+f'>→ {" / ".join(f["to"]) if len(f["to"])<5 else str(len(f["to"]))+" tables"}</text>')
                    left=w==2 and half==0
                    for g in f['to']:
                        if g in goals: reach[g].append((x if left else x+full_w,(x-GAP if left else x+full_w)+off(g),r-4,f['soft']))
            boxes.append('</g>')
        for g in goals:
            gx,gy=at[g]; ink=INKS[goals.index(g)%len(INKS)]; q=lane(g); xs=[v for _,v,_,_ in reach[g]]; end=gx+40+6*goals.index(g) if gy==first else gx-GAP+off(g)
            for e,v,h,soft in reach[g]: lines.append(f'<path d="M{e:g} {h}H{v:g}'+('" stroke-dasharray="2 2"' if soft else '"')+f' stroke="{ink}" fill="none"/>')
            for v in sorted(set(xs)): lines.append(f'<path d="M{v:g} {max(h for _,u,h,_ in reach[g] if u==v)}V{q}" stroke="{ink}" fill="none"/>')
            lines.append(f'<path d="M{min(xs+[end]):g} {q}H{max(xs+[end]):g}M{end:g} {q}V{gy-5 if gy==first else gy+12}'+('' if gy==first else f'H{gx-5}')+f'" stroke="{ink}" stroke-width="1.6" fill="none"/>')
            tx,ty=(end,gy) if gy==first else (gx,gy+12); lines.append(f'<path d="M{tx:g} {ty}'+('l-4-7h8z' if gy==first else 'l-7-4v8z')+f'" fill="{ink}"/>')
        out+=lines+boxes; y=bottom+18
    n=len(O); p=sum(d['public'] for d in O.values()); nf=sum(len(d['fields']) for d in O.values())
    head=f'<text x="{LEFT}" y="52" font-size="32" font-weight="700" fill="#222">Every table, field and join of the database</text><text x="{LEFT}" y="80" font-size="17" fill="#444">{n} tables ({p} published), {nf} fields, {len(joins(O))} joins. Todas las tablas, los campos y las uniones de la base.</text>'
    head+=f'<text x="{LEFT}" y="108" font-size="14" fill="#444"><tspan font-weight="700">Bold</tspan>: key. * always filled. → the table that the field leads to; in <tspan font-style="italic">italics</tspan>, a join that is not declared in SQLite. A line is drawn when both are in the same part. <tspan font-style="italic" fill="#767676">Grey italics</tspan>, and boxes with a broken edge: kept in the working files, not published.</text>'
    head+=f'<text x="{LEFT}" y="130" font-size="14" fill="#444"><tspan font-weight="700">Negrita</tspan>: clave. * siempre lleno. → la tabla a la que lleva el campo; en <tspan font-style="italic">cursiva</tspan>, una unión que SQLite no declara. Hay línea si las dos están en la misma parte. <tspan font-style="italic" fill="#767676">Cursiva gris</tspan> y cajas de borde discontinuo: queda en los archivos de trabajo, no se publica.</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {full+2*LEFT} {y}" width="{full+2*LEFT}" height="{y}" font-family="Helvetica,Arial,sans-serif"><title>Every table, field and join of the database</title><rect width="100%" height="100%" fill="#fff"/>\n'+head+'\n'+'\n'.join(out)+'\n</svg>\n'
def page(O,es):
    n=len(O); p=sum(d['public'] for d in O.values()); nf=sum(len(d['fields']) for d in O.values()); J=joins(O); soft=[x for x in J if x[1]['soft']]; L=lambda a,b:b if es else a
    o=[L('# Diagram of the whole database','# Diagrama de toda la base'),'',L('*Written by `tools/diagram.py` from the definition of the tables. Do not edit by hand.*','*Lo escribe `tools/diagram.py` a partir de la definición de las tablas. No se edita a mano.*')+' '+L('[En español](DIAGRAM.es.md).','[In English](DIAGRAM.md).'),'',
     L(f'It has {n} tables, {nf} fields and {len(J)} joins. {p} of the tables are published in [`data/`](../data/README.md). The other {n-p} belong to the working files: they are described here so that anybody can see how the database is made, but their rows are not published.',f'Tiene {n} tablas, {nf} campos y {len(J)} uniones. De las tablas, {p} están publicadas en [`data/`](../data/README.md). Las otras {n-p} son de los archivos de trabajo: se describen aquí para que cualquiera vea cómo se hace la base, pero sus filas no se publican.'),'',
     L('What each field means is in the [data dictionary](data-dictionary.md), and why the database is built this way in [SCHEMA.md](SCHEMA.md). If a field was added after the last release, it is drawn here already and its data come with the next one.','Qué significa cada campo está en el [diccionario de datos](data-dictionary.md), y por qué la base está hecha así, en [SCHEMA.md](SCHEMA.md) (los dos, en inglés). Si un campo se añadió después de la última versión, aquí ya sale dibujado y sus datos llegan con la siguiente.'),'',
     L('## Everything in one picture','## Todo en una imagen'),'',L('Open it to enlarge it, and search in it for a table or a field.','Ábrela para ampliarla y buscar en ella una tabla o un campo.'),'',f'[![{L("Every table, field and join of the database","Todas las tablas, los campos y las uniones de la base")}](diagram.svg)](https://raw.githubusercontent.com/ogarcia-M998/stories-from-the-margins-spain-db/main/docs/diagram.svg)','',
     L('## How the parts lean on each other','## Cómo se apoyan unas partes en otras'),'',L('An arrow goes from the part that holds the field to the part that it leads to. The number says how many fields do so. The working files are left out.','La flecha va de la parte que tiene el campo a la parte a la que lleva. El número dice cuántos campos lo hacen. No se cuentan los archivos de trabajo.'),'']+overview(O,es)
    o+=['',L('## Part by part, with every field','## Parte por parte, con todos los campos'),'',L('`||` means that the field is always filled and `|o` that it may be empty; `o{` means many rows. A dotted line is a join that SQLite does not declare. A table drawn without fields belongs to another part. `not published` marks a field that stays in the working files.','`||` quiere decir que el campo está siempre lleno y `|o` que puede estar vacío; `o{`, muchas filas. La línea de puntos es una unión que SQLite no declara. Una tabla dibujada sin campos es de otra parte. `not published` señala un campo que se queda en los archivos de trabajo, y `required`, uno que siempre está lleno.'),'']
    for k,(_,en,sp,ts) in THEME.items():
        o+=['### '+L(en,sp),'']+['- '+', '.join((f'[`{t}`](data-dictionary.md#{t})' if t in D.TABLES else f'`{t}`') for t in ts.split())+'.','']+mermaid(O,k)+['']
    o+=[L('## Joins that SQLite does not declare','## Uniones que SQLite no declara'),'',L('A field with a list of identifiers, a field that may lead to several tables, and the tables saved from a view cannot be declared. They join all the same.','No se pueden declarar un campo con una lista de identificadores, uno que puede llevar a varias tablas ni las tablas que se guardan a partir de una vista. Unen igualmente.'),'',L('| Field | Leads to |','| Campo | Lleva a |'),'|---|---|']
    for f in SOFT: o.append(f'| `{f}` | '+', '.join(f'`{g}`' for g in SOFT[f])+(L(', or plain words',', o palabras sueltas') if f in OR_WORDS else L(', or any other record with an identifier',', o cualquier otra ficha con identificador') if f in ANY else '')+' |')
    o+=['',L('Two more joins go by text and not by identifier. A field whose values are codes joins `vocabulary` by the name of the list and the code. A Spanish text of ours joins `translations.text_es` by the text itself, with `kind` = `ours`, and the quoted words of a document with `kind` = `quotation`.','Hay dos uniones más que van por el texto y no por un identificador. Un campo con códigos se une a `vocabulary` por el nombre de la lista y el código. Un texto nuestro en español se une a `translations.text_es` por el propio texto, con `kind` = `ours`, y las palabras citadas de un documento con `kind` = `quotation`.'),'',
     L('## Tables saved from a view','## Tablas que se guardan a partir de una vista'),'']+[f'- `{t}`: '+(L('every identifier that a person has had, and those of the events, collectives and places that were joined to another. Taken from the working tables `records` and `versions` and from the list of joined places.','todos los identificadores que ha tenido una persona, y los de los hechos, colectivos y lugares que se unieron a otro. Sale de las tablas de trabajo `records` y `versions` y de la lista de lugares unidos.') if t=='redirects' else L(f'the view `{v}`, saved.',f'la vista `{v}`, guardada.')) for t,v in SAVED.items()]+['',
     L(f'The {len(D.VIEWS)+len(D.PUBLIC_VIEWS)} views hold no data of their own and are not drawn. They are in the [data dictionary](data-dictionary.md#views).',f'Las {len(D.VIEWS)+len(D.PUBLIC_VIEWS)} vistas no tienen datos propios y no se dibujan. Están en el [diccionario de datos](data-dictionary.md#views).'),'']
    return '\n'.join(o)
def files(): O=tables(); return O,{'docs/DIAGRAM.md':page(O,0),'docs/DIAGRAM.es.md':page(O,1),'docs/diagram.svg':poster(O)}
def ids(v):
    if v in(None,''): return []
    if not isinstance(v,str) or v[:1] not in '[{': return [v]
    x=json.loads(v); return [i.get('code') if isinstance(i,dict) else i for i in x] if isinstance(x,list) else list(x)
def check(O,F):
    bad=[]; text=lambda p:open(R+p,encoding='utf-8').read() if os.path.exists(R+p) else ''
    def say(name,wrong): print(('FAILS ' if wrong else 'ok    ')+name+(': '+str(wrong)[:600] if wrong else '')); bad.extend([name] if wrong else [])
    say('the diagram is the one the definition gives (if not, run python3 tools/diagram.py)',[p for p,b in F.items() if text(p)!=b])
    guide=text('docs/SCHEMA.md'); say('docs/SCHEMA.md leads to the diagram and names every published table',['no link to DIAGRAM.md']*('](DIAGRAM.md)' not in guide)+[t for t in O if O[t]['public'] and not re.search(rf'`{t}[`.]',guide)])
    with tempfile.TemporaryDirectory() as tmp:
        with open(tmp+'/a','wb') as f: f.write(packed.content(R))
        c=sqlite3.connect(tmp+'/a'); have={t:[r[1] for r in c.execute(f'PRAGMA table_info("{t}")')] for t, in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall()}
        say('every table and field of this release is drawn',[f'{t}.{k}' for t in have for k in have[t] if t not in O or k not in {f['name'] for f in O[t]['fields'] if f['public']}])
        part={s.split('\n',1)[0]:s for s in text('docs/data-dictionary.md').split('\n### ')[1:]}
        say('docs/data-dictionary.md explains every table and field of this release',[f'{t}.{k}' for t in have if t in D.TABLES for k in have[t] if f'| `{k}`' not in part.get(t,'') and k in {x['name'] for x in D.TABLES[t]['columns']}])
        say('docs/data-dictionary.md explains every code of this release',[f'{v}: {k}' for v,k in c.execute('SELECT vocabulary,code FROM vocabulary') if v in V.VOCAB and f'| `{k}`' not in part.get('codes '+v,'')]+[k for k, in c.execute('SELECT code FROM groups') if f'| `{k}`' not in part.get('codes groups','')])
        key={t:{r[0] for r in c.execute(f'SELECT "{"id" if "id" in have[t] else have[t][0]}" FROM "{t}"')} for t in {g for *_,g in joins(O)} if t in have}; lost=[]
        for t,d in O.items():
            for f in d['fields']:
                if f['to'] and t in have and f['name'] in have[t] and all(g in key for g in f['to']):
                    good=set().union(*(key[g] for g in f['to'])) if f'{t}.{f["name"]}' not in ANY else set().union(*({r[0] for r in c.execute(f'SELECT id FROM "{g}"')} for g in have if 'id' in have[g])); v={i for (x,) in c.execute(f'SELECT DISTINCT "{f["name"]}" FROM "{t}"') for i in ids(x)}
                    miss=v-good
                    if f'{t}.{f["name"]}' in OR_WORDS: miss={i for i in miss if re.fullmatch(r'[PEC]-[0-9a-f]{12}',i)}
                    if miss: lost.append(f'{t}.{f["name"]}: {len(miss)} of {len(v)}, such as {sorted(miss,key=str)[:2]}')
        say('every join drawn leads somewhere in the data',lost); c.close()
    print('FAILS: '+', '.join(bad) if bad else 'all pass'); return bool(bad)
if __name__=='__main__':
    if sys.argv[1:] not in([],['check']): sys.exit(__doc__)
    O,F=files()
    if sys.argv[1:]: sys.exit(check(O,F))
    for p,b in F.items(): open(R+p,'w',encoding='utf-8').write(b); print('written',p)
