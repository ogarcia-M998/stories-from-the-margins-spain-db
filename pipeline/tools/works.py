"""Literary works and the like: what was written about a group, with its characters and its scenes. Reads data/works/*.json, the files that
contributions bring and tools/check_works.py of the public repository checks. docs/WORKS.md explains every field.
Nobody here is a person of the database, and no scene is an event. The book is a document like any other: documents() puts it among the sources, and its words among the passages.
Identifiers depend on the batch and the key, as in check_works.rows: a key is never used again for something else."""
import glob,os,json,re,collections
from lib import hid,parse_date,norm
KIND={'works':('works','WK'),'editions':('work_editions','WE'),'passages':('work_passages','WP'),'characters':('characters','CH'),'episodes':('episodes','EP'),'portrayals':('portrayals','PO')}
# field of the file -> (column, table of the file where its key is looked for)
ONE={'work':('work_id','works'),'edition':('edition_id','editions'),'passage':('passage_id','passages'),'speaker':('speaker_id','characters')}
MANY={'by':('by_ids','characters'),'to':('to_ids','characters'),'about':('about_ids','characters'),'passages':('passage_ids','passages')}
def corrections(base):
    """What a file says that it changed, for the table of corrections: about = the identifier of the record"""
    L=[]; t=lambda v:v if v is None or isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    for p in sorted(glob.glob(os.path.join(base,'works','*.json'))):
        j=json.load(open(p,encoding='utf-8'))
        L+=[dict(about=hid(KIND[c['table']][1],j['batch'],c['table'],c['record']),what=c['field'],before=t(c.get('before')),after=t(c.get('after')),cause=c.get('cause') or 'misreading',reason=c['reason_es'],corrected_on=c['on'],batch=j['batch']) for c in j.get('corrections') or []]
    return L
def rows(base,today):
    """-> (the six tables, errors). today turns the identifier of a person, an event, a source, a collective or a place into the one of today, or None"""
    T={t:[] for t,_ in KIND.values()}; E=[]
    for p in sorted(glob.glob(os.path.join(base,'works','*.json'))):
        j=json.load(open(p,encoding='utf-8')); b=j['batch']; keys={z:{x['key'] for x in j.get(z) or []} for z in KIND}
        for z,(t,letter) in KIND.items():
            for n,x in enumerate(j.get(z) or [],1):
                w=f'works, {b}, {z}.{x["key"]}'; r=dict(id=hid(letter,b,z,x['key']),batch=b,position=n)
                def at(o,k):
                    if k not in keys[o]: E.append(f'{w}: "{k}" is not in {o}')
                    return hid(KIND[o][1],b,o,k)
                def real(i):
                    y=today(i)
                    if not y: E.append(f'{w}: {i} does not exist')
                    return y
                for f,v in x.items():
                    if f=='key' or v in(None,'',[]): continue
                    if f in ONE: r[ONE[f][0]]=at(ONE[f][1],v)
                    elif f in MANY: r[MANY[f][0]]=[at(MANY[f][1],k) for k in v]
                    elif f=='order': r['story_order']=v
                    elif f=='real_person': 
                        if v[:2] not in('P-','C-'): E.append(f'{w}: real_person is a person or a collective, and {v} is neither')
                        y=r['real_actor_id']=real(v)
                        if y and y[:2]=='P-': r['real_person_id']=y
                    elif f=='place_id': r[f]=real(v)
                    elif f=='refers_to': r[f]=[dict(y,id=real(y['id'])) for y in v]
                    elif z=='characters' and f=='groups': r[f]=[dict({k:q for k,q in g.items() if k!='passage'},passage_id=at('passages',g['passage'])) for g in v]
                    else: r[f]=v
                T[t].append(r)
    return T,E

ROLE={**dict.fromkeys(('case_file','register','letter','royal_order','parish_entry','gazette','early_print'),'of_the_time'),**dict.fromkeys(('novel','short_novel','tale','play','poem','song','sketch'),'literature'),'article':'study','database':'finding_aid','own_report':'ours'}   # book and essay: old or modern, so somebody has to look
def address(u):
    """One key for all the addresses of one book: archive.org gives each page its own"""
    m=re.search(r'archive\.org/(?:details|stream|download)/([^/?#]+)',u or ''); return 'archive.org/'+m[1].lower() if m else re.sub(r'^https?://(www\.)?|#.*$|/$','',u or '')
def words(base):
    """The passages of the works, before anything else is known of them: {WP-…: its words, and what its work says of itself}. A link of a batch may name one, if the work does not present itself as invented"""
    D={}
    for p in sorted(glob.glob(os.path.join(base,'works','*.json'))):
        j=json.load(open(p,encoding='utf-8')); b=j['batch']; truth={x['key']:x.get('truth') for x in j.get('works') or []}; of={x['key']:truth.get(x.get('work')) for x in j.get('editions') or []}
        for x in j.get('passages') or []: D[hid('WP',b,'passages',x['key'])]=dict(id=hid('WP',b,'passages',x['key']),text=x['text'],words_by='document',truth=of.get(x['edition']))
    return D
def title_of(L):
    """The title of a book that carries several works, each with the title of the book as its reader wrote it: what they share"""
    if len(set(L))==1: return L[0]
    t=re.sub(r'[\s:,;.(«"]+$','',os.path.commonprefix(sorted(L))); return t if len(t)>=15 else L[0]
def documents(T,srcs,known=()):
    """The books of the works, as documents. T: the tables of rows(). srcs: the documents that batches bring. A book that is there already is that one.
    known: identifiers given before. -> (new sources, {edition: document}, passages, locations, errors)"""
    E=[]; by=collections.defaultdict(list); work={x['id']:x for x in T['works']}; there=collections.defaultdict(set); new=[]; home={}
    said={e['id']:e.pop('role') for e in T['work_editions'] if 'role' in e}   # what a reader says that the book is to us, when the rule cannot tell
    for i,q in srcs.items():
        if q.get('url'): there[address(q['url'])].add(i)
    for e in T['work_editions']: by[address(e['url'])].append(e)
    for u,L in by.items():
        i=hid('F','work',u); W=[work[e['work_id']] for e in L]; old=there.get(u,set())
        if len(old)==1:
            if i in known and i not in old: E.append(f'works: the book {L[0]["url"]} is already the document {i}. Write "id": "{i}" in the source of the batch that names it as {min(old)}')
            i=min(old)
        elif old: E.append(f'works: the book {L[0]["url"]} is several documents already: {", ".join(sorted(old))}. Say which with "read_in", or join them')
        else:
            forms={x['form'] for x in W}; y={e['year'] for e in L}; year=min(y) if len(y)==1 else None; ru={e['reuse'] for e in L}; f=parse_date(year)
            t=title_of([e['title'] for e in L]); m=re.search(r'\s*[:,]?\s*«([^«»]+)»$',t); t=t[:m.start()] if m and len(W)==1 and norm(m[1]) in norm(W[0]['title']) and m.start()>=15 else t   # the piece that was read is the title of the work, not that of the book
            new.append(dict(id=i,title=t,type=next(iter(forms)) if len(forms)==1 and forms!={'other'} else 'book',date=year,date_from=f[0],date_to=f[1],url=min(e['url'] for e in L),reuse=next(iter(ru)) if len(ru)==1 else 'unknown',shelfmark=None,pares_id=None,credit=None,found_by=None,variants=[]))
        home.update({e['id']:i for e in L}); r={said[e['id']] for e in L if e['id'] in said}
        if r:
            q=srcs[i] if i in srcs else new[-1]; r|={q['_role']} if q.get('_role') else set()
            if len(r)>1: E.append(f'works: readers do not agree on the role of the book {L[0]["url"]}: {", ".join(sorted(r))}')
            else: q['_role']=min(r)
    ed={e['id']:e for e in T['work_editions']}; P=[]; O=[]
    for x in T['work_passages']:
        e=ed[x['edition_id']]; w=work[e['work_id']]
        P.append(dict(id=x['id'],source_id=home[e['id']],text=x['text'],languages=[w['language']],words_by='document',words_by_basis='rule',read_from=x['read_from'],recorded_on=e['opened_on'],edition_id=e['id'],file_order=x['position']))
        O.append(dict(passage_id=x['id'],page=x['page'],image_from=x['image'] or None,image_to=x['image'] or None,transcription_rules=['not_stated'],reader={'image':'ai_model','ocr':'ocr_software'}.get(x['read_from']),added_on=e['opened_on']))
    return new,home,P,O,E
def role(q,said,discourses):
    """What a document is to us -> (role, who decided). said: what readers wrote in their batches. discourses: of the works that it carries"""
    if said: return said,'reader'
    r='literature' if set(discourses)&{'literary','oral'} else ROLE.get(q.get('type')); d=q.get('date_to') or ''
    if not r and q.get('type')=='catalogue': r='finding_aid' if re.match(r'cat[áa]logo\b',(q.get('shelfmark') or q.get('title') or ''),re.I) else 'of_the_time'   # a paper that we know by its entry in a catalogue is that paper, and not the catalogue
    if not r and q.get('type') in('press','other') and d and d<'1950': r='of_the_time'
    return r,'rule' if r else None
