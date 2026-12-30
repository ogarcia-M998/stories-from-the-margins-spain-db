"""Shared helpers: identifiers, dates, ages, shelfmarks, amounts, figures."""
import functools,hashlib,json,re,unicodedata,calendar,os,datetime
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; ROOT=(os.environ.get('PROJECT_ROOT') or os.path.dirname(BASE[:-1])).rstrip('/')+'/'   # the reports live beside the database folder
def hid(pref,*partes): return pref+'-'+hashlib.sha256('/'.join(str(p) for p in partes).encode()).hexdigest()[:12]
JOINED_PLACES={'L-salvatierra-alava':'L-agurain-alava','L-el-puente-del-arzobispo-toledo':'L-puente-del-arzobispo-toledo','L-la-rochelle-francia':'L-la-rochela-francia'}   # two records of one place: the identifier that is no longer used, and the one that is
def norm(s):
    s=str(s or ''); return _norm(s) if len(s)>4000 else _short(s)   # the same short words are asked for millions of times in a build: they are worked out once
def _norm(s):
    s=unicodedata.normalize('NFD',s);s=''.join(c for c in s if unicodedata.category(c)!='Mn').lower()
    return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9]+',' ',s)).strip()
_short=functools.lru_cache(maxsize=600000)(_norm)
_SIG=[(re.compile(r'\b(?:'+a+r')\b'),b) for a,b in(
 ('archivo historico nacional','ahn'),('archivo general de simancas','ags'),('archivo (?:general )?de la corona de aragon','aca'),('archivo general de indias','agi'),
 ('archivo de la (?:real )?chancilleria de valladolid','archv'),('archivo de la (?:real )?chancilleria de granada','archgr'),
 ('inquisicion','inq'),('registro general del sello|registro del sello(?: de corte)?','rgs'),('camara de castilla','cca'),('(?:libros? de )?cedulas','ced'),
 ('consejo de aragon','ca'),('(?:registro|reg) (?:de )?(?:reales )?ejecutorias|reales ejecutorias|ejecutorias','ejec'),('gacetas?(?: de madrid)?','gaceta'),
 ('expedientes?','exp'),('legajos?|legs','leg'),('libros?|libs?','l'),('cancilleria','canc'),('registros?|regs','reg'),('numeros?|num|no','n'),('documentos?|docs','doc'),('ramos?','r'),('cajas','caja'))]
def norm_shelfmark(s,tipo=None):
    """Clave de una signatura. Conserva lo que distingue (libro/legajo, ramo/número, caja) y quita solo lo que en esa serie sobra."""
    s=norm(s)
    for a,b in _SIG: s=a.sub(b,s)
    s=re.sub(r'\b0+(?=\d)','',re.sub(r'\b([a-z]+)(\d+)\b',lambda m:m[1]+' '+m[2] if m[1] in('exp','leg','l','n','r','reg','caja','doc') else m[0],s))
    if tipo=='gazette' and re.match(r'\d{4} \d',s): s='gaceta '+s
    s=re.sub(r'^ags camara\b','ags cca',s); s=re.sub(r'^ags (ced|rgs)\b',lambda m:'ags cca ced' if m[1]=='ced' else 'ags rgs',s); s=re.sub(r'^ags cca rgs\b','ags rgs',s)
    if s.startswith('aca '): s=re.sub(r'^aca (?:(?:real )?canc|c)\b','aca canc',s); s=re.sub(r'^aca reg\b','aca canc',s); s=re.sub(r'^aca canc reg\b','aca canc',s)
    if s.startswith('archv '): s=re.sub(r'^archv re\b','archv ejec',s); s=re.sub(r'^(archv ejec) caja\b',r'\1',s)
    if s.startswith('ags cca ced '): s=re.sub(r'^(ags cca ced) l\b',r'\1',s)
    if s.startswith('ags rgs '):
        s=re.sub(r'^(ags rgs) leg\b',r'\1',s)
        s=re.sub(r'^ags rgs (\d{4})(\d\d)\b',r'ags rgs \1 \2',s); s=re.sub(r'^(ags rgs \d{4}) 0(\d)\b',r'\1 \2',s)
    return re.sub(r'\b(exp|leg|n|doc)\b ?','',s).strip().replace(' ','/')
def source_key(o):
    if o.get('shelfmark') and (re.search(r'\d',o['shelfmark']) or o.get('type') in('book','article','early_print','catalogue','database')) and not re.fullmatch(r'ags/rgs/\d{4}',norm_shelfmark(o['shelfmark'])): return norm_shelfmark(o['shelfmark'],o.get('type'))   # «AGS, RGS, 1492» es un año, no un documento
    if o.get('shelfmark'): return 'sin-numero/'+'/'.join(norm(str(o.get(k) or '')) for k in('shelfmark','pares_id','date','title'))   # «ARCHV» a secas no identifica un documento
    # sin signatura: dos números de un periódico o dos cartas con el mismo título no son la misma fuente
    return 'tit/'+norm(o['title'])+('/'+str(o['date']) if o.get('date') and o.get('type') not in('book','article','early_print','catalogue','database') else '')
_U=re.compile(r'^(\d{3,4})(?:-(\d{2})(?:-(\d{2}))?)?$')
def _dias(y,m): return 29 if m==2 and y%4==0 and y<=1752 else calendar.monthrange(y,m)[1]   # 1500 fue bisiesto en el calendario juliano
def _mes(y,m,k): n=y*12+m-1+k; return f'{n//12:04d}-{n%12+1:02d}'
def _uno(s):
    s=re.sub(r'\?$','',re.sub(r'\?~$','~',s)); ap=s.endswith('~'); s=s[:-1] if ap else s
    m=_U.match(s)
    if not m: raise ValueError('fecha ilegible: '+s)
    y,mo,d=int(m[1]),m[2],m[3]
    if not 300<=y<=2026: raise ValueError('año fuera de rango: '+s)
    if d:
        if not(1<=int(mo)<=12 and 1<=int(d)<=_dias(y,int(mo))): raise ValueError('día o mes imposible: '+s)
        a=b=f'{y:04d}-{mo}-{d}'
    elif mo:
        if not 1<=int(mo)<=12: raise ValueError('mes imposible: '+s)
        a,b=f'{y:04d}-{mo}-01',f'{y:04d}-{mo}-{_dias(y,int(mo)):02d}'
    else: a,b=f'{y:04d}-01-01',f'{y:04d}-12-31'
    if ap:   # "about": five years around a year, three months around a month, ten days around a day
        if not mo: a,b=f'{y-5:04d}-01-01',f'{y+5:04d}-12-31'
        elif not d: a,b=_mes(y,int(mo),-3)+'-01',(lambda q:q+f'-{_dias(int(q[:4]),int(q[5:7])):02d}')(_mes(y,int(mo),3))
        else: x=datetime.date(y,int(mo),min(int(d),calendar.monthrange(y,int(mo))[1])); a,b=(x-datetime.timedelta(10)).isoformat(),(x+datetime.timedelta(10)).isoformat()
    return a,b
def parse_date(s):
    """'1682' '1682-09' '1682-09-07' '1670~' '1679..1691' '..1688' '1688..' ; sufijo ? = lectura dudosa. -> (desde,hasta)"""
    if s in(None,''): return None,None
    s=str(s).strip()
    if '..' in s:
        if s.count('..')!=1 or not s.strip('.?'): raise ValueError('intervalo ilegible: '+s)
        a,b=s.split('..'); b='' if b=='?' else b
        d=_uno(a)[0] if a else None; h=_uno(b)[1] if b else None
        if d and h and d>h: raise ValueError('intervalo invertido: '+s)
        return d,h
    return _uno(s)
def date_union(fs):
    """Fecha de una fuente que varios lotes fechan de forma distinta: la que contiene a las demás o, si no hay, el intervalo que las abarca."""
    fs=[f for f in dict.fromkeys(fs) if f]
    if len(fs)<2: return fs[0] if fs else None
    d=[parse_date(f)[0] for f in fs]; h=[parse_date(f)[1] for f in fs]
    a=None if None in d else min(d); b=None if None in h else max(h)
    for f in fs:
        if parse_date(f)==(a,b): return f
    n=4 if a and b and a[:4]!=b[:4] else 10
    return (a or '')[:n]+'..'+(b or '')[:n]
def birth_from_age(valor,desde,hasta):
    """Años (mínimo, máximo) de nacimiento, o None. Con edad E en el año A: [A-E-1, A-E], más holgura."""
    v=norm(re.sub(r'(\d)?\s*(½|\b1/2\b)',r'\1',str(valor or ''))); n=[int(x) for x in re.findall(r'\b\d{1,3}\b',v)]
    if not n or not desde or not hasta: return None
    if re.search(r'\b(mes|meses|dias?|semanas?)\b',v):
        if not re.search(r'\d+ anos?\b',v): q=max(n)//12 if 'mes' in v else 0; return int(desde[:4])-q-1,int(hasta[:4])-q
        lo=hi=n[0]
    else: lo,hi=min(n),max(n)
    if hi>115: return None
    k=5 if lo%10==0 and lo>=20 else 2 if lo>=12 else 1
    if re.search(r'\b(mas de|mayor de|pasados?)\b',v) or '>' in str(valor): hi=max(hi,min(lo+40,100))
    elif re.search(r'\b(menos de|menor de)\b',v) or '<' in str(valor): lo=0
    return int(desde[:4])-hi-1-k,int(hasta[:4])-lo+k
def _sin_repetir(pares):
    d=dict(pares)
    if len(d)!=len(pares):
        v=set(); raise ValueError('clave JSON repetida (se perdería un dato): '+', '.join(sorted({k for k,_ in pares if k in v or v.add(k)})))
    return d
def read_json(p):
    with open(p,encoding='utf-8') as f: return json.load(f,object_pairs_hook=_sin_repetir)
def write_json(p,o,compact=False):
    t=p+'.tmp'
    with open(t,'w',encoding='utf-8') as f: f.write(json.dumps(o,ensure_ascii=False,separators=(',',':')) if compact else json.dumps(o,ensure_ascii=False,indent=1))
    os.replace(t,p)

# --- amounts
_NUM=r'\d+(?:\.\d+)?'; _TOK=re.compile(r'(?:('+_NUM+r')(\.\.)?('+_NUM+r')?([~?]*)|(\?)) ([^\d?]+)')
SYSTEM_UNITS={'libra','sueldo','dinero','real','maravedi','ducado','peso','livre','sou','denier'}
# other spellings of one unit: the amount keeps the words it had, and the unit is one
UNIT_ALIAS={'maravedí':'maravedi','maravedís':'maravedi','maravedis':'maravedi','reales':'real','reales de vellón':'real','ducados':'ducado','escudos':'escudo','pesos':'peso','libras':'libra','sueldos':'sueldo','dineros':'dinero','doblas':'dobla','florín':'florin','real_de_a_ocho':'real de a ocho'}
def parse_amount(s,system,units,year=None):
    """'1444 libra 17 sueldo 6 dinero' -> (min,max,unit,uncertain). None where it cannot be computed safely. Raises ValueError if unreadable."""
    s=str(s).strip()
    if s=='none': return 0,0,None,0
    if s=='?': return None,None,None,0
    t=norm_amount(s); t=re.sub(r'('+_NUM+r')\|('+_NUM+r')',r'\1..\2?',t); L=[]; pos=0   # 105|150 real = two rival readings
    for m in _TOK.finditer(t):
        if m.start()!=pos: raise ValueError('unreadable amount: '+s)
        pos=m.end(); L.append(m.groups())
    if not L or pos!=len(t): raise ValueError('unreadable amount: '+s)
    parts=[]; unc=0
    for a,dots,b,mark,q,u in L:
        u=u.strip(); u=UNIT_ALIAS.get(u,u); unc|=bool(mark)
        if b and not dots: raise ValueError('unreadable amount: '+s)
        lo=float(a) if a else None; hi=float(b) if b else None if (dots or lo is None) else lo
        if b and hi<lo: raise ValueError('range reversed: '+s)
        parts.append((lo,hi,u))
    if any(p[0] is None for p in parts): return None,None,(parts[0][2] if len(parts)==1 else None),1
    if system in units:
        base,val=units[system]
        if all(p[2] in val for p in parts):
            if system=='CAS' and year and year<1497 and any(p[2] in('ducado','real') for p in parts): return None,None,None,1
            if system=='CAS' and year and year>=1620 and any(p[2]=='real' for p in parts): unc=1
            hi=None if any(p[1] is None for p in parts) else sum(p[1]*val[p[2]] for p in parts)
            return sum(p[0]*val[p[2]] for p in parts),hi,base,int(unc)
    if len(parts)>1: return None,None,None,1
    lo,hi,u=parts[0]
    if u in SYSTEM_UNITS and not system: return None,None,u,1   # a libra without its kingdom cannot be added to another
    return lo,hi,u,int(unc)
def norm_amount(s): return re.sub(r'\s+',' ',s).strip()

def parse_measure(s):
    """'300..400 household' '1500.. person' '..20 person' '300~ person' '310|400 person' '? person' -> (min,max,unit,uncertain)"""
    m=re.fullmatch(r'(?:(\d+(?:\.\d+)?)?(\.\.|\|)?(\d+(?:\.\d+)?)?([~?]*)|(\?)) ([a-z_]+)',str(s).strip())
    if not m: raise ValueError('unreadable figure: '+str(s))
    a,dots,b,mark,q,u=m.groups()
    if q or not a and not b: 
        if dots or mark and mark!='?': raise ValueError('unreadable figure: '+str(s))
        return None,None,u,1
    if b and not dots: raise ValueError('unreadable figure: '+str(s))
    lo=float(a) if a else None; hi=float(b) if b else None if dots else lo
    if dots=='|':
        if not(a and b): raise ValueError('two readings need two figures: '+str(s))
        lo,hi=min(lo,hi),max(lo,hi)
    if lo is not None and hi is not None and hi<lo: raise ValueError('range reversed: '+str(s))
    n=lambda x:int(x) if x is not None and x==int(x) else x
    return n(lo),n(hi),u,int(bool(mark) or dots=='|')
# --- identifiers: given once, written in the file, never computed again
IDS={'P':'persons','E':'events','C':'collectives'}; ID=re.compile(r'[PEC]-[0-9a-f]{12}'); ANY_ID=re.compile(r'[PECHFT]-[0-9a-f]{12}'); ARG_ID=re.compile(r'A[GT]-[0-9a-f]{12}')   # AG: an argument, AT: a text that carries arguments
def new_id(pre,taken,*parts):
    """An identifier nobody has. taken: every identifier ever given (the ledger and the files)."""
    n=0
    while True:
        i=hid(pre,*parts,*([n] if n else []))
        if i not in taken: return i
        n+=1
LOOSE_RULES=((r'ph\b',''),(r'ph','f'),(r'th','t'),(r'ss','s'),(r'll','l'),(r'nn|ny','n'),(r'rr','r'),(r'qu(?=[ei])','k'),(r'q','k'),(r'c(?=[ei])|z|ç','s'),(r'c(?!h)','k'),(r'x|g(?=[ei])|j','i'),(r'y','i'),(r'v|u(?=[aeio])','b'),(r'(?<!c)h',''),(r'ii','i'),(r'\b(de|del|la|las|los|el|y|i|dit|dicho)\b',''))   # pattern, what it becomes
@functools.lru_cache(maxsize=600000)
def _loose(s):
    """Key that puts common old spellings together. It finds, it does not prove."""
    s=norm(str(s or '').replace('ç','z').replace('Ç','Z'))
    for a,b in LOOSE_RULES: s=re.sub(a,b,s)
    return re.sub(r'\s+',' ',re.sub(r'(.)\1',r'\1',s)).strip()
def loose(s): return _loose(str(s or ''))
def sha(o): return hashlib.sha256((o if isinstance(o,str) else json.dumps(o,ensure_ascii=False,sort_keys=True)).encode()).hexdigest()[:16]
def files(folder): 
    import glob
    return sorted(glob.glob(BASE+folder+'/*.json'))
