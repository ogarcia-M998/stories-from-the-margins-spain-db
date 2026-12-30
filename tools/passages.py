"""The source layer. Finds, in the reports where readings were first written down, the words that batches quote, and keeps them in
data/passages/ apart from every claim. Rows are only added. A quotation enters only if the report shows it, letter by letter, between
quotation marks, and never wider than the marks. An indented block without marks enters only if a reader has declared that the whole
block is the document (data/passages/declared-blocks.json). Everything else waits in unverified_quotes for a reader.
That rule is for quotations, which a program finds. A passage written out in a batch ("passages") was already chosen by a reader, who says
that these are the words of the document: its words must all stand in the report, in the same order, but they need no marks around them, and
points, line breaks and signs may differ. What stands in square brackets is the transcriber's. If its words are not there, the build stops:
until version 6.0.51 such passages were left out with no more than a warning, and 260 were lost.
Files:  <any>.json          passages: id, source_id, text, words_by…          (never edited)
        locations/*.json    where the words stand, how and by whom they were read (rows are only added)
        checks/*.json       second readings that were compared                    (rows are only added)
        words-by/*.json     a reader's decision on whose words they are           (rows are only added)
        withdrawn/*.json    passages taken out, with the reason                   (rows are only added)"""
import functools,csv,io,json,re,os,glob,collections
from lib import *
P=BASE+'data/passages/'; FROZEN=BASE+'data/frozen-reports/'
READ={'image':'image','blind_rereading':'image','htr':'htr','ocr':'ocr','catalogue':'catalogue','index':'index','study':'edition_or_study','search':'search_result'}
READER={'image':'ai_model','htr':'archive_software','ocr':'ocr_software','catalogue':'archive_staff','index':'archive_staff'}
CORE=('id','source_id','read_in_source_id','text','languages','words_by','words_by_basis','read_from','report','report_hash','recorded_on')
PLACE=('page','folio','image_from','image_to','position','hand','image_hash','transcription_rules','reader','read_on')
OURS=re.compile(r'\[(?:ficha|nota|confianza|lectura|resumen|traducci|n\. ?del|véase|cf\.)[^\]]*\]|\bconfianza \d|\[[^\]]*\d ?%[^\]]*\]|\bmarco-teorico/|\.md\b|https?://',re.I)   # labels of ours that have been found inside quotation marks
TAIL=re.compile(r'\s*\[ficha[^\]]*\]\s*$')
def tidy(s):   # the only liberties: line breaks, Markdown asterisks and the > of block quotations
    s=re.sub(r'<br ?/?>',' ',s); s=re.sub(r'(?m)^[ \t]*(?:> ?)+','',s); s=re.sub(r'\*+','',s)
    return re.sub(r'\s+',' ',s).strip()
def clean(s): return TAIL.sub('',tidy(str(s))).strip('«»“” ')
def words_by(read_from,stype):
    if read_from in('catalogue','index','search_result'): return 'archive_staff'
    if read_from=='edition_or_study' or stype in('book','article','catalogue','database'): return 'unclear'
    return 'document'
def where_in(page):
    """'ff. 46r-49r, img 12-13' -> folio and images, for looking them up. The page as cited is kept as it is."""
    p=str(page or ''); o={}
    m=re.search(r'\b(?:im[áa]g(?:en|enes|s)?|img|fotogramas?)\b\.?\s*(\d{1,4})(?:\s*[-–a]\s*(\d{1,4}))?',p,re.I)
    if m: o['image_from']=int(m[1]); o['image_to']=int(m[2]) if m[2] and int(m[2])>=int(m[1]) else int(m[1])
    m=re.search(r'\b(?:ff?|fols?|folios?)\b\.?\s*(\d{1,4}\s*(?:r|v|bis)?(?:\s*[-–]\s*\d{0,4}\s*[rv]?)?)',p,re.I) or re.search(r'\b(?:pp?|p[áa]gs?|p[áa]ginas?)\b\.?\s*(\d{1,4}(?:\s*[-–]\s*\d{1,4})?)',p,re.I)
    if m: o['folio']=re.sub(r'\s+','',m[1])
    return o
_C={}; LITERAL=('cita','transcripcion_breve')
def spans(path):
    """-> (raw text, tidied text, [quotations between marks], [indented blocks without marks])"""
    if path in _C: return _C[path]
    t=open(ROOT+path,encoding='utf-8',errors='replace').read(); L=[]; B=[]
    if not path.endswith('.md'):   # tables: only the columns kept for the words of the source
        if path.endswith('.jsonl'): R=[json.loads(l) for l in t.splitlines() if l.strip()]
        elif path.endswith('.csv'): R=list(csv.DictReader(io.StringIO(t)))
        else: R=[]
        L=[clean(r[k]) for r in R for k in LITERAL if r.get(k)]
    else:
        for part in re.split(r'(?m)^(?=#{1,6} )',t):   # an unclosed sign does not run past a heading
            st=[]
            for m in re.finditer('[«»]',part):
                if m[0]=='«': st.append(m.end())
                elif st:
                    a=st.pop()
                    if not st and m.start()-a<12000: L.append(tidy(part[a:m.start()]))
            L+=[tidy(m[1]) for m in re.finditer(r'“([^“”]{3,6000})”',part)]+[tidy(m[1]) for m in re.finditer(r'(?<![\w"])"([^"\n]{3,3000})"(?!\w)',part)]
            B+=[tidy(m[0]) for m in re.finditer(r'(?m)(?:^[ \t]*>.*\n?)+',part) if not re.search('[«»“”"]',m[0])]
    _C[path]=(t,tidy(t),[x for x in dict.fromkeys(L) if x],[x for x in dict.fromkeys(B) if x]); return _C[path]
def digits(s): return {str(int(x)) for x in re.findall(r'\d+',str(s or '')) if len(x)<9}
def in_its_row(path,q,shelf):
    """In a report that is a table, the words must stand in a row that carries the reference of the source: two notices say "de oficio quinquillero" and only one of them is ours"""
    if path.endswith('.md') or not digits(shelf): return True
    k=('rows',path)
    if k not in _C:
        t=open(ROOT+path,encoding='utf-8',errors='replace').read(); R=[json.loads(l) for l in t.splitlines() if l.strip()] if path.endswith('.jsonl') else list(csv.DictReader(io.StringIO(t))) if path.endswith('.csv') else []
        _C[k]=[([clean(r[c]) for c in LITERAL if r.get(c)],digits(' '.join(str(v) for v in r.values()))) for r in R]
    return any(digits(shelf)<=n and any(q in x for x in L) for L,n in _C[k])
def declared(r,q):
    f=P+'declared-blocks.json'
    if not os.path.exists(f): return False
    D={(x['report'],x['block']):x for x in read_json(f)}
    return any(q in b and D.get((r,sha(b)),{}).get('whole_block_is_document') for b in spans(r)[3])
def in_order(text,reports):
    """The report where all the words of a passage written out by a reader stand, in this order, or None. Marks, points and line breaks do not count, and what the transcriber put in square brackets may be missing or worded in another way"""
    z=lambda s:re.sub(r'[^\w]+','',norm(s))
    whole=z(text); part=[y for y in map(z,re.split(r'\0+',cut_brackets(text))) if y]
    for r in reports:
        if not os.path.isfile(ROOT+r): continue
        k=('letters',r)
        if k not in _C: _C[k]=z(spans(r)[1])
        t=_C[k]
        if whole and whole in t: return r
        at=t.find(part[0]) if part else -1
        while at>=0:   # the pieces follow one another, with no more between them than the brackets and labels can take
            i=at
            for y in part:
                j=t.find(y,i)
                if j<0 or j-i>1500: i=-1; break
                i=j+len(y)
            if i>=0: return r
            at=t.find(part[0],at+1)
    return None
def cut_brackets(s):
    o=[]; n=0
    for c in str(s):
        n+=c=='['; o.append('\0' if n or c==']' else c); n-=c==']' and n>0
    return ''.join(o)
def quoted(reports):
    """All the words shown between marks in these reports, flattened: to test whether a word was really quoted."""
    k=tuple(sorted(reports))
    if k not in _C: _C[k]=' | '.join(' '+norm(x)+' ' for r in k if os.path.isfile(ROOT+r) for q in(spans(r)[2],[b for b in spans(r)[3] if declared(r,b)]) for x in q if not OURS.search(x))
    return _C[k]
def is_quoted(w,reports,more=()):
    W={norm(re.sub(r'\[[^\]]*\]|…',' ',str(w))),norm(str(w))}-{''}   # the second form: the report has the same sign of the reader, such as "navan [nacían ?]"
    return any(' '+w+' ' in quoted(reports) or any(' '+w+' ' in ' '+norm(x)+' ' for x in more if x) for w in W)
def former():
    """{source identifier: the shelfmarks it had before somebody corrected them}: the report goes on saying the old one"""
    if 'former' not in _C:
        D=_C['former']=collections.defaultdict(list)
        for f in files('data/batches'):
            for x in read_json(f).get('corrections') or []:
                if x.get('what')=='shelfmark' and x.get('before') and x['before'] not in D[x['about']]: D[x['about']].append(x['before'])
    return _C['former']
def naming(srcs):
    """-> function: the keys of the sources whose reference a text gives: the PARES number, or the numbers of the shelfmark, in order and near one another"""
    P_=[]
    for s,o in [(s,dict(o,shelfmark=z)) for s,o in srcs.items() for z in [o.get('shelfmark')]+former().get(o.get('id'),[])]:
        n=re.findall(r'\d+',str(o.get('shelfmark') or '')); k=[] if n else [x for x in norm(str(o.get('shelfmark') or o.get('title') or '')).split() if len(x)>4][:3]
        n=[x.lstrip('0') or '0' for x in n]; j=str(o.get('pares_id') or '').lstrip('0')
        P_.append((s,j,n,re.compile(r'(?<!\d)'+r'\D{1,25}'.join('0*'+x for x in n)+r'(?!\d)') if n else None,k if len(k)>1 else []))
    by_number=collections.defaultdict(list); no_number=[]   # only the sources with a number of the text are looked at: each stands under its longest one
    for x in P_:
        if x[1]: by_number[x[1]].append(x)
        if x[2]: by_number[max(x[2],key=len)].append(x)
        if x[4]: no_number.append(x)
    def who(t):
        d={x.lstrip('0') or '0' for x in re.findall(r'\d+',t)}; f=None; o=set()
        for s,j,n,r,k in [x for y in d for x in by_number.get(y,())]+no_number:
            if j and j in d or n and all(x in d for x in n) and r.search(t): o.add(s)
            elif k:
                f=f or norm(t)
                if all(x in f for x in k): o.add(s)
        return o
    return who
flat_=functools.lru_cache(maxsize=600000)(lambda s:' '+norm(re.sub(r'\[[^\]]*\]|…',' ',str(s or '')))+' ')
def said_of(path,srcs):
    """[(keys of the sources a part of the report speaks of, [its words between marks])]. A part is a row of a table, or a section; a section
    that gives no reference goes on speaking of the last one named. path: a file. srcs: {key: source}"""
    k=('of',path,id(srcs))   # srcs is kept with the answer, so that its id is not used again for another
    if k in _C: return _C[k][0]
    t=open(path,encoding='utf-8',errors='replace').read(); L=[]; last=set(); w_=('who',id(srcs))
    if w_ not in _C: _C[w_]=(naming(srcs),srcs)
    who=_C[w_][0]
    if not path.endswith('.md') or t.lstrip()[:1]=='{':
        R=[json.loads(l) for l in t.splitlines() if l.strip()[:1]=='{'] if t.lstrip()[:1]=='{' else list(csv.DictReader(io.StringIO(t)))
        L=[(who(' '.join(str(v) for v in r.values())),[flat_(r[c]) for c in LITERAL if r.get(c)]) for r in R if any(r.get(c) for c in LITERAL)]
    else:
        for sec in re.split(r'(?m)^(?=#{1,6} )',t):
            here=who(sec)
            for q in re.split(r'\n\s*\n|\n(?=\s*(?:[-*|]|\d+\.) ?)',sec):
                marks=lambda q:[flat_(m) for m in re.findall(r'«([^«»]+)»|“([^“”]+)”|"([^"\n]+)"',q) for m in m if m]; w=marks(q)
                if not w: continue
                x=who(q)
                if len(x)>1:   # a paragraph that names several documents: only a sentence that names one of them says whose the words are
                    for z in re.split(r'(?<=[.;])\s+(?=[A-ZÁÉÍÓÚÑ«*(])|;\s+',q):
                        y=who(z); L.append((y if len(y)==1 else set(),marks(z)))
                else: L.append((x or (set() if q.lstrip()[:1]=='|' and here else here or last),w))
            for b in re.findall(r'(?m)(?:^[ \t]*>.*\n?)+',sec): L.append((here or last,[flat_(tidy(b))])) if re.search('[«»]',b) or declared_(b) else None
            last=here or last
    _C[k]=(L,srcs); return L
def declared_(b):
    f=P+'declared-blocks.json'
    if 'declared' not in _C: _C['declared']={x['block'] for x in read_json(f) if x.get('whole_block_is_document')} if os.path.exists(f) else set()
    return sha(tidy(b)) in _C['declared']
def its_words(w,key,srcs,paths,more=()):
    """are these words quoted as the words of THAT source? more: quotations already known to be of it"""
    w=flat_(w); return not w.strip() or any(w in flat_(x) for x in more if x) or any(any(w in x for x in q) for p in paths for s,q in said_of(p,srcs) if key in s)
def rows(sub):
    L=[]
    for p in sorted(glob.glob(P+(sub+'/' if sub else '')+'*.json')):
        if os.path.basename(p)!='declared-blocks.json': L+=read_json(p)
    return L
def load(stop):
    """Everything on disk, checked. stop(message) is called for damage."""
    by={}
    for x in rows(''):
        if x['id']!=hid('T',x['source_id'],x['text']): stop(f'PASSAGE ALTERED: {x["id"]} no longer matches its source and its words')
        if x['id'] in by: stop('PASSAGE TWICE: '+x['id'])
        by[x['id']]=x
    for p in glob.glob(FROZEN+'*.md'):
        if sha(open(p,encoding='utf-8',errors='surrogateescape',newline='').read())!=os.path.basename(p)[:-3]: stop('FROZEN REPORT ALTERED: '+os.path.basename(p))
    for i,x in by.items():
        if not os.path.exists(FROZEN+x['report_hash']+'.md'): stop(f'FROZEN REPORT MISSING: {x["report_hash"]}, needed by {i}')
    loc=rows('locations'); chk=rows('checks'); wb=rows('words-by'); wd={x['id']:x for x in rows('withdrawn')}
    for n,L,k in(('locations',loc,('passage_id',)),('checks',chk,('passage_id','second_passage_id','preferred_passage_id')),('words-by',wb,('passage_id',))):
        for x in L:
            for z in k:
                if x.get(z) and x[z] not in by: stop(f'passages/{n}: {x[z]} does not exist')
    for i in wd:
        if i not in by: stop('passages/withdrawn: '+i+' does not exist')
    for x in chk:
        a,b=by.get(x['passage_id']),by.get(x.get('second_passage_id'))
        if a and b and a['source_id']!=b['source_id']: stop(f'passages/checks: {a["id"]} and {b["id"]} are of two documents: they cannot be two readings of one text')
    return by,loc,chk,wb,wd
def images(page):
    """the images that a page names: 'img 3, 5-7' -> {3,5,6,7}; nothing when it names none"""
    m=re.fullmatch(r'(?:img?s?|im[aá]gen(?:es)?)\.? *([\d ,;y-]+)',(page or '').strip().lower().replace('–','-'))
    return {n for a,b in re.findall(r'(\d+)(?: *- *(\d+))?',m[1]) if int(b or a)-int(a)<400 for n in range(int(a),int(b or a)+1)} if m else set()
def elsewhere(page,pages):
    """True when both sides name images and none is the same"""
    a=images(page); L=[images(x) for x in pages]
    return bool(a and L and all(L) and not any(a&x for x in L))
def harvest(quotes,given,srcs,disk,today):
    """quotes: [dict(text,source_id,method,page,language,reports,where)]. given: passages written out in batches.
    -> passages in force, locations, links, unverified, new things to write (after the build succeeds)"""
    by,loc,_,wb,wd=disk; by=dict(by); loc=list(loc); new=dict(passages=[],locations=[],frozen={}); links=[]; bad=[]; bysrc=collections.defaultdict(list)
    for i,x in by.items():
        if i not in wd: bysrc[x['source_id']].append(x)
    f=P+'declared-blocks.json'; decl={(x['report'],x['block']):x for x in read_json(f)} if os.path.exists(f) else {}
    lk=lambda o:json.dumps({k:o[k] for k in ('passage_id',)+PLACE if k not in('folio','image_from','image_to') and o.get(k)},sort_keys=True,ensure_ascii=False); have={lk(o) for o in loc}; paged=collections.defaultdict(set); [paged[o['passage_id']].add(o.get('page')) for o in loc]
    def add(o,place):
        o=dict(id=hid('T',o['source_id'],o['text']),**{k:v for k,v in o.items() if k in CORE and v not in(None,'',[])})
        if o['id'] in wd: return None
        if o['id'] not in by: o['recorded_on']=today; by[o['id']]=o; new['passages'].append(o); bysrc[o['source_id']].append(o)
        if place: put(o['id'],place)
        return by[o['id']]
    def put(i,place):
        q=dict(dict(passage_id=i,**where_in(place.get('page'))),**{k:v for k,v in place.items() if k in PLACE and v not in(None,'',[])})
        if lk(q) in have or paged[i] and not q.get('page') or q.get('page') in paged[i] and not any(q.get(k) for k in('position','hand','image_hash','read_on')): return
        q['added_on']=today; have.add(lk(q)); paged[i].add(q.get('page')); loc.append(q); new['locations'].append(q)
    hashes={}
    def freeze(r,t): h=hashes[r]=hashes.get(r) or sha(t); new['frozen'].setdefault(h,(r,t)) if not os.path.exists(FROZEN+h+'.md') else None; return h
    def locate(q,reports,shelf='',key=None):
        """-> ('ok', whole quotation or None, report, frozen hash, basis) or (why,)"""
        lit=blk=dirty=other=False; amb=None
        for r in [r for r in reports if os.path.isfile(ROOT+r)]:
            t,flat,L,B=spans(r); lit|=q in flat
            if any(q in x for x in L) and not any(in_its_row(r,q,z) for z in [shelf]+former().get((srcs.get(key) or {}).get('id'),[])): other=True; continue
            full=[x for x in L if q in x]; ok=[x for x in full if not OURS.search(x)]; dirty|=bool(full) and not ok
            if ok:
                u=[x for x in ok if not any(x!=y and x in y for y in ok)]
                if len(u)==1:   # never wider than the row or part that speaks of this very document
                    mine=u[0]==q or key is not None and its_words(u[0],key,srcs,[ROOT+r]); return 'ok',u[0] if mine else None,r,freeze(r,t),'rule'
                amb=amb or('ok',None,r,freeze(r,t),'rule')
            elif not full:
                for b in B:
                    if q in b:
                        x=decl.get((r,sha(b)))
                        if x and x['whole_block_is_document'] and not OURS.search(b): return 'ok',b,r,freeze(r,t),'reader'
                        blk=True
        return amb or(('in_the_row_of_another_source' if other else 'has_our_words' if dirty else 'block_not_declared' if blk else 'not_shown_as_quotation' if lit else 'not_literal'),)
    keys={}; late=[]; new['refused']=[]
    for g in given:
        t=clean(g['text']); r=locate(t,g['reports'],srcs[g['source_id']].get('shelfmark'),g['source_id'])
        if r[0]!='ok': late.append((g,t,r[0])); continue
        x=add(dict(g,text=t,words_by_basis='reader',report=r[2],report_hash=r[3]),g)
        if x and g.get('key'): keys[g['key']]=x['id']
    z=lambda s:re.sub(r'[^\w]+','',norm(s))
    for g,t,why in late:   # after the others, so that a text already kept with its own signs is not kept twice
        r=in_order(t,g['reports']); w=z(t); x=min((x for x in bysrc[g['source_id']] if x['id'] not in wd and w and w in z(x['text'])),key=lambda x:(len(x['text']),x['id']),default=None)
        if x: put(x['id'],g)
        elif r and not OURS.search(t): x=add(dict(g,text=t,words_by_basis='reader',report=r,report_hash=freeze(r,spans(r)[0])),g)
        else:
            bad.append(dict(where=g['where'],text=g['text'],why=why,source_id=g['source_id'],page=g.get('page')))
            if any(os.path.isfile(ROOT+q) for q in g['reports']): new['refused'].append((g.get('key'),'it holds words of ours' if r else 'its words are not in the report',g['text'][:80]))
        if x and g.get('key'): keys[g['key']]=x['id']
    good=[]
    for q in quotes:   # first find every passage, then link: otherwise the links would depend on the order
        t=clean(q['text'])
        if len(t)<2: continue
        rf=READ.get(q['method']); st=srcs[q['source_id']].get('type'); place=dict(page=q['page'],reader=READER.get(rf),transcription_rules=['gap_not_explained'] if '[...]' in t or '[…]' in t else ['not_stated'])
        if not any(t in x['text'] for x in bysrc[q['source_id']]):
            r=locate(t,q['reports'],srcs[q['source_id']].get('shelfmark'),q['source_id'])
            x=add(dict(source_id=q['source_id'],text=r[1] or t,languages=[q['language']] if q.get('language') else None,read_from=rf,words_by=words_by(rf,st),words_by_basis='rule',report=r[2],report_hash=r[3]),{}) if r[0]=='ok' else None
            if not x: bad.append(dict(where=q['where'],text=q['text'],why=r[0] if r[0]!='ok' else 'has_our_words',source_id=q['source_id'],page=q['page'])); continue
        good.append((q,t,place))
    # Short words, such as a signature, stand in many passages of one source. First the passage of the page that the statement cites; when no page
    # says it, one from the statement's own report; then the shortest. Otherwise a new batch with the same signature draws the statement away
    def near(x,q): here=bool(q['page'] and q['page'] in paged[x['id']]); return(not here,not here and x.get('report') not in q['reports'],len(x['text']),x['id'])
    for q,t,place in good:
        x=min((x for x in bysrc[q['source_id']] if t in x['text']),key=lambda x:near(x,q))
        if len(x['text'])>len(t) and elsewhere(q['page'],paged[x['id']]):   # the same words stand on another page of the document, inside a longer text: that text is not on the page cited, so the words themselves become a passage of that page
            r=locate(t,q['reports'],srcs[q['source_id']].get('shelfmark'),q['source_id']); rf=READ.get(q['method'])
            if r[0]=='ok': x=add(dict(source_id=q['source_id'],text=t,languages=[q['language']] if q.get('language') else None,read_from=rf,words_by=words_by(rf,srcs[q['source_id']].get('type')),words_by_basis='rule',report=r[2],report_hash=r[3]),{}) or x
        put(x['id'],place)
        links.append(dict(q['where'],passage_id=x['id'],relation='supports',words=t,words_en=q.get('en'),page=q['page'],decided_by='rule'))
    last={x['passage_id']:x for x in wb}   # the last decision of a reader prevails over the rule
    live={i:dict(x,**({'words_by':last[i]['words_by'],'words_by_basis':'reader'} if i in last else {})) for i,x in sorted(by.items()) if i not in wd}
    return live,[o for o in loc if o['passage_id'] in live],links,bad,new,keys
def save(new,stamp):
    os.makedirs(FROZEN,exist_ok=True)
    f=FROZEN+'index.json'; idx=read_json(f) if os.path.exists(f) else []
    for h,(r,t) in sorted(new['frozen'].items()):
        with open(FROZEN+h+'.md','w',encoding='utf-8',errors='surrogateescape',newline='') as g: g.write(t)
        idx.append(dict(hash=h,report=r,frozen_on=stamp[:10]))
    if new['frozen']: write_json(f,idx)
    os.makedirs(P+'locations',exist_ok=True); s=re.sub(r'\D','',stamp)
    if new['passages']: write_json(P+f'harvest-{s}.json',new['passages'])
    if new['locations']: write_json(P+f'locations/harvest-{s}.json',new['locations'])
