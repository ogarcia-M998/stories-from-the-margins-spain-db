"""Do the words copied from a document say what the claim says? A program can only recognise it when the claim leaves a trace in the words: the
name applied, the number, the place, the trade, the relative. Where it recognises nothing the link says not_judged, which is not a fault of the
claim: it means that a reader still has to look. A reader's own link (key "links" in a batch) always prevails."""
import re
from lib import *; import vocabulary as V
KIN=dict(father_of='padre|hij[oa]s?|fij[oa]s?|parvul[oa]',mother_of='madre|hij[oa]s?|fij[oa]s?|parvul[oa]',spouse_of='mug[ei]r|muger|mujer|muxer|marido|espos[oa]|casad[oa]s?|viud[oa]|desposad[oa]s?|matrimonio|conyuge|consorte|velad[oa]s?|velo|case|caso|coniuge|uxor',partner_of='amancebad[oa]s?|manceb[oa]|amig[oa]|maritalmente|amiga|trato',betrothed_to='desposad[oa]s?|palabra|casarse|casar|dote|esposorios|prometid[oa]',sibling_of='herman[oa]s?|germ[aà]n[as]?|soror|frater',relative_of='ti[oa]s?|prim[oa]s?|sobrin[oa]s?|suegr[oa]s?|yern[oa]s?|nuer[as]*|cunad[oa]s?|abuel[oa]s?|niet[oa]s?|parient[ea]s?|famili[ao]|deud[oa]s?',godparent_of='padrin[oa]s?|madrin[ao]|compadres?|comadres?|ahijad[oa]',guardian_of='tutor[a]?|curador[a]?|menor(?:es)?',master_of='esclav[oa]s?|am[oa]|senor[a]?|duen[oa]|cativ[oa]|captiv[oa]|sclav[oa]|criad[oa]',employer_of='criad[oa]s?|am[oa]|servi[a-z]*|sirv[a-z]*|solda[a-z]*|jornal[a-z]*|aprendiz|oficial',teacher_of='maestr[oa]|ensen[a-z]*|aprend[a-z]*',business_partner_of='compan[a-z]*|soci[oa]s?',travels_with='compan[a-z]*|junt[oa]s?|con',lives_with='viv[a-z]*|casa|compan[a-z]*',birth='naci[a-z]*|nac[ei][a-z]*|bauti[a-z]*',baptism='bauti[a-z]*|bapti[a-z]*|batea[a-z]*|crism[a-z]*|catecum[a-z]*',marriage='casa[a-z]*|case|caso|despos[a-z]*|matrimoni[a-z]*|velo|velad[a-z]*',death='mur[a-z]*|muert[a-z]*|muer[a-z]*|fall?ec[a-z]*|fin[oó]|defunt[oa]|difunt[oa]|ahog[a-z]*|quem[a-z]*|ahorc[a-z]*|mat[oa][a-z]*|relaxad[a-z]*|relajad[a-z]*|obiit|mori[a-z]*|ajustici[a-z]*|garrot[a-z]*',burial='enterr[a-z]*|sepult[a-z]*|entierr[a-z]*|ceme[a-z]*')
# the same words in the Latin and Catalan of the registers. Left out because they would say too much: domini (every royal letter has "domini regis"), mare alone (the sea)
OLD_KIN=dict(father_of='pater|patris|patre|patrem|pare|fili(?:us|um|i|o|os|orum|a|am|e|abus|arum)|fill[as]?|filles',mother_of='mater|matris|matre|matrem|mare d[a-z]*|fili(?:us|um|i|o|os|orum|a|am|e|abus|arum)|fill[as]?|filles',spouse_of='uxor[a-z]*|mullers?|marit(?:us|um|i|o)?|vidu(?:a|am|e)|relicta|coniug[a-z]*|coniux',sibling_of='frat(?:er|ris|re|rem|res|ribus|rum)|soror[a-z]*|german(?:us|um|i|o|a|am|e)|germa|germans',relative_of='nepo(?:s|tis|te|tem|tes)|nebots?|neboda|avuncul[a-z]*|avus|sogr[ea]|gendre|gener|consanguine[a-z]*|cosin[as]?|oncle',godparent_of='compatr[a-z]*|commatr[a-z]*|padri|padrina',guardian_of='tutor(?:is|em|es|e)|curator[a-z]*',master_of='serv(?:us|um|i|o|a|am|e|os|orum)|ancill[a-z]*|sclaus?|esclaus?|catius?|captius?|captiv(?:us|um|i|o|a|am|e|os|orum)|mancipi[a-z]*',baptism='babti[a-z]*',death='quondam|mortu(?:us|um|i|o|a|am|e|os|orum)|morts?|mortes?|morta|combust[a-z]*|cremat[a-z]*')
KIN={k:v+('|'+OLD_KIN[k] if k in OLD_KIN else '') for k,v in KIN.items()}
ROLE=dict(accused='acusad|reo|proces|deten|captur|pres[oa]|delat|contra|causa|denunci|delito|sospech|prision|busca|penitenci|testific|querell',convicted='conden|penitenci|senten|azote|galera|destierr|reconcili|relax|relaj|pena|mand|abjur|quemad',judge='juez|inquisidor|alcalde|corregidor|oidor|mand|juzga|instruc|fall|provis',victim='muert|mat[oa]|herid|rob|viol|forz|golpe|azot|maltrat|engan|cautiv|pris',witness='testig|declar|dixo|dijo|depuso|jur',petitioner='suplic|pid|ped|solicit|memorial|instanc|preten',complainant='quer|quej|denunci|acus',defendant='contra|demand|pleit',claimant='pleit|demand|reclam',signatory='firm|nos el rey|otorg',protector='ampar|proteg|defend',enforcer='prend|execut|ejecut|alguacil|guardia',author='mat[oa]|hiri|rob|autor')
ONES='cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte'.split()
TENS={'veinte':20,'veynte':20,'treinta':30,'treynta':30,'cuarenta':40,'quarenta':40,'cincuenta':50,'cinquenta':50,'sesenta':60,'setenta':70,'ochenta':80,'noventa':90,'ciento':100,'cien':100,'doscientos':200,'docientos':200,'trescientos':300,'mil':1000}
OLD={'dos':'dos','quatro':'cuatro','cinquo':'cinco','seys':'seis','deziseis':'dieciseis','diez y seis':'dieciseis','diez y siete':'diecisiete','diez y ocho':'dieciocho','diez y nueve':'diecinueve','diezysiete':'diecisiete'}
def numbers(t):
    t=norm(t)
    for a,b in OLD.items(): t=re.sub(rf'\b{a}\b',b,t)
    t=re.sub(r'\b(veinti|veynti)(\w+)',r'veinte \2',t); S={int(x) for x in re.findall(r'\d+',t)}; w=t.split(); S|={int(a+b) for a,b in re.findall(r'\b(\d{1,3}) (\d{3})\b',t)}
    for i,x in enumerate(w):
        if x in ONES: S.add(ONES.index(x))
        if x in TENS:
            S.add(TENS[x]); r=[y for y in w[i+1:i+3] if y!='y'][:1]
            if r and r[0] in ONES and TENS[x]<200: S.add(TENS[x]+ONES.index(r[0]))
    for a,b in(('ventiun',21),('i',1),('ii',2),('iii',3),('iv',4),('iiii',4),('v',5),('vi',6),('vii',7),('viii',8),('ix',9),('x',10),('xx',20),('xxx',30),('l',50),('c',100),('cc',200)):
        if a in w: S.add(b)
    return S
STOP=set('de del la las los el y en que con por para su sus un una unos unas al a se no lo le o e es fue era como mas muy sin sobre entre anos ano dice dicen dijo dicho dicha segun ser esta este esto vecino vecina hombre mujer persona natural'.split())
def stems(t): return {loose(w).replace(' ','')[:5] for w in norm(t).split() if len(w)>3 and w not in STOP}-{''}
NAMES={}
def name_stems(g):   # the word of the name itself: gitano, esclavo, quincallero
    if g not in NAMES: x=V.GROUPS.get(g) or {}; NAMES[g]={y for y in stems(re.sub(r'\(.*?\)','',str(x.get('name_es')))) if len(y)>3}-{'perso','gente','oficio','llama','tenid'}
    return NAMES[g]
def names_whom(words,text,names):   # do the words name the person, or only the rest of the passage?
    N=set().union(set(),*(stems(x) for x in names if x))
    return None if not N else 'in_words' if N&stems(words or text) else 'in_passage' if N&stems(text) else 'not_named'
def said(q,h,label=lambda i:'',place=lambda i:''):
    """q: the words copied. h: the claim. -> True if the words carry a trace of what the claim says"""
    n=norm(q); s=stems(q); p=h['predicate']; v=str(h.get('value') or '')
    has=lambda rx:bool(re.search(rf'\b(?:{rx})\b',n))
    if h.get('stance')=='denies' and not has('no|ni|nunca|niega|nego|falso|tampoco|sin|jamas|negativ[oa]|non'): return False
    if p=='testimony': return True   # the words are the testimony
    if p in('group','called'):
        w=norm(re.sub(r'\[[^\]]*\]',' ',str(h.get('term') or '')))
        if w: return f' {w} ' in f' {n} ' or p=='group' and h.get('stance')!='compares' and bool(name_stems(h.get('value'))&s)
        return p=='group' and not has('como|parece|parecido') and bool(name_stems(h.get('value'))&s)
    own=[x for k in('offences','harms','penalties','outcomes') for x in h.get(k) or [] if isinstance(x,dict)]
    if own and any(x.get('words') and norm(x['words']) in n for x in own): return True
    if p=='takes_part_in': return any(re.search(rf'\b(?:{ROLE[r]})',n) for r in[h.get('value')] if r in ROLE)
    if p=='age': return bool({int(x) for x in re.findall(r'\d+',v)}&numbers(q)) or bool(stems(v)&s)
    if p in KIN:
        o=stems(label(h.get('object')) if h.get('object') else ''); y={int(x[:4]) for x in re.findall(r'\d{4}',str(h.get('date') or h.get('date_text') or ''))}
        if h.get('object') and has(KIN[p]) and (o&s or stems(label(h.get('subject')))&s): return True
        return not h.get('object') and has(KIN[p]) or p in('birth','death','baptism','burial') and has(KIN[p])
    for m in list(h.get('money') or [])+list(h.get('measures') or []):
        if isinstance(m,dict) and {int(float(x)) for x in re.findall(r'\d+(?:\.\d+)?',str(m.get('amount')))}&numbers(q): return True
    if h.get('object') and stems(label(h['object']))&s: return True
    w=stems(' '.join(str(h.get(k) or '') for k in('value','term','our_words')) if p not in V.PLACE_ATTRIBUTES else ' '.join(str(h.get(k) or '') for k in('value','place','place_text','place_words')))
    hit=w&s; return bool(hit) and (p in set(V.PLACE_ATTRIBUTES)|{'occupation','marital_status','language','sex','occurred_at'} or len(hit)>=2 or len(w)<4)
