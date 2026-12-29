#!/usr/bin/env python3
"""Checks a contribution.   python3 tools/check_batch.py contributions/<folder> [another folder…]
It reads every batch (*.json, except places.json, places-corrections.json, lives.json, arguments.json, works.json, sayings.json and pass.json) of the folder, with the reports that the batch names, which are looked for inside contributions/.
It says whether the batch is well formed and warns of what is unlikely. It cannot say whether it is true."""
import sys,os,glob,json,re
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE)
os.environ['PROJECT_ROOT']=os.path.join(BASE,'contributions'); sys.path.insert(0,HERE)
from check_together import loaded
import validate as VA, find, passages as PS, vocabulary as V_
from lib import source_key,hid
def files(arg):
    if os.path.isfile(arg): return [arg]
    return sorted(p for p in glob.glob(os.path.join(arg,'*.json')) if os.path.basename(p)not in('places.json','places-corrections.json','lives.json','arguments.json','works.json','sayings.json','pass.json'))
def places(p):
    """The coordinates of new places"""
    d=json.load(open(p,encoding='utf-8')); L=d.get('places') or []; bad=[]
    for x in L:
        lost=[k for k in('id','name','type','country','lat','lon','radius_km','coordinate_origin') if x.get(k) in(None,'')]
        if lost: bad.append(f'{x.get("id") or x.get("name")}: missing {", ".join(lost)}')
        if x.get('type') and x['type'] not in V_.VOCAB['place_type'] and os.path.basename(os.path.dirname(os.path.abspath(p))) not in loaded(): bad.append(f'{x.get("id")}: type "{x["type"]}" is not in the list ({", ".join(V_.VOCAB["place_type"])})')
        if not re.fullmatch(r'L-[a-z0-9-]+',str(x.get('id'))): bad.append(f'{x.get("id")}: the identifier is L- and lower case letters, figures and hyphens')
        if not(isinstance(x.get('lat'),(int,float)) and isinstance(x.get('lon'),(int,float)) and -90<=x['lat']<=90 and -180<=x['lon']<=180): bad.append(f'{x.get("id")}: impossible coordinates')
    old={r[0] for r in find.db().execute('SELECT id FROM places')}; new={x.get('id') for x in L}
    taken=dict(find.db().execute('SELECT DISTINCT place_text,place_id FROM claims WHERE place_id IS NOT NULL')) if os.path.basename(os.path.dirname(os.path.abspath(p))) not in loaded() else {}
    for w,v in (d.get('wordings') or {}).items():
        i=v.get('id') if isinstance(v,dict) else v
        if i not in old|new: bad.append(f'"{w}" goes to {i}, which does not exist')
        elif w in taken and taken[w]!=i: bad.append(f'"{w}" already means {taken[w]} in the database, and here it would mean {i}. Write it with its province or country, "{w} (…)", here and in the batch')
    return bad
KEYS_={'date':'date_text','source':'source_id'}   # a key of the batch and the field of the database, where they differ
TEXT_=('summary_es','life_story_es','description_es','title_es','summary_en','life_story_en','description_en','title_en','value','title')
def facts(t):
    """The figures and the proper names of a text"""
    return set(re.findall(r'\d+',t))|{w for w in re.findall(r'(?<![.!?»] )(?<!^)\b[A-ZÁÉÍÓÚÑÇ][\wáéíóúñçü]{2,}',t)}
def worse(d):
    """What would leave the database poorer than it is. The rule is in AGENTS.md"""
    E=[]; A=[]
    for z in('events','claims'):
        X=d.get(z) or {}; S=d.get('sources') or {}
        for k,x in (X.items() if isinstance(X,dict) else enumerate(X)):
            s=S.get(x.get('source')) or {}
            if (x.get('method') or s.get('method'))=='search': E.append(f'{z}[{k}]: only seen in the results of a search engine. Open the document or the page, or put it in "leads"')
    named={o.get('source') for o in d.get('primary_sources') or []}
    for k,s in (d.get('sources') or {}).items():
        if s.get('id'):
            r=find.q('SELECT * FROM sources WHERE id=?',s['id'])
            if not r: E.append(f'sources.{k}: {s["id"]} is not in the database. Leave "id" out for a new document')
            elif source_key({x:s.get(x) for x in('shelfmark','title','type','date','pares_id')})!=source_key({x:r[0][x] for x in('shelfmark','title','type','date','pares_id')}): E.append(f'sources.{k}: {s["id"]} is "{find.cut(r[0]["shelfmark"] or r[0]["title"])}". Copy its shelfmark, title and date as find.py show prints them')
            continue
        if not s.get('url') and not s.get('pares_id'): A.append(f'sources.{k}: no link. If the document or its record is online, give the address that opens it')
        elif re.fullmatch(r'https?://[^/]+/?(portalArchivo/?|pares-htr/?)?',s.get('url') or ''): A.append(f'sources.{k}: the link opens the front page and not the document')
        if s.get('method')=='study' and k not in named: A.append(f'sources.{k}: known through a study. Can you read the document it cites? If not, name it in "primary_sources"')
    T={'P':'persons','E':'events','C':'collectives','F':'sources','H':'claims'}
    for n,c in enumerate(d.get('corrections') or []):
        w=f'corrections[{n}] {c.get("about")} {c.get("what")}'; f=KEYS_.get(c.get('what'),c.get('what')); t=T.get(str(c.get('about'))[:1]); a,b=c.get('before'),c.get('after')
        if not c.get('reason'): E.append(w+': a correction needs its reason')
        r=find.q(f'SELECT * FROM {t} WHERE id=?',c['about']) if t and re.fullmatch(r'[A-Z]-[0-9a-f]{12}',str(c['about'])) else []
        if r and f in r[0].keys():
            now=r[0][f]
            if now not in(None,'') and find.norm(str(now))!=find.norm(str(a or '')): E.append(f'{w}: "before" is not what the database says now, which is "{find.cut(now)}"')
        if b in(None,''): A.append(w+': it leaves the field empty. Only if what it said was false and the truth is not known'); continue
        if f in TEXT_ and a:
            lost=sorted(facts(a)-facts(b)-facts('x '+str(c.get('reason') or '')))
            if lost: E.append(f'{w}: the new text loses {", ".join(lost[:12])}. Keep them, or say in the reason why each was false')
            if len(b)<0.8*len(a): A.append(f'{w}: the new text is shorter ({len(a)} to {len(b)} letters). Is everything still there?')
        if a and f and 'date' in f and a!=b and a.startswith(b): E.append(f'{w}: {b} is vaguer than {a}')
    return E,A
WORDS_FROM='2026-12-27'   # batches created from this day on must bring the words of the document. Older ones are only warned
OF_GROUP={'group','member_of','called'}; OF_KIN={'father_of','mother_of','spouse_of','partner_of','betrothed_to','sibling_of','relative_of','godparent_of','guardian_of','marriage'}
OF_JUSTICE={'charged_with','sentence','accuses','death'}; OF_PLACE={'native_of','vecino_of','resides_in','was_in','stays_in','travels_with'}
def weighty(h):
    """-> the kind of a claim that nobody should have to take on trust, or None"""
    p=h.get('predicate')
    if p in OF_GROUP: return 'group'
    if p in OF_KIN: return 'kinship'
    if p in OF_JUSTICE or h.get('penalties') or h.get('harms') or p=='takes_part_in' and h.get('value') in('accused','convicted','victim'): return 'prosecution or punishment'
    if p=='property': return 'property'
    if p in OF_PLACE: return 'place'
def without_words(d):
    """What the batch says and does not show in the words of the document. The gap between claims and copied words must not grow. -> errors, warnings, (weighty claims, those that show their words)"""
    E=[]; A=[]; S=d.get('sources') or {}; C=d.get('claims') or []; reports=d.get('reports') or []; n=k=0
    strict=str(d.get('created_on') or '')>=WORDS_FROM; T=E if strict else A
    linked={l.get('claim') for l in d.get('links') or []}; miss={}
    given=[PS.clean(p.get('text') or '') for p in d.get('passages') or []]
    held=[PS.clean(r['text']) for s in S.values() if s.get('id') for r in find.q('SELECT text FROM passages WHERE source_id=?',s['id'])]
    marks=[x for r in reports if os.path.isfile(os.path.join(PS.ROOT,str(r))) for x in PS.spans(str(r))[2]+PS.spans(str(r))[3]]+given+held
    for i,h in enumerate(C):
        q=PS.clean(h.get('quote') or ''); shown=bool(q) and any(q in x for x in marks)
        if q and not shown: T.append(f'claims[{i}] {h.get("subject")} {h.get("predicate")}: the quotation is not in the report, letter by letter, between «»: {find.cut(h["quote"],70)}')
        w=weighty(h)
        if not w or h.get('basis')=='inferred' or h.get('modality')=='deduced': continue
        n+=1
        if shown or h.get('id') in linked or h.get('key') and h['key'] in linked: k+=1; continue
        if q or re.match(r'\s*No transcription:\s*\S.{9,}',str(h.get('note') or '')): continue
        m=h.get('method') or (S.get(h.get('source')) or {}).get('method')
        miss.setdefault((m in('image','blind_rereading','htr','ocr'),w),[]).append(f'claims[{i}] {h.get("subject")}')
    for (read,w),L in sorted(miss.items(),reverse=True):
        (T if read else A).append(f'{len(L)} claims about {w} do not show the words they rest on'+(', although the document was read' if read else ' (known through a study or a catalogue: quote it if you can)')+f': {", ".join(L[:6])}'+(' and others' if len(L)>6 else '')+'. Add "quote", or a link to a passage, or a note that begins "No transcription:" and says why')
    return E,A,(n,k)
def corrected_places(p):
    """places-corrections.json: {place: {lat, lon, checked, reason…}}. Every correction says why, and is about a place that we have"""
    known={r[0] for r in find.db().execute('SELECT id FROM places')}|set(find.JOINED_PLACES); bad=[]   # a place joined to another is still a place
    for i,x in json.load(open(p,encoding='utf-8')).items():
        if i not in known: bad.append(f'{i}: no place has that identifier')
        if not str(x.get('reason') or '').strip(): bad.append(f'{i}: it does not say why ("reason")')
        if ('lat' in x)!=('lon' in x) or 'lat' in x and not (-90<=x['lat']<=90 and -180<=x['lon']<=180): bad.append(f'{i}: lat and lon go together, and are degrees')
    return bad
def undescribed(d,beside=()):
    """Bodies that a batch gives powers, acts, papers or a relation to, and that nobody says what they are: the build stops there. beside: the other batches of the same folder"""
    now=dict(map(tuple,find.q(find.REDIRECTS))); last=lambda i:now.get(i,i); same=lambda b,i:(b.get('collectives') or {}).get(i,{}).get('id') or i   # a key of the batch, or the identifier it stands for
    said={r[0] for r in find.q('SELECT collective_id FROM institutions')}
    for b in(d,*beside):
        for o in b.get('institutions') or []:
            if o.get('collective'): said.add(last(same(b,o['collective']))); said|={hid('C',b.get('batch'),o['collective'])}
    bad={}
    for t in('institution_relations','institution_powers','institution_acts','source_makers'):
        for o in d.get(t) or []:
            for k in('institution','other'):
                i=o.get(k)
                if i and last(same(d,i)) not in said and hid('C',d.get('batch'),i) not in said: bad.setdefault(i,set()).add(t)
    return [f'{i} is in {", ".join(sorted(L))} and not in "institutions": say there what kind of body it is' for i,L in bad.items()]
def main(args):
    if not args: print(__doc__); return 2
    known=find.identifiers(); wrong=0
    for arg in args:
        F=files(arg)
        if os.path.exists(os.path.join(arg,'arguments.json')): print(f'{arg}: '+('only arguments here' if not F else 'there are arguments too')+f'. Check them with: python3 tools/check_arguments.py {arg}')
        if os.path.exists(os.path.join(arg,'works.json')): print(f'{arg}: '+('only literary works here' if not F else 'there are literary works too')+f'. Check them with: python3 tools/check_works.py {arg}')
        if os.path.exists(os.path.join(arg,'sayings.json')): print(f'{arg}: '+('only texts broken down into who says what here' if not F else 'there are texts broken down into who says what too')+f'. Check them with: python3 tools/check_sayings.py {arg}')
        if not F and not any(os.path.exists(os.path.join(arg,x)) for x in('arguments.json','works.json','sayings.json','places.json','places-corrections.json')): print(arg+': no batch here (a .json file)'); wrong=1
        if os.path.isdir(arg) and os.path.exists(os.path.join(arg,'places-corrections.json')): q=os.path.join(arg,'places-corrections.json'); b=corrected_places(q); print(f'{q}: {len(b)} errors'); [print('  ERROR',x) for x in b]; wrong|=bool(b)
        if os.path.isdir(arg):
            import check_pass as CP   # was every question considered, and were the words taken apart?
            try: o=CP.load(arg); r=CP.check(arg) if CP.bound(o) else None
            except Exception as x: r=([f'the one pass cannot be checked: {type(x).__name__} {x}. Mend first what the other checks say'],[])
            if r: print(f'{arg}, the one pass: {len(r[0])} errors, {len(r[1])} notes'+(f'. All of them: python3 tools/check_pass.py {arg}' if len(r[0])+len(r[1])>12 else '')); [print('  '+n,x) for n,L in(('ERROR',r[0]),('note',r[1])) for x in L[:12]]; wrong|=bool(r[0])
        for p in F:
            try: d=json.load(open(p,encoding='utf-8'))
            except Exception as x: print(f'{p}: unreadable JSON: {x}'); wrong=1; continue
            E,A=VA.validate(d,p,known,new=True); lost=[r for r in d.get('reports') or [] if not os.path.isfile(os.path.join(BASE,'contributions',str(r)))]
            when=loaded().get(str(d.get('batch')))   # its corrections are already made: "before" is no longer what the database says
            if when: print(f'{d["batch"]} is already in the database, since release {when}. To change it now, write a new batch with corrections')
            else:
                E+=undescribed(d,[json.load(open(f,encoding='utf-8')) for f in F if f!=p]); e,a=worse(d); E+=e; A+=a; e,a,(n,k)=without_words(d); E+=e; A+=a
                if n: print(f'  words  {k} of {n} claims about groups, kinship, justice, property and places show the words of their source ({100*k//n} in 100)')
            E+=[f'reports: contributions/{r} is not there' for r in lost]
            print(f'{p}: {len(E)} errors, {len(A)} warnings | '+', '.join(f'{len(d.get(k) or [])} {k}' for k in('sources','persons','collectives','events','claims')))
            for n,L in(('ERROR',E),('warning',A)):
                for x in L: print('  '+n,x)
            bare=[k for k,x in (d.get('events') or {}).items() if any(not z.get('agent_kind') for z in x.get('impacts') or [])]
            if bare and not when and str(d.get('created_on') or '')>=WORDS_FROM: print(f'  note   effects without agent_kind (what kind of body did it; not_stated is an answer): {", ".join(bare[:6])}'+(' and others' if len(bare)>6 else ''))
            shelves={k:s.get('shelfmark') for k,s in (d.get('sources') or {}).items() if s.get('shelfmark')}
            for k,s in shelves.items():
                for r in find.source_rows(s,exact=True): print(f'  note   sources.{k} is already here as {r["id"]}: see what we have with find.py show {r["id"]}')
            for k,x in (d.get('persons') or {}).items():
                if x.get('name'):
                    H=[r['id'] for r in find.person_rows(x['name'],exact=True) if r['id']!=x.get('id')]
                    if H: print(f'  note   persons.{k}, "{x["name"]}": that name is already on {", ".join(H[:5])}'+(' and others' if len(H)>5 else '')+'. The same person? find.py show')
            wrong|=bool(E)
        q=os.path.join(arg,'places.json')
        if os.path.isdir(arg) and os.path.exists(q):
            b=places(q); print(f'{q}: {len(b)} errors'); [print('  ERROR',x) for x in b]; wrong|=bool(b)
        q=os.path.join(arg,'lives.json')
        if os.path.isdir(arg) and os.path.exists(q):
            z=json.load(open(q,encoding='utf-8')); b=VA.check_lives(z); W=[i for x in z if isinstance(x,dict) for i in [x.get('main')]+[r.get('person') for r in x.get('records') or [] if isinstance(r,dict)]] if isinstance(z,list) else []
            b+=[f'{i} is not in the database' for i in W if not find.q('SELECT id FROM persons WHERE id=?',i)]
            print(f'{q}: {len(b)} errors'); [print('  ERROR',x) for x in b]; wrong|=bool(b)
    return int(wrong)
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
