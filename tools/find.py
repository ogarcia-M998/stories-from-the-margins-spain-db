#!/usr/bin/env python3
"""Looks things up in the published database.
  python3 tools/find.py person "Juan de Egipto Menor"   people, by any spelling
  python3 tools/find.py who "Lanaja"                    people and collectives together, by any name or word of their description
  python3 tools/find.py event "salvoconducto 1425"      events with all those words, or that year
  python3 tools/find.py source "AHN, Inquisición, 3727" documents, by shelfmark or title
  python3 tools/find.py place "Écija"                   places with their coordinates
  python3 tools/find.py group COM.AGOTE                 what there is on a group, by century and place
  python3 tools/find.py words "cofradía Baztán"         everything that holds all those words
  python3 tools/find.py show P-… | E-… | C-… | F-… | L-…   all we have on one record
  python3 tools/find.py codes [list]                    the codes that may be written, and what they mean
  python3 tools/find.py gaps                            what is missing or half done
The first time, it unpacks the database of data/ into .cache/."""
import json,sys,os,sqlite3,re,functools
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
from lib import norm,norm_shelfmark,JOINED_PLACES
import packed
_DB=None
def db():
    global _DB
    if _DB is None:
        s=os.stat(os.path.join(BASE,packed.where(BASE) or "data/manifest.json")); f=os.path.join(BASE,'.cache',f'marginalia-{s.st_size}-{int(s.st_mtime)}.sqlite')
        if not os.path.exists(f):
            d=os.path.dirname(f); os.makedirs(d,exist_ok=True); old=os.listdir(d); t=f'{f}.{os.getpid()}'
            with open(t,'wb') as b: b.write(packed.content(BASE))
            os.replace(t,f)
            for x in old:   # the copies of other releases; one that somebody else is writing now stays
                if x.endswith('.sqlite') and x!=os.path.basename(f):
                    try: os.remove(os.path.join(d,x))
                    except OSError: pass   # another process has just done it
        _DB=sqlite3.connect('file:'+f.replace('?','%3f').replace('#','%23')+'?mode=ro',uri=True); _DB.row_factory=sqlite3.Row; _DB.create_function('norm',1,norm,deterministic=True)
    return _DB
def q(s,*a): return db().execute(s,a).fetchall()
def cols(t): return {r[1] for r in q(f'PRAGMA table_info({t})')}
def cut(s,n=150): s=re.sub(r'\s+',' ',str(s or '')); return s if len(s)<=n else s[:n-1]+'…'
REDIRECTS='SELECT record_id,'+('entity_id' if any(r[1]=='entity_id' for r in q('PRAGMA table_info(redirects)')) else 'person_id')+' FROM redirects'   # up to 6.0.93 only people were there
@functools.lru_cache(None)
def identifiers(): return {r[0] for t in('persons','events','collectives','sources','claims','passages') for r in q(f'SELECT id FROM {t}')}|{r[0] for r in q('SELECT record_id FROM redirects')}   # somebody joined to another is still somebody
def loose(s):   # b/v, c/z/s, g/j/x, i/y and h sound alike; small words do not count
    s=norm(s)
    for a,b in((r'\b(de|del|la|las|los|el|y|don|dona)\b',' '),('ph','f'),('h',''),('v','b'),('[zç]','s'),('c(?=[ei])','s'),('qu(?=[ei])','c'),('k','c'),('y','i'),('[xj]','g'),(r'(.)\1',r'\1')): s=re.sub(a,b,s)
    return s.split()
def person_rows(name,exact=False):
    k=norm(name); a=q('SELECT DISTINCT p.* FROM names n JOIN persons p ON p.id=n.person_id WHERE n.search_key=?',k)
    if exact: return a
    seen={r['id'] for r in a}; w=loose(name); out=[]
    if w:
        P={r['id']:r for r in q('SELECT * FROM persons')}
        for r in q('SELECT person_id,wording FROM names'):
            if r['person_id'] not in seen and r['person_id'] in P and set(w)<=set(loose(r['wording'])): seen.add(r['person_id']); out.append(P[r['person_id']])
    return a+out
@functools.lru_cache(None)
def shelves():
    """{shelfmark as it is compared: the documents that have it}. Made once: a check asks for every source of a batch"""
    m={}
    for r in q('SELECT * FROM sources WHERE shelfmark IS NOT NULL'): m.setdefault(norm_shelfmark(r['shelfmark']),[]).append(r)
    return m
def source_rows(s,exact=False):
    k=norm_shelfmark(s); w=norm(s).split()
    if exact: return shelves().get(k,[]) if re.search(r'\d',s) else []
    return [r for r in q('SELECT * FROM sources') if k and k in norm_shelfmark(r['shelfmark']) or w and all(x in norm(f"{r['shelfmark'] or ''} {r['title'] or ''} {r['id']}") for x in w)]
def years(a,b): a,b=(a or '')[:4],(b or '')[:4]; return a if a==b else f'{a or "?"}-{b or "?"}'
def line_person(r): return f"{r['id']}  {r['label']}  [{years(r['active_from'],r['active_to'])}]  {cut(r['summary_es'])}"
def who(t):
    """People and collectives in one list, each marked with what it is"""
    P=person_rows(t); seen={r['id'] for r in P}; C=matching('SELECT * FROM collectives',t,('description_es','description_en'))
    P+=[r for r in matching('SELECT * FROM persons',t,('label',)) if r['id'] not in seen]
    if cols('actors'):   # an institution is found by every name that it has had
        have={r['id'] for r in C}; C+=[r for r in q('SELECT DISTINCT c.* FROM names n JOIN collectives c ON c.id=n.actor_id WHERE n.search_key=?',norm(t)) if r['id'] not in have]
    show_list([('person',r) for r in P]+[('collective',r) for r in C],lambda x:f'{x[0]:<11}'+(line_person(x[1]) if x[0]=='person' else f"{x[1]['id']}  {x[1]['description_es']}  [{x[1]['type'] or 'no type'}]"))
def line_event(r): return f"{r['id']}  {r['date_text'] or 'no date'}  {r['title_es']}  | {r['place'] or 'no place'} ({r['place_role'] or '-'})"
def line_source(r): return f"{r['id']}  {r['shelfmark'] or ''} {r['title'] or ''}  {r['date'] or ''}  {r['url'] or ''}"
def show_list(L,f,n=40):
    for r in L[:n]: print(f(r))
    print(f'{len(L)} found'+(f', {n} shown' if len(L)>n else '')+('. Nothing here does not mean that it is not in the database under another spelling' if not L else ''))
def matching(sql,text,fields):
    w=norm(text).split(); return [r for r in q(sql) if w and all(x in norm(' '.join(str(r[f] or '') for f in fields)) for x in w)]
def show(i):
    t={'P':'persons','E':'events','C':'collectives','F':'sources','L':'places','H':'claims'}.get(i[:1]); r=t and q(f'SELECT * FROM {t} WHERE id=?',i)
    if not r:
        z=[r for r in q('SELECT record_id,'+REDIRECTS.split(',')[1]+' WHERE record_id=?',i) if r[1]!=i]
        if z: print(f'{i} was joined to {z[0][1]}'); return show(z[0][1])
        if i in JOINED_PLACES: print(f'{i} was joined to {JOINED_PLACES[i]}'); return show(JOINED_PLACES[i])
        print(i+' is not here'); return 1
    for k in r[0].keys():
        if r[0][k] not in(None,'','[]'): print(f'{k}: {r[0][k]}')
    H=q('SELECT c.*,s.shelfmark,s.title,s.url,n.label ol,m.label sl FROM claims c LEFT JOIN sources s ON s.id=c.source_id LEFT JOIN entities n ON n.id=c.object LEFT JOIN entities m ON m.id=c.subject WHERE '+{'F':'c.source_id=?','L':'c.place_id=?','H':'c.id=?'}.get(i[0],'?1 IN(c.subject,c.object)')+' ORDER BY c.sort_date',i)
    if i[0]=='P':
        for x in q('SELECT DISTINCT wording FROM names WHERE person_id=?',i): print('  name:',x[0])
    print(f'\n{len(H)} claims')
    for h in H[:300]:
        what=' '.join(str(x) for x in(h['predicate'],f"-> {h['ol']} ({h['object']})" if h['object'] else None,h['value'],f"[{h['term']}]" if h['term'] else None,f"at {h['place_text']}" if h['place_text'] and h['place_text']!=h['value'] else None) if x)
        print(f"  {h['id']}  {h['date_text'] or '-'}  {h['sl'] or h['subject']}: {cut(what,230)}  | said by {h['speaker'] or 'the document'}, {h['modality'] or '-'}{', '+h['stance'] if h['stance'] not in(None,'affirms') else ''}{'' if h['standing'] else ', no longer stands: '+str(h['status'])}  | {h['source_id'] or 'our own'} {cut(h['shelfmark'] or h['title'],70)}, {h['page'] or 'no page'} ({h['method'] or '-'})")
        if 'arguments' in h.keys() and h['arguments']: print('      for (+) and against (-)'+(f", probability {h['probability']:g}" if h['probability'] else '')+': '+' | '.join(json.loads(h['arguments'])))
    for x in q('SELECT id,text FROM passages WHERE source_id=?',i) if i[0]=='F' else []: print('  passage',x[0],cut(x[1],300))
    if i[0] in 'EHF' and cols('primary_sources'):
        k={'E':'event_id','H':'claim_id','F':'source_id'}[i[0]]
        for x in q(f'SELECT * FROM primary_sources WHERE {k}=?'+(' OR source_id=? AND claim_id IS NULL AND event_id IS NULL' if i[0]=='E' else ''),*([i] if i[0]!='E' else [i,r[0]['source_id']])): print('  document behind it, as cited by',x['stated_by']+':',x['reference'] or x['primary_source_id'],x['page'] or '',x['url'] or '',x['note'] or '')
def codes(k=None):
    if k in('group','groups'):
        for r in q('SELECT * FROM groups ORDER BY code'): print(f"{r['code']}  {r['name_en']} / {r['name_es']}\n    {r['definition_en']} {r['not_included_en'] or ''}")
    elif k:
        L=q('SELECT * FROM vocabulary WHERE vocabulary=? ORDER BY rowid',k)
        for r in L: print(f"{r['code']}  {r['label_es'] or r['label_en']}. {r['definition_en'] or ''}")
        if not L: print('No list has that name'); return codes()
    else: print('Lists: group, '+', '.join(r[0] for r in q('SELECT DISTINCT vocabulary FROM vocabulary ORDER BY 1')))
def group(g):
    n=q('SELECT * FROM groups WHERE code=?',g)
    if not n: print('No group has that code. See: find.py codes group'); return 1
    print(n[0]['name_en'],'|',n[0]['definition_en'])
    P=q("SELECT DISTINCT p.* FROM claims c JOIN persons p ON p.id=c.subject WHERE c.predicate='group' AND c.value=? AND c.standing=1 AND COALESCE(c.stance,'')<>'denies'",g); print(len(P),'people')
    C={}
    for r in P: c=(r['active_from'] or '')[:2]; C[c]=C.get(c,0)+1
    print('By the first year we know of them:',', '.join(f'{k}00s: {v}' if k else f'no date: {v}' for k,v in sorted(C.items())))
    print('Places:',', '.join(f'{r[0]} {r[1]}' for r in q("SELECT l.name,COUNT(DISTINCT c.subject) n FROM claims c JOIN places l ON l.id=c.place_id WHERE c.subject IN(SELECT subject FROM claims WHERE predicate='group' AND value=? AND standing=1) GROUP BY 1 ORDER BY 2 DESC LIMIT 15",g)))
    print('Words used:',', '.join(f'{r[0]} {r[1]}' for r in q("SELECT term,COUNT(*) FROM claims WHERE predicate='group' AND value=? AND term IS NOT NULL GROUP BY 1 ORDER BY 2 DESC LIMIT 20",g)))
    for r in [r for r in P if r['level']=='main'][:25]: print(' ',line_person(r))
def gaps():
    print('SEARCHES LEFT HALF DONE, OR THAT FOUND NOTHING')
    for r in q('SELECT * FROM searches ORDER BY id'): print(f"  {r['question']} | {r['where_searched']} | {r['status']} | words: {r['terms'] or '-'} | {cut(r['limits'],200)}")
    print('\nPEOPLE PER GROUP, FEWEST FIRST')
    print('  '+', '.join(f'{r[0]} {r[1]}' for r in q("SELECT g.code,COUNT(DISTINCT c.subject) n FROM groups g LEFT JOIN claims c ON c.value=g.code AND c.predicate='group' AND c.standing=1 GROUP BY 1 ORDER BY 2,1")))
    print('\nEVENTS PER CENTURY'); print('  '+', '.join(f"{r[0] or 'no date: '}{'00s: ' if r[0] else ''}{r[1]}" for r in q('SELECT SUBSTR(date_from,1,2),COUNT(*) FROM events GROUP BY 1 ORDER BY 1')))
    L=q("SELECT s.*,COUNT(DISTINCT c.subject) n FROM sources s JOIN claims c ON c.source_id=s.id WHERE s.type='case_file' GROUP BY s.id HAVING SUM(COALESCE(c.method,'')<>'catalogue')=0 ORDER BY n DESC,s.shelfmark")
    print(f'\nDOCUMENTS KNOWN ONLY FROM THE CATALOGUE: {len(L)}. Reading one of these adds the most. The first 40:')
    for r in L[:40]: print('  '+line_source(r))
    print('\nHOW MANY ARE INCOMPLETE')
    for k,s in(('events without a place',"SELECT COUNT(*) FROM events WHERE place IS NULL"),('events without a date',"SELECT COUNT(*) FROM events WHERE date_from IS NULL"),('main people without any place',"SELECT COUNT(*) FROM persons WHERE level='main' AND id NOT IN(SELECT who_id FROM stops)"),('main people known from one source only',"SELECT COUNT(*) FROM persons WHERE level='main' AND n_sources<2"),('main people without a life story',"SELECT COUNT(*) FROM persons WHERE level='main' AND life_story_es IS NULL"),('places whose coordinates nobody has checked',"SELECT COUNT(*) FROM places WHERE checked=0")): print(f'  {q(s)[0][0]:>6}  {k}')
def words(t):
    for n,s,f,l in(('PEOPLE','SELECT * FROM persons',('label','summary_es','life_story_es'),line_person),('EVENTS','SELECT * FROM events',('title_es','description_es','place','date_text'),line_event),('GROUPS OF PEOPLE','SELECT * FROM collectives',('description_es','place'),lambda r:r['id']+'  '+cut(r['description_es'])),('SOURCES','SELECT * FROM sources',('shelfmark','title'),line_source),('WORDS OF DOCUMENTS','SELECT * FROM passages',('text',),lambda r:f"{r['id']}  {r['source_id']}  {cut(r['text'],220)}")):
        print(n); show_list(matching(s,t,f),l,15)
def main(a):
    if not a or a[0] not in('person','who','event','source','place','group','words','show','codes','gaps') or len(a)<2 and a[0] not in('codes','gaps'): print(__doc__); return 2
    t=' '.join(a[1:])
    if a[0]=='person': show_list(person_rows(t),line_person)
    elif a[0]=='who': who(t)
    elif a[0]=='event': show_list(matching('SELECT * FROM events',t,('title_es','description_es','place','date_text')),line_event)
    elif a[0]=='source': show_list(source_rows(t),line_source)
    elif a[0]=='place': show_list(matching('SELECT * FROM places',t,('name','province','country')),lambda r:f"{r['id']}  {r['name']} ({r['type']}), {r['province'] or r['country']}  {r['lat']}, {r['lon']}  within {r['radius_km']} km")
    else: return {'group':group,'words':words,'show':show,'codes':codes,'gaps':lambda _='':gaps()}[a[0]](t or None) or 0
    return 0
if __name__=='__main__':
    try: sys.exit(main(sys.argv[1:]))
    except BrokenPipeError: os._exit(0)
