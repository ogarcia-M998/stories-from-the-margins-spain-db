#!/usr/bin/env python3
"""python3 tests/run.py [part of a name, or 1/4 for the first of four parts, to run them side by side]   Tests the program on a small database of invented people, in a temporary folder. It never touches data/."""
import re,sys,os,json,copy,shutil,subprocess,sqlite3,tempfile,traceback
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
M=tempfile.mkdtemp(prefix='marginalia-test-'); B=M+'/db'
os.makedirs(M+'/t'); os.makedirs(B)
[shutil.copytree(f'{R}/{x}',f'{B}/{x}',ignore=shutil.ignore_patterns('__pycache__')) for x in('tools','schema')]
WORDS='Inés Prova dijo que venía huyendo de su amo y que no tenía casa'
W2='la dicha moça se llama Lucía Escondida y es natural de Inca'
open(M+'/t/r.md','w').write(f'# Report\n\nAHN, leg. 1, f. 1: «{WORDS}». Trade: «texedora».\n\nf. 9: «{W2}».\n\n«trató con ella por fuerza»\n\nAHN, Inquisición, leg. 1, exp. 2, f. 3: «vive como los de su nación»\n')
os.environ['PROJECT_ROOT']=M; sys.path[:0]=[B+'/tools',H]
from lib import hid; import validate as VA; from bad_batches import BAD,BASE,make; import bad_sense
def put(p,x): os.makedirs(os.path.dirname(f'{B}/{p}'),exist_ok=True); json.dump(x,open(f'{B}/{p}','w'),ensure_ascii=False)
def build(*a,ok=True):
    if not a and os.path.isdir(B+'/incoming') and os.listdir(B+'/incoming'): a=('--incorporate',)
    r=subprocess.run([sys.executable,B+'/tools/build.py',*a],capture_output=True,text=True)
    if ok and r.returncode: raise AssertionError("the build stopped: "+r.stdout[-250:]+r.stderr[-250:])
    return r
def q(s,*a): c=sqlite3.connect(f'{B}/generated/marginalia.sqlite'); L=c.execute(s,a).fetchall(); c.close(); return L
def dump(skip=('meta','decisions','sqlite_stat1')):
    c=sqlite3.connect(f'{B}/generated/marginalia.sqlite'); return {t:sorted(map(repr,c.execute(f'select * from "{t}"'))) for t, in c.execute("select name from sqlite_master where type='table'") if t not in skip}
def S(*x): return dict(zip(('shelfmark','type','date','method'),x+('image',)*(4-len(x))))
P=lambda name,sex='female',**k:dict(name=name,sex=sex,level='main',summary_es='x',**k)
def c(s,p,v=None,o=None,src='s1',**k): d=dict(dict(subject=s,predicate=p,source=src,page='f. 1',modality='recorded'),**k); d.update({n:x for n,x in(('value',v),('object',o)) if x is not None}); return d
def batch(n,**k): d=dict(schema=3,batch=n,study='several',created_on='2026-12-24',created_by='test',reports=['t/r.md']); d.update(k); put(f'incoming/{n}.json',d); return d
def again(f):   # a second version of batch one
    d=json.load(open(B+'/data/batches/one.json')); x=f(d); put('incoming/one.json',d); return x
def I(n,k,t='P'): return hid(t,n,k)
def dec(*L): put('data/decisions/tests.json',[dict(dict(decided_on='2026-12-24',author='test',reason='test'),**x) for x in L])
def reset():
    shutil.rmtree(B+'/data',ignore_errors=True); shutil.rmtree(B+'/generated',ignore_errors=True); shutil.rmtree(B+'/incoming',ignore_errors=True); os.makedirs(B+'/data/batches'); os.makedirs(B+'/generated'); shutil.copy(R+'/data/places.json',B+'/data/places.json')
    batch('one',sources=dict(s1=S('PRUEBA, Inquisición, leg. 1','case_file','1604'),s2=S('PRUEBA, Hospital, leg. 2','register','1604')),
     persons=dict(ines=P('Inés Prova'),mother=P('Isabel Prova'),boy=P('Tomás Prova','male'),judge=P('Pedro Juez','male')),
     events=dict(trial=dict(title_es='Proceso de Inés',date='1604',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',place='Toledo',place_role='decided')),
     claims=[c('ines','native_of','Granada',key='born'),c('ines','resides_in','Granada',date='1590'),c('ines','was_in','Jaén',journey='flight',sequence=1,presence='passed_through'),c('ines','was_in','Toledo',journey='flight',sequence=2,presence='arrived'),
      c('ines','takes_part_in','accused','trial',modality='charged',speaker='judge',offences=[dict(code='theft')]),c('mother','mother_of',o='ines'),c('ines','mother_of',o='boy'),c('ines','occupation','tejedora',term='texedora',key='trade'),
      c('ines','testimony','Huía',quote=WORDS,speaker='self'),c('ines','resides_in','Sevilla',date='1650',src='s2',key='late'),c('judge','was_in','Toledo',date='1604'),c('boy','was_in','Toledo',date='1604',src='s2')])
    batch('two',sources=dict(s1=S('PRUEBA, Parroquia, lib. 3','parish_entry','1601')),persons=dict(ana=P('Ana Prova'),m2=P('Isabel Prova'),child=P('Tomás Prova','male')),
     claims=[c('ana','occupation','partera',date='1601'),c('m2','mother_of',o='ana'),c('ana','mother_of',o='child')])
T=[]
def test(f): T.append(f); return f
@test
def mistakes_are_seen():
    E0,A0=VA.validate(make(lambda d:0)); assert not E0,E0; out=[]
    for n,f in BAD:
        E,A=VA.validate(make(f)); A=[x for x in A if x not in A0]
        if not E and not A: out.append(n)
    assert not out,('nobody notices: ',out)
@test
def words_of_another_document_are_not_accepted():
    open(M+'/t/two.md','w').write('# Two papers\n\n## AHN, leg. 44, exp. 5\n\nLlaman a Ana «buhonera».\n\n## AHN, leg. 61, exp. 8\n\nPedro, tendero.\n')
    def go(src): return VA.validate(dict(schema=3,batch='words-01',study='several',created_on='2026-12-24',created_by='t',reports=['t/two.md'],sources=dict(a=S('AHN, leg. 44, exp. 5','case_file','1700'),b=S('AHN, leg. 61, exp. 8','case_file','1700')),persons=dict(x=P('Ana Prova')),claims=[c('x','occupation','vendedora',term='buhonera',src=src)]))[0]
    assert not go('a'),go('a'); assert any('another document' in e for e in go('b')),go('b')
@test
def the_example_of_the_guide_is_valid():
    t=open(B+'/schema/EXTRACTION_GUIDE.md').read(); d=json.loads(t.split('```json')[1].split('```')[0]); d['reports']=['t/r.md']; E,A=VA.validate(d); assert not E and not A,(E,A)
@test
def a_key_twice_in_a_file_is_refused():
    from lib import read_json
    open(M+'/dup.json','w').write('{"a":1,"a":2}')
    try: read_json(M+'/dup.json')
    except ValueError: return
    raise AssertionError('accepted')
@test
def the_public_recipes_and_the_public_example_are_valid():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R); D={}   # in the public repository the kit is the repository itself
    for b in re.findall(r'```json\n(.*?)```',open(K+'/prompts/recipes.md').read(),re.S):
        for k,v in json.loads(b).items():
            if isinstance(v,dict): D.setdefault(k,{}).update(v)
            elif isinstance(v,list) and k!='reports': D.setdefault(k,[]).extend(v)
            else: D[k]=v
    for x in('example-area','example-recipes-01'): os.makedirs(M+'/'+x,exist_ok=True); shutil.copy(K+'/contributions/example-area/report.md',M+'/'+x+'/report.md')
    for d in(D,json.load(open(K+'/contributions/example-area/example-area.json'))): E,A=VA.validate(d); assert not E and not A,(E,A)
@test
def a_doubtful_place_keeps_its_coordinates():
    reset(); build(); again(lambda d:d['claims'].append(c('judge','was_in','Toledo',place_confidence=50))); build(); assert q("select place_id,place_confidence from claims where value='Toledo' and place_confidence=50")==[('L-toledo-toledo',50.0)]
@test
def a_page_number_says_what_it_counts_only_if_something_shows_it():
    sys.path.insert(0,B+'/tools'); import page_numbers as PG; g='https://www.boe.es/datos/pdfs/BOE//1908/311/A00532-00537.pdf'; one='https://www.boe.es/datos/pdfs/BOE//1874/182/A00005-00012.pdf'
    for p,u,want in(('4',g,('file','file_name',535,4)),('pp. 533-534',g,('printed','file_name',533,2)),('932 ó 935',g,('page',None,None,None)),('p. 12 del PDF',g,('file','words',None,12)),('p. 2 del PDF',g,('file','words',533,2)),('p. 7 of the issue',g,('issue','words',None,None)),
        ('7',one,('page',None,None,None)),('p. 1','https://www.boe.es/datos/pdfs/BOE//1863/201/A00001-00001.pdf',('printed','file_name',1,1)),('p. 171','https://dialnet.unirioja.es/descarga/articulo/2921613.pdf',('page',None,None,None)),('journal pp. 73-77',None,('printed','words',73,None)),
        ('img 131, f. 68',None,('image','words',None,None)),('fols. 36-37; article, pp. 24-26 of the PDF',None,('file','words',None,24)),('ff. 69v-71r',None,('leaf','words',None,None)),('ficha del catálogo',None,('entry','words',None,None)),('n.º 69',None,('other',None,None,None)),('fragmento 3',None,('other',None,None,None))): assert tuple(PG.of(p,u)[k] for k in('counts','how','printed','in_file'))==want,(p,PG.of(p,u))
    reset(); build(); assert q('select count(*) from claims c left join page_numbers n on n.source_id=c.source_id and n.page=c.page where c.page is not null and n.page is null')==[(0,)] and q('select count(*) from page_numbers')[0][0]
@test
def a_place_has_its_english_name_only_if_it_is_another():
    reset(); build(); E=json.load(open(B+'/schema/place-names-en.json')); Z=json.load(open(B+'/data/places.json'))['places']
    assert q("select name_en,country_en from places where name in('Burdeos','Sevilla','Teruel') order by name")==[('Bordeaux','France'),('Seville','Spain'),(None,'Spain')]
    assert not q('select id from places where name_en=name or province_en=province or region_en=region or country_en=country'); gone=set(E['places'])-{x['id'] for x in Z}; assert not gone,gone
    left={x['country'] for x in Z if x.get('country')}-set(E['areas']); assert not left,f'countries without an English name in place-names-en.json, also if it is the same: {left}'
    both=[x['id'] for x in Z if E['areas'].get(x['name'],x['name'])!=x['name'] and x['id'] not in E['places'] and not x.get('name_en')]; assert not both,f'their name has another in English when it is an area, and none as a place: {both}'
@test
def two_builds_are_identical():
    reset(); build(); build(); a=dump(()); build(); b=dump(()); assert a==b,[(t,[x for x in a[t] if x not in b[t]][:2],[x for x in b[t] if x not in a[t]][:2]) for t in a if a[t]!=b[t]]
@test
def a_bad_batch_changes_nothing():
    reset(); build(); a=dump(()); d=make(BAD[0][1]); d['batch']='bad'; put('incoming/bad.json',d); r=build('--incorporate',ok=False); assert r.returncode; assert a['claims']==dump(())['claims'] and os.path.exists(B+'/incoming/bad.json') and not os.path.exists(B+'/data/batches/bad.json')
@test
def an_interrupted_build_leaves_the_last_one():
    reset(); build(); a=dump(()); put('data/decisions/x.json',[dict(type='refute')]); assert build(ok=False).returncode and a==dump(())
@test
def identifiers_do_not_move():
    reset(); build(); a={r[0] for r in q('select id from claims')}; again(lambda d:(d['claims'].insert(0,c('judge','occupation','juez')),d['claims'][-1].update(note='x'))); build(); assert a<={r[0] for r in q('select id from claims')}
@test
def nothing_disappears_in_silence():
    reset(); build(); i=again(lambda d:d['claims'].pop())['id']; r=build(ok=False); assert 'loses' in r.stdout+r.stderr,r.stdout+r.stderr; assert q('select 1 from claims where id=?',i)
    dec(dict(id='w',type='withdraw',targets=[i])); build(); assert q('select 1 from withdrawn where id=?',i)
@test
def what_makes_no_sense_is_noticed():
    E0,A0=VA.validate(bad_sense.make(lambda d:0)); assert not E0,E0; out=[]
    for n,f in bad_sense.BAD:
        E,A=VA.validate(bad_sense.make(f))
        if not E and not [x for x in A if x not in A0]: out.append(n)
    assert not out,('nobody notices: ',out)
@test
def a_denied_charge_is_not_a_charge():
    reset(); build(); again(lambda d:d['claims'].append(c('mother','charged_with',offences=[dict(code='sorcery')],speaker='witness',stance='denies',modality='alleged'))); build(); assert not q("select 1 from cases where who_id=? and measure='offence'",I('one','mother'))
@test
def the_dead_and_the_absent_are_not_there():
    reset(); build(); again(lambda d:(d['events'].update(burnt=dict({k:v for k,v in d['events']['trial'].items() if k!='id'},title_es='Auto de fe',date='1660',place='Murcia',place_role='happened')),d['claims'].extend([c('ines','death',date='1655'),c('ines','takes_part_in','accused','burnt'),c('boy','takes_part_in','convicted','burnt',presence='not_there')]))); build()
    L=q("select who_id,was_there from stops where place_text='Murcia' and who_kind='person'"); assert L and not [x for x in L if x[1] in('stated','implied')],L
@test
def the_place_of_a_punishment_follows_its_sentence():
    reset(); build(); again(lambda d:d['claims'].append(c('ines','sentence','destierro',modality='ruled',speaker='judge',penalties=[dict(kind='banishment',state='ordered',our_words='destierro de Sevilla',places=['Sevilla'],place_sense='barred_from')]))); build(); i,m=I('one','ines'),I('one','mother'); h=q("select id from claims where predicate='sentence'")[0][0]
    n=lambda p:q("select count(*) from stops where who_id=? and place_text='Sevilla' and stands=1 and meaning in('sent_to','barred_from')",p)[0][0]; assert n(i)==1
    dec(dict(id='r',type='reassign',targets=[h],**{'from':i,'to':m})); build(); assert (n(i),n(m))==(0,1); dec(dict(id='r',type='change_status',targets=[h],status='overruled')); build(); assert (n(i),n(m))==(0,0)
@test
def a_replaced_event_keeps_its_charges():
    reset(); build(); e=q('select id from events')[0][0]; dec(dict(id='r',type='change_status',targets=[e],status='overruled')); build(); assert q("select standing from claims where predicate='takes_part_in'")==[(1,)] and q("select count(*) from cases where measure='offence'")==[(1,)]
@test
def two_answers_about_one_claim_stop_the_build():
    reset(); build(); i=q("select id from claims where predicate='native_of'")[0][0]; dec(dict(id='a',type='refute',targets=[i]),dict(id='b',type='change_status',targets=[i],status='current')); assert build(ok=False).returncode
@test
def words_that_do_not_say_it_are_not_support():
    reset(); build(); again(lambda d:d['claims'].append(c('mother','charged_with',modality='alleged',speaker='witness',offences=[dict(code='sorcery')],quote=WORDS))); build(); L=q("select relation from passage_links l join offences o on o.claim_id=l.claim_id where o.code='sorcery'"); assert L==[('not_judged',)],L
@test
def joining_and_undoing():
    A,C_=I('one','ines'),I('two','ana'); reset(); build(); a=dump(); J=dict(id='j',type='same_person',ids=[A,C_],probability=97); K=dict(J,ids=[C_,A])
    dec(J); build(); x=dump(); n=q('select count(*) from persons where id in(?,?)',A,C_)[0][0]; assert n==1; dec(K); build(); assert x==dump(),'the order of the identifiers changes the result'
    dec(J,dict(id='x',type='cancel',cancels='j')); build(); b=dump(); assert {t for t in a if a[t]!=b[t]}<={'ledger'},[t for t in a if a[t]!=b[t]]
@test
def a_joined_life_moves_nothing():
    A,C_=I('one','ines'),I('two','ana'); reset(); build(); a=dump(); L=dict(id='j',type='same_life',main=A,probability=80,reason='La misma compañera',members=[dict(person=C_,linked_to=A,link_probability=85,probability=80,arguments=['+ la misma compañera','- dos años'])])
    dec(L); build(); assert q('select count(*) from persons where id in(?,?)',A,C_)==[(2,)] and len(set(q('select life_id from persons where id in(?,?)',A,C_)))==1 and q('select count(*) from lives')==[(1,)]
    assert q('select count(*) from life_stops')==q('select count(*) from stops where who_id in(?,?)',A,C_) and not q('select 1 from life_route_steps where rests_on_join<>(from_person_id<>to_person_id)')
    x=dump(); assert all(a[t]==x[t] for t in('claims','stops','route_steps') if t in a),'the life moved something'
    dec(dict(L,probability=75)); assert build(ok=False).returncode; dec(dict(L,members=[dict(L['members'][0],arguments=['+ solo a favor'])])); assert build(ok=False).returncode
    dec(L,dict(id='n',type='not_same',ids=[A,C_],reason='dos personas')); assert build(ok=False).returncode
    dec(L,dict(id='x',type='cancel',cancels='j')); build(); b=dump(); assert {t for t in a if a[t]!=b[t]}<={'ledger'},[t for t in a if a[t]!=b[t]]
@test
def the_words_tell_whether_they_name_the_person():
    import support as SU
    f=lambda w,t='Inés Prova, esclava, dijo que venía huyendo de su amo':SU.names_whom(w,t,['Inés Prova'])
    assert [f('Inés Prova'),f('venía huyendo de su amo'),f('huyendo','venía huyendo')]==['in_words','in_passage','not_named']
    reset(); build(); L=q("select l.claim_id,l.passage_id,l.decided_by from passage_links l join claims c on c.id=l.claim_id where c.predicate='testimony' and l.relation='supports'"); assert L and L[0][2]=='rule',L
    batch('weak',links=[dict(claim=L[0][0],passage=L[0][1],relation='not_judged',reason='the words do not say it')]); build('--incorporate')
    assert q('select relation,decided_by from passage_links where claim_id=? and passage_id=?',*L[0][:2])==[('not_judged','reader')],'a reader prevails over the rule'
    batch('read',links=[dict(claim=L[0][0],passage=L[0][1],relation='supports',reason='read beside the page')]); build('--incorporate')
    assert q('select relation,decided_by from passage_links where claim_id=? and passage_id=?',*L[0][:2]).count(('supports','reader'))==1 and not q("select 1 from passage_links where relation='not_judged' and claim_id=? and passage_id=?",*L[0][:2]),'a link that nobody had judged gives way to a reader who judged it'
@test
def every_idea_has_one_family():
    import importlib; VO=importlib.import_module('vocabulary'); s=open(R+'/tools/vocabulary.py',encoding='utf-8').read()
    for v,F in VO.FAMILY.items():
        assert set(F)==set(VO.VOCAB[v]),(v,set(F)^set(VO.VOCAB[v])); assert set(F.values())==set(VO.VOCAB[v+'_family']),v
    t=s[s.index('FAMILY=dict('):]; t=t[:t.index('\n_M=')]; import re; L=re.findall(r"='([^']*)'",t); assert len(' '.join(L).split())==len(VO.FAMILY['idea']),'an idea in two families'
@test
def a_gap_says_why_and_leaves_when_words_come():
    f=B+'/data/support-gaps.tsv'; go=lambda **k:open(f,'w').write('claim\tcode\treport\n'+''.join(f'{i}\t{c_}\t\n' for i,c_ in k.items() if i))
    reset(); build(); q1=lambda s:q(s)[0][0]; yes=q1("select claim_id from passage_links where relation='supports' and claim_id is not null"); no=q1("select id from claims where standing=1 and made_by='reader' and evidence='no_transcription_yet'")
    go(**{yes:'words_fall_short',no:'own_deduction'}); build(); assert q('select claim_id,code,decided_by from support_gaps')==[(no,'not_checked','rule')],'words take the row away, and a deduction must be marked as inferred'
    go(**{yes:'page_says_otherwise',no:'no_copy'}); build(); assert sorted(q('select claim_id,code,decided_by from support_gaps'))==sorted([(yes,'page_says_otherwise','reader'),(no,'no_copy','rule')])
    dec(dict(id='g',type='refute',targets=[no])); build(); assert q('select claim_id from support_gaps')==[(yes,)],'only what stands'
    go(**{no:'no_idea'}); assert build(ok=False).returncode; go(**{'H-000000000000':'no_copy'}); assert build(ok=False).returncode
@test
def a_name_stands_beside_the_persons_own_words():
    reset(); build()
    again(lambda d:d['claims'].extend([c('ines','group','COM.GITANO',key='n1',speaker='judge',stance='affirms',term_unconfirmed='gitana'),c('ines','group','COM.GITANO',key='n2',speaker='scholar',stance='affirms',term_unconfirmed='gitana'),c('ines','called','la fugada',key='n3',speaker='judge',term_unconfirmed='la fugada',src='s2')])); build()
    V="select group_code,given_by,own_predicate,own_is_a_name from v_name_beside_own_words"
    assert q(V)==[('COM.GITANO','judge','testimony',0)],q(V)   # not a scholar's name, and not words from another document
    again(lambda d:d['claims'].append(c('ines','group','COM.GITANO',key='n4',speaker='self',stance='denies',term_unconfirmed='gitana'))); build()
    assert sorted(q(V+" where own_stance='denies' or own_predicate='testimony'"))==[('COM.GITANO','judge','group',1),('COM.GITANO','judge','testimony',0)],q(V)
@test
def an_argument_is_somebodys_and_labels_nobody():
    reset(); build(); a=dump(); s=q("select id from sources where shelfmark like '%Inquisición%'")[0][0]
    one=dict(schema=1,batch='why',created_by='t',created_on='2026-12-24',reports=[],texts=[dict(key='t1',source=s,images=[1],speaker='Inés Prova',speaker_persons=[I('one','ines')],composed_by='party',reaches_us='retold',kind='claim',date='1604',discourse='legal',discourse_sure=3,discourse_why_es='en un pleito'),dict(key='t2',source=s,images=[1],speaker='el juez',composed_by='authority',reaches_us='copied',kind='ruling',reasons='none_given',answers=['t1'])],
     arguments=[dict(key='a1',text='t1',source=s,image=1,words='que no tenía casa',gist_es='No tenía casa.',kind='harm',side='for',act='states',even_if=False,sure=3,found_by=2),dict(key='a2',text='t2',source=s,image=1,words='venía huyendo de su amo',gist_es='Huía.',kind='status',side='against',act='states',even_if=False,sure=2,found_by=1)],
     links=[{'from':'a2','to':'a1','kind':'answers','basis':'inferred','found_by':1}],readings=[dict(key='r1',on=['a1'],level='words_show',does_es='x',against_es='y',would_disprove_es='z',reader='t',date='2026-12-24',state='proposal')])
    put('data/arguments/why.json',one); build(); b=dump(); assert q('select count(*) from arguments')==[(2,)] and q('select b.words from argument_links l join arguments b on b.id=l.to_id')==[('que no tenía casa',)] and sorted(q('select discourse,discourse_sure from argument_texts'),key=str)==[('legal',3),(None,None)]
    assert {t for t in a if a[t]!=b[t]}<={'argument_texts','arguments','argument_links','argument_readings','ledger'},[t for t in a if a[t]!=b[t]]
    def bad(f): x=copy.deepcopy(one); f(x); put('data/arguments/why.json',x); assert build(ok=False).returncode,'accepted'
    bad(lambda x:x['arguments'][0].update(words='palabras que nadie dijo')); bad(lambda x:x['links'][0].update(to='a9')); bad(lambda x:x['readings'][0].update(state='accepted')); bad(lambda x:x['arguments'].pop()); bad(lambda x:x['arguments'][0].update(side='maybe')); bad(lambda x:x['texts'][0].update(discourse='gossip'))
@test
def refuting_keeps_and_silences():
    reset(); build(); i=q("select id from claims where predicate='native_of'")[0][0]; dec(dict(id='r',type='refute',targets=[i])); build(); assert q('select status,reason from claims where id=?',i)[0][0]=='refuted' and q('select stands from v_stops where claim_id=?',i)==[(0,)] and not q('select 1 from v_route_steps where ? in(from_claim_id,to_claim_id)',i)
@test
def an_event_refuted_takes_its_charge():
    reset(); build(); e=q('select id from events')[0][0]; dec(dict(id='r',type='refute',targets=[e])); build(); assert q('select status from events where id=?',e)[0][0]=='refuted'
def passages(): return q('select id,text from passages')
@test
def words_are_kept_as_copied():
    reset(); build(); assert passages()[0][1]==WORDS; f=[x for x in os.listdir(B+'/data/passages') if x.startswith('harvest')][0]; x=json.load(open(f'{B}/data/passages/{f}')); L=x if isinstance(x,list) else x['passages']
    keep=json.dumps(x)
    L[0]['text']=L[0]['text'].replace('amo','ama'); put('data/passages/'+f,x); assert build(ok=False).returncode,'changed words were accepted'
    x=json.loads(keep); L=x if isinstance(x,list) else x['passages']; L.pop(0); put('data/passages/'+f,x); r=build(ok=False); assert r.returncode or passages()[0][1]==WORDS,'a passage vanished'
@test
def a_passage_written_out_enters_or_stops_the_build():
    r=B+'/t/r.md' if os.path.isfile(B+'/t/r.md') else M+'/t/r.md'; keep=open(r).read(); own=dict(source='s2',page='f. 9',words_by='document',read_from='image')
    try:
        open(r,'w').write(keep+'\n\n## Transcripción\n\nImagen 1. De la prueba, vezina;\nde Xaén que se fue [?] por su pie: e no bolvió.\n')
        for text,ok in (('De la prueba vezina de Xaén [roto] que se fue por su pie, e no bolvió',True),('De la prueba, vezina de Xaén, que huyó a caballo',False)):
            reset(); build(); again(lambda d:d.update(passages=[dict(own,key='p',text=text)])); x=build(ok=False)
            got=[t for _,t in passages() if 'vezina' in t]; assert (not x.returncode and got==[text]) if ok else (x.returncode and 'cannot enter' in x.stdout+x.stderr or not got and x.returncode),(text,got,x.stdout[-300:])
    finally: open(r,'w').write(keep)
@test
def one_reason_given_as_a_word_is_kept_as_a_list():
    reset(); build(); again(lambda d:d['claims'].append(c('ines','group','COM.GITANO',term_unconfirmed='gitana',stance='affirms',speaker='researcher',modality='deduced',grounds='descent'))); build(); assert q("select grounds from claims where predicate='group'")==[('["descent"]',)]
@test
def a_literary_work_is_nobody_real():
    reset(); build(); A_=dump(); p=I('one','ines'); w=lambda **k:dict(dict(title='t',place='x'),**k)
    j=dict(batch='novel',works=[dict(key='w',title='Novela',author='A',form='tale',language='es',truth='fiction',discourse='literary',read='whole',read_note_es='x',groups=[],summary_es='x',summary_en='x')],
     editions=[dict(key='e',work='w',title='t',place='Madrid',printer='x',year='1613',edition_kind='first',url='https://a/b',page_images_es='x',opened_on='2026-12-26',read_from='image',reuse='free')],
     passages=[dict(key='p',edition='e',page='1',image=1,text='Dijo que era gitana',read_from='image')],
     characters=[dict(key='c',work='w',name='Inés',kind='real_person_in_fiction',sex='female',summary_es='x',summary_en='x',pages='1',real_person=p,real_person_basis_es='x')],
     episodes=[dict(key='s',work='w',order=1,title_es='x',title_en='x',what_es='x',what_en='x',place='Madrid',place_kind='real',place_role='set_there',pages='1',by=['c'])],
     portrayals=[dict(key='q',work='w',passage='p',words='era gitana',voice_in_work='narrator',about=['c'],groups=['COM.GITANO'],name_use='claimed',gist_es='x',gist_en='x',sure=3,found_by=1,attributes=[dict(what_es='x',what_en='x',words='era',stance='denied',of_whom='not_all')],bases=[dict(basis='blood',words='era',told='stated',use='rejected',sure=3)])],
     corrections=[dict(table='portrayals',record='q',field='name_use',before='denied',after='claimed',reason_es='x',on='2026-12-26')])
    put('data/works/novel.json',j); build(); Z=dump(); five={'works','work_editions','characters','episodes','portrayals'}; more={'sources','passages','passage_locations'}
    assert {t for t in A_ if A_[t]!=Z[t]}<=five|more|{'ledger','corrections'} and all(len(Z[t])==1 for t in five) and all(len(Z[t])==len(A_[t])+1 for t in more),[t for t in A_ if A_[t]!=Z[t]]; assert q('select real_person_id from characters')==[(p,)]; assert q('select about,before,after from corrections where batch="novel"')==[(q('select id from portrayals')[0][0],'denied','claimed')]; assert q('select level,denied from v_denials where level="literature" order by 2')==[('literature','ground'),('literature','trait')]
    assert q("select type,role,role_from,date from sources where url='https://a/b'")==[('tale','literature','rule','1613')] and q('select page,image,text from work_passages')==[('1',1,'Dijo que era gitana')]
    j['editions'][0]['role']='of_the_time'; put('data/works/novel.json',j); build(); assert q("select role,role_from from sources where url='https://a/b'")==[('of_the_time','reader')]; del j['editions'][0]['role']   # a reader can say what the book is to us
    batch('gang',sources=dict(s1=S('PRUEBA, Cofradía 9','case_file','1610')),collectives=dict(g=dict(description_es='Cuadrilla de la Prueba',type='gang',source='s1')),claims=[c('g','group','COM.GITANO',speaker='prosecutor',stance='affirms',modality='alleged')]); g=I('gang','g','C')
    j['characters'][0]['real_person']=g; put('data/works/novel.json',j); build(); assert q('select real_actor_id,real_person_id from characters')==[(g,None)]   # a character that is a group may be a real collective
    j['characters'][0]['real_person']=I('one','trial','E'); put('data/works/novel.json',j); assert build(ok=False).returncode
    j['characters'][0]['real_person']='P-000000000000'; put('data/works/novel.json',j); assert build(ok=False).returncode
@test
def a_book_is_one_document_and_fiction_is_no_proof():
    W=lambda k,truth='fiction',**x:dict(dict(key=k,title=k,author='A',form='play',language='es',truth=truth,discourse='literary',read='whole',read_note_es='x',groups=[],summary_es='x',summary_en='x'),**x)
    D=lambda k,w,u='https://archive.org/details/tomo1',**x:dict(dict(key=k,work=w,title='Obras reunidas de un autor, tomo I: «'+w+'»',place='Madrid',printer='x',year='1908',edition_kind='collected',url=u,page_images_es='x',opened_on='2026-12-26',read_from='image',reuse='free'),**x)
    j=dict(batch='plays',works=[W('Uno'),W('Dos')],editions=[D('a','Uno'),D('b','Dos',u='https://archive.org/details/tomo1/page/9/mode/1up'),D('c','Dos',u='https://archive.org/details/otro',reuse='link_only')],
     passages=[dict(key=k,edition=e,page=str(n),image=n,text=t,read_from='image') for n,(k,e,t) in enumerate((('p','a','Una gitana que hurta'),('q','b','Otra que baila'),('r','c','Otra que canta')))])
    reset(); build(); A_=dump(); put('data/works/plays.json',j); build(); assert len(q('select 1 from sources'))==len(A_['sources'])+2 and q('select count(distinct source_id),count(*) from work_editions')==[(2,3)]
    assert q("select title from sources where url like '%tomo1'")==[('Obras reunidas de un autor, tomo I',)]; assert q("select count(*) from v_passages_apart where work_id is not null")==[(2,)]
    assert [r[:2] for r in q('select image,page from work_passages order by position')]==[(0,'0'),(1,'1'),(2,'2')]
    r,_=export(); assert not r.returncode,r.stderr[-400:]
    # no statement about anybody real on the words of an invented work, and with a reason on those of one that is not
    wp=q("select id from passages where text='Una gitana que hurta'")[0][0]; hc=q("select id from claims where made_by='reader' and subject=? order by id",I('one','ines'))[0][0]
    def linked(truth):
        j['works'][0]['truth']=truth; put('data/works/plays.json',j)
        put('incoming/join.json',dict(schema=3,batch='join',study='several',created_on='2026-12-24',created_by='t',reports=['t/r.md'],sources={},links=[dict(passage=wp,claim=hc,relation='supports',words='gitana',reason='x')])); return build('--incorporate',ok=False)
    r=linked('fiction'); assert r.returncode and 'presents itself as invented' in r.stdout+r.stderr,(r.stdout+r.stderr)[:900]
    r=linked('mixed'); assert not r.returncode,(r.stdout+r.stderr)[:900]; build(); assert q('select claim_id,decided_by from passage_links where passage_id=?',wp)==[(hc,'reader')]
@test
def a_book_of_fiction_is_a_source_only_for_what_stands_outside_it():
    reset(); build(); f,u,t=q('select s.id,s.url,p.text from sources s join passages p on p.source_id=s.id limit 1')[0]; batch=json.load(open(B+'/data/batches/one.json',encoding='utf-8')); k=next(k for k,o in batch['sources'].items() if o['id']==f)
    def carries(truth,text,url='https://a/fic'):
        again(lambda d:d['sources'][k].update(url=url)); put('data/works/n.json',dict(batch='n',works=[dict(key='w',title='N',author='A',form='novel',language='es',truth=truth,discourse='literary',read='whole',read_note_es='x',groups=[],summary_es='x',summary_en='x')],editions=[dict(key='e',work='w',title='t',place='x',printer='x',year='1613',edition_kind='first',url=url,page_images_es='x',opened_on='2026-12-26',read_from='image',reuse='free')],passages=[dict(key='p',edition='e',page='1',image=1,text=text,read_from='image')])); return build(ok=False)
    r=carries('mixed','Otra cosa'); assert not r.returncode,(r.stdout+r.stderr)[-500:]; assert q('select id,role from sources where url=?','https://a/fic')==[(f,'literature')] and q('select source_id from work_editions')==[(f,)]
    r=carries('fiction',t); assert r.returncode and 'they are the words of an invented work' in r.stdout+r.stderr,(r.stdout+r.stderr)[-500:]
@test
def what_a_document_is_to_us():
    import works as WO
    R=lambda t,said=None,d=(),**x:WO.role(dict(type=t,**x),said,d)
    assert R('case_file')==('of_the_time','rule') and R('article')==('study','rule') and R('book')==(None,None) and R('book','study')==('study','reader') and R('book',None,['literary'])==('literature','rule')
    assert R('catalogue',shelfmark='AHN, Consejos, 35079, Exp. 3')[0]=='of_the_time' and R('catalogue',title='Catálogo de las causas')[0]=='finding_aid' and R('press',date_to='1844-12-31')[0]=='of_the_time' and R('press',date_to='2015-12-31')[0] is None
    reset(); build(); again(lambda d:next(iter(d['sources'].values())).update(role='study')); build(); assert ('study','reader') in q('select role,role_from from sources')
@test
def who_says_what_is_no_claim():
    reset(); build(); a=dump(); src,pas=q("select source_id,id from passages where text=?",WORDS)[0]; p=I('one','ines'); nine={'saying_texts','sayings','saying_roles','statements','stances','stance_records','stance_markers','idea_words','trait_ideas','interpretations','unknowns','question_replies','voices','voice_sides','voice_people','profiles','judgements','phrase_groups'}
    s=lambda k,**x:dict(dict(key=k,subject='Inés',subject_ids=[p],kind='acts',holds='once'),**x)
    j=dict(schema=1,batch='who',created_by='t',created_on='2026-12-27',reports=['t/r.md'],texts=[dict(key='t1',passages=[pas],readers=2,read_on='2026-12-27',
     sayings=[dict(key='y1',inside=None,force='tells',voice='nobody',roles=[dict(role='writer',who='the clerk')]),dict(key='y2',inside='y1',words='que venía huyendo',force='tells',obtained='confession',roles=[dict(role='speaker',who='Inés Prova',id=p)])],
     statements=[s('s1',relation='flees from',object='a master'),s('s2',relation='has',object='a house',kind='tied',holds='not_said',ideas=[dict(idea='unprotected',word='no tenía casa',against=False)]),s('s3',relation='said',object_statement='s1'),{'key':'s4','kind':'link','relation':'reason_for','from':'s2','from_denied':True,'to':'s1'}],
     stances=[dict(key='c1',saying='y2',statement='s1',stance='affirms',words='venía huyendo de su amo',claim=q("select id from claims where predicate='testimony'")[0][0]),dict(key='c2',saying='y2',statement='s2',stance='denies',words='no tenía casa'),dict(key='c3',saying='y1',statement='s3',stance='affirms',words='dijo que venía huyendo'),dict(key='c4',saying='y2',statement='s4',stance='affirms',words='y que no tenía casa')],
     markers=[dict(words='dijo',effect='hearsay',reach=[dict(stance='c1',sure='stated'),dict(stance='c2',sure='open')])],
     interpretations=[dict(key='i1',about='c1',says_en='x',why_en='y',sure=2,rule_en='the law on runaways',response='refuses',words='venía huyendo')],unknowns=[dict(about='s1',what_en='who the master is',mark='not_stated')])])
    put('data/sayings/who.json',j); build(); b=dump(); assert {t for t in a if a[t]!=b[t]}<=nine|{'ledger'},[t for t in a if a[t]!=b[t]]
    assert q('select stance,does_or_is,told_by,markers from v_stances where words=?','no tenía casa')==[('denies','is','the clerk','hearsay: dijo (?)')] and q('select ibanez from v_answers_to_rules')==[('perversa',)] and q('select idea,word,stance from v_idea_words')==[('unprotected','no tenía casa','denies')]
    assert q('select made_from,level,idea,stance,told_by from v_words_said')==[('text','documents','unprotected','denies','the clerk')]
    # an idea that is the contrary of the statement: whoever denies the statement affirms the idea. From AGAINST_FROM a file has to say it
    x=copy.deepcopy(j); i_=x['texts'][0]['statements'][1]['ideas'][0]; i_.pop('against'); put('data/sayings/who.json',dict(x,created_on='2026-12-30')); r=build(ok=False); assert r.returncode and '"against"' in r.stdout+r.stderr
    i_['against']='yes'; put('data/sayings/who.json',x); assert build(ok=False).returncode
    i_['against']=True; put('data/sayings/who.json',dict(x,created_on='2026-12-30')); build(); assert q('select stance,against from v_words_said')==[('affirms',1)] and q('select stance,against from v_idea_words')==[('denies',1)]
    put('data/sayings/who.json',j); build()
    assert q('select o.id=s.object_statement_id from statements s join statements o on o.id=s.object_statement_id')==[(1,)]
    def bad(f): x=copy.deepcopy(j); f(x['texts'][0]); put('data/sayings/who.json',x); assert build(ok=False).returncode,'accepted'
    bad(lambda t:t['stances'][0].update(words='palabras que nadie dijo')); bad(lambda t:t['sayings'][1].update(inside=None)); bad(lambda t:t['stances'][3].update(statement='s9')); bad(lambda t:t['stances'].pop()); bad(lambda t:t['interpretations'][0].pop('rule_en')); bad(lambda t:t['interpretations'][0].update(state='accepted'))
    bad(lambda t:t['statements'][0].update(norm='must_not')); bad(lambda t:t['statements'][0].update(subject_ids=['P-000000000000'])); bad(lambda t:t.update(passages=['T-000000000000'])); bad(lambda t:t['statements'].append(dict(t['statements'][0],key='s5'))); bad(lambda t:t['statements'][2].update(object_statement='s3')); bad(lambda t:t['stances'][0].update(claim='H-000000000000'))
    x=copy.deepcopy(j); y=copy.deepcopy(j['texts'][0]); y['key']='t2'; x['texts'].append(y); put('data/sayings/who.json',x); build(); assert q('select count(*),count(distinct statement_id) from stances')==[(8,4)],'equal parts make one statement'; assert q('select count(*) from statements')==[(4,)] and len(q('select * from v_statement_voices'))==8
    r,_=export(); assert not r.returncode,r.stderr[-400:]; d=sqlite3.connect(M+'/pub/marginalia-public.sqlite'); assert d.execute('select count(*) from v_stances').fetchone()==(8,)
    z=copy.deepcopy(x); t=z['texts'][0]; t['sayings'].insert(1,dict(key='q1',inside='y1',words='casa',force='asks',roles=[dict(role='speaker',who='the judge')])); t['sayings'][2]['answers']='q1'; t['stances'].append(dict(key='c5',saying='q1',statement='s2',stance='questions',words='casa')); put('data/sayings/who.json',z); build(); assert q("select stance,asker,brought_by_asker from v_questions_answers where stance='denies'")==[('denies','the judge',1)] and q('select sum(brought_by_asker),count(*) from v_questions_answers')==[(1,3)]
    # the same thing kept twice, and an event with more than one account
    e=I('one','trial','E'); [t['stances'][0].update(tells=[e]) for t in z['texts']]; put('data/sayings/who.json',z); build(); assert q('select texts,count(*) from v_tellings where event_id=?',e)==[(2,2)] and not q('select 1 from v_kept_twice where stances>0'); r,_=export(); assert not r.returncode,r.stderr[-400:]
    sys.path.insert(0,B+'/tools'); import sayings as SY; K=lambda w,tr=[]:{pas:[('PO-1',w,tr)]}; one=lambda K,f=lambda t:0:(lambda y:(f(y['texts'][0]),SY.rows_of(y,lambda i:None if i[-3:]=='000' else i,{pas:(src,WORDS)},{},lambda i:i,K))[1])(copy.deepcopy(j)); tie=lambda t:t['stances'][1].update(same_as=['PO-1'])
    assert SY.kept({pas:(src,WORDS)},{},[dict(id='AG-1',source_id=src,words='no ten(í)a, casa')],[])=={pas:[('AG-1','no ten(í)a, casa',[])]},'commas and brackets do not part two records'
    assert len(one(K('no tenía casa'))[2])==1 and not one(K('no tenía casa',[('no tenía casa','denied')]),tie)[2] and one(K('no tenía casa'),tie)[0]['stance_records'][0]['record_id']=='PO-1'
    assert one(K('venía huyendo'),tie)[1] and one(K('venía huyendo de su amo y que no tenía casa',[('venía huyendo','affirmed')]),tie)[2] and not one(K('no tenía casa'),lambda t:t.update(left_apart=[dict(id='PO-1',why_en='x')]))[2]
    # an idea given to a trait that another table keeps
    tr=dict(record='AG-1',words='no viven limpios',idea='honest',against=True); f=lambda known,**x:SY.rows_of(dict(schema=1,batch='who',created_by='t',created_on='2026-12-27',reports=['t/r.md'],trait_ideas=[dict(tr,**x)]),lambda i:i,{},{},lambda i:i,{'traits':known})
    g=lambda ideas,**c: SY.lost_traits(dict(trait_ideas=[dict(tr,idea=i) for i in ideas],corrections=[dict(dict(table='trait',id='AG-1',words='no viven limpios',field='idea',before='honest',after='dirty'),**c)])); assert not g(['dirty']) and g(['honest']) and g([]) and g(['dirty','honest']) and not g([],after=None) and g(['honest'],after=None) and g(['dirty'],words=None)
    k={('AG-1',SY.letters('no viven, limpios'))}; assert not f(k)[1] and f(k)[0]['trait_ideas'][0]['against']==1 and f(set())[1] and f(k,idea='nothing')[1] and f(k,against='yes')[1] and SY.traits([dict(claim_id=None,event_id=None,argument_id='AG-1',words='no viven limpios')],[dict(id='PO-1',attributes=[dict(words='x')])])=={('AG-1','novivenlimpios'),('PO-1','x')}
    # what the program refuses, looked at one by one: once published, a file that lacks a text would stop the build whatever else it says
    assert not one({})[1]
    for f in(lambda t:t['stances'][0].update(tells=['E-000000000000']),lambda t:t['stances'][0].update(tells=['P-1']),lambda t:t['stances'][0].update(same_as=['AG-000000000000']),lambda t:t.update(left_apart=[dict(id='PO-000000000000',why_en='x')]),lambda t:t['sayings'][1].update(answers='y1'),lambda t:t['sayings'][1].update(answers='y9'),
        lambda t:t['statements'][3].update(relation='condition_for')):   # the last: an "if" whose condition has no conditional stance
        assert len(one({},f)[1])==1,one({},f)[1]
    # how a question was met: also a silence, which has a question and no answer. And in what way a rule is accepted, one or more
    m=copy.deepcopy(z); t=m['texts'][0]; t['replies']=[dict(question='q1',answer='y2',met='answered',told_by='reader'),dict(question='q2',met='silent',told_by='text',words='no tenía casa'),dict(asked_en='whose house',asked='Inés',asked_id=p,met='wont_say',told_by='text',words='casa')]; t['sayings'].insert(2,dict(key='q2',inside='y1',words='casa',force='asks',roles=[dict(role='speaker',who='the judge')]))
    m['texts'][0]['interpretations'][0].update(response='accepts',how=['asks_mercy','outside_it']); m['texts'][1]['interpretations'][0].update(response='honours_not_applied'); put('data/sayings/who.json',m); build()
    assert q("select asker,answer_id is null,met,told_by,met_words from v_questions_met order by met")==[('the judge',0,'answered','reader',None),('the judge',1,'silent','text','no tenía casa'),(None,1,'wont_say','text','casa')] and q('select asked,asked_en from v_questions_met where question_id is null')==[('Inés','whose house')] and q("select distinct met from v_questions_answers where met is not null")==[('answered',)]
    assert q('select response,ibanez,accepts_how from v_answers_to_rules order by 1')==[('accepts','conversa','["asks_mercy", "outside_it"]'),('honours_not_applied',None,None)],q('select response,ibanez,accepts_how from v_answers_to_rules order by 1')
    r,_=export(); assert not r.returncode,r.stderr[-400:]; assert sqlite3.connect(M+'/pub/marginalia-public.sqlite').execute('select count(*) from v_questions_met').fetchone()==(3,)
    j=m; assert not one({})[1],one({})[1]
    for f in(lambda t:t['replies'][0].update(met='silent'),lambda t:t['replies'][0].pop('answer'),lambda t:t['replies'][0].update(told_by='text'),lambda t:t['replies'][0].update(answer='y1'),lambda t:t['replies'][1].update(question='y1'),lambda t:t['replies'][1].update(words='nunca dicho'),lambda t:t['replies'][1].update(met='asks_back'),lambda t:t['replies'].append(dict(t['replies'][1])),lambda t:t['replies'].append(dict(question='q1',met='silent',told_by='text',words='casa')),
        lambda t:t['replies'][2].pop('asked_en'),lambda t:t['replies'][2].pop('asked'),lambda t:t['replies'][2].update(told_by='reader'),lambda t:t['replies'][2].update(answer='y2'),lambda t:t['replies'][2].update(asked_id='P-000000000000'),lambda t:t['replies'][0].update(asked='Inés'),
        lambda t:t['interpretations'][0].update(response='refuses'),lambda t:t['interpretations'][0].update(how='asks_mercy'),lambda t:t['interpretations'][0].update(how=['begs'])):
        assert len(one({},f)[1])==1,one({},f)[1]
    # the name of a voice in both languages, and where it stands. A speaker whom no table knows stops the build
    v=dict(source=src,speaker='the clerk',name_es='El escribano',name_en='The clerk',stands='other',year=1583); who=q('select distinct speaker from v_words_said'); assert who and not q('select 1 from v_words_said where voice_en is not null')
    v['speaker']=who[0][0]; put('data/sayings/voices.json',dict(schema=1,batch='voices',created_by='t',created_on='2026-12-27',reports=['t/r.md'],voices=[v])); build(); assert q('select distinct voice_es,voice_en,stands,year,carried_by_en from v_words_said where speaker=?',v['speaker'])==[('El escribano','The clerk','other',1583,None)]
    r,_=export(); assert not r.returncode,r.stderr[-400:]
    # words that name the group may speak of one person: until somebody judges it, "about" is empty
    g_=copy.deepcopy(j); g_['texts'][0]['statements'][1]['subject_group']='LEG.ENSLAVED'; old_=open(B+'/data/sayings/who.json').read(); put('data/sayings/who.json',g_); build(); assert q("select distinct group_code,shown_under,about from v_words_said where group_code is not null")==[('LEG.ENSLAVED','LEG.ENSLAVED',None)],q("select distinct group_code,shown_under,about from v_words_said")
    put('data/sayings/who.json',json.loads(old_)); build()
    # the side of a voice for one group is judged apart, and the rest repeats that of the whole paper
    sd=dict(source=src,speaker=v['speaker'],group='LEG.ENSLAVED',stands='own',why_en='t'); sides=lambda *L:put('data/sayings/sides.json',dict(schema=1,batch='sides',created_by='t',created_on='2026-12-29',reports=['t/r.md'],sides=list(L)))
    sides(sd); build(); assert q('select distinct stands,stands_here,side_judged from v_words_said where shown_under is null and speaker=?',v['speaker'])==[('other','other',0)]
    for L in([dict(sd,speaker='nobody')],[sd,sd],[dict(sd,group='NO.GROUP')],[dict(sd,stands='ours')],[{k:x for k,x in sd.items() if k!='why_en'}]): sides(*L); assert build(ok=False).returncode,L
    sides(sd)
    # a phrase that names no group is shown under the one where a reader puts it, and says whether it speaks of a person
    w=q("select record_id,words,group_code from v_words_said where made_from='text'"); assert w and not w[0][2]; pl_=dict(record=w[0][0],words=w[0][1],group='LEG.ENSLAVED',about='person'); n=len(q('select 1 from v_words_said'))
    pf=lambda *L:put('data/sayings/placed.json',dict(schema=1,batch='placed',created_by='t',created_on='2026-12-27',reports=['t/r.md'],placed=list(L)))
    pf(pl_); build(); assert q('select group_code,shown_under,about from v_words_said where record_id=?',w[0][0])==[(None,'LEG.ENSLAVED','person')] and len(q('select 1 from v_words_said'))==n
    assert q('select stands,stands_here,side_judged from v_words_said where record_id=? and speaker=?',w[0][0],v['speaker'])==[('other','own',1)]
    r,_=export(); assert not r.returncode,r.stderr[-400:]
    for L in([dict(pl_,words='nunca dicho')],[dict(pl_,about='somebody')],[dict(pl_,group='NO.GROUP')],[pl_,pl_],[dict(pl_,record='SC-000000000000')]): pf(*L); assert build(ok=False).returncode,L
    pf(pl_)
    # a trait gives way to a phrase that says the same only while that phrase is shown: it has a group, and its word is in its quotation. If not, the idea would be in no list
    build(); c=sqlite3.connect(f'{B}/generated/marginalia.sqlite'); sc=w[0][0]; ref,tx=c.execute("select s.claim_id,s.text_id from stances s where s.claim_id is not null").fetchone(); idea=c.execute("select idea from v_words_said where record_id=? and made_from='text'",(sc,)).fetchone()[0]; add=lambda t,**x:c.execute(f"insert into {t}({','.join(x)}) values({','.join('?'*len(x))})",tuple(x.values()))
    add('group_attributes',claim_id=ref,source_id=src,group_code='LEG.ENSLAVED',what_es='x',what_en='x',words='sin casa',told='stated',stance='affirmed',speaker='clerk',sure=3,found_by=1,batch='one'); add('trait_ideas',record_id=ref,words='sin casa',idea=idea,against=0,reader='t',read_on='2026-12-29',batch='one'); seen=lambda:c.execute("select count(*) from v_words_said where made_from='trait' and record_id=?",(ref,)).fetchone()[0]
    assert seen()==1,'nothing else says it'; add('stance_records',stance_id=sc,record_id=ref,how='same',text_id=tx); assert seen()==0,'the phrase says it'
    c.execute('savepoint a'); c.execute('delete from phrase_groups'); assert seen()==1,'the phrase has no group'; c.execute('rollback to a'); assert seen()==0; c.execute("update group_attributes set group_code=null"); c.execute('delete from phrase_groups'); assert seen()==0,'neither has a group: once is enough'; c.execute('rollback to a'); c.execute("update idea_words set word='otra palabra'"); assert seen()==1,'the word is not in the quotation'; c.rollback(); c.close()
    # a phrase that was put under a group by mistake can be taken out, with the reason, and never in silence
    build(); pg=q('select id from phrase_groups')[0][0]; os.remove(B+'/data/sayings/placed.json'); assert build(ok=False).returncode; dec(dict(id='w',type='withdraw',targets=[pg])); build(); assert q('select kind from withdrawn where id=?',pg)==[('reading',)]; dec(); pf(pl_)
    # who a voice is: joined to a person who has a record. Two of them cannot be the voice, and neither can a character of another work
    wp=lambda *L:put('data/sayings/voice_people.json',dict(schema=1,batch='voice_people',created_by='t',created_on='2026-12-27',reports=['t/r.md'],voice_people=list(L))); vp=dict(source=src,speaker=v['speaker'],id=p,how='is')
    for L in([dict(vp,id='P-000000000000')],[dict(vp,speaker='nobody')],[dict(vp,how='looks_like')],[dict(vp,work='WK-1')],[vp,vp],[vp,dict(vp,id=I('one','judge'))],[vp,dict(vp,id=I('one','judge'),how='one_of')]): wp(*L); assert build(ok=False).returncode,L
    wp(vp,dict(vp,id=I('one','judge'),how='for')); build(); assert q('select distinct who_id from v_words_said where speaker=?',v['speaker'])==[(p,)] and len(q('select 1 from voice_people'))==2
    assert len(SY.nobody([dict(voice_id='VO-1',who_id='CH-1',how='is',batch='b')],{'VO-1':'WK-1'},{'CH-1':'WK-2'}))==1
    r,_=export(); assert not r.returncode,r.stderr[-400:]
    # sex, rank and living as the text shows them, and what a reader judges of a phrase: one value each
    wf=lambda P=(),J=():put('data/sayings/shown.json',dict(schema=1,batch='shown',created_by='t',created_on='2026-12-27',reports=['t/r.md'],profiles=list(P),judgements=list(J))); pro=dict(source=src,speaker=v['speaker'],sex='female',rank='enslaved',living='slave_work',end=dict(rank='freed',living='slave_work')); ju=dict(record=w[0][0],matter='favour',reading_1='good',reading_2='bad',settled='good',why_en='She is defended')
    for g in(dict(rank='rich'),dict(sex='male'),dict(speaker='nobody'),dict(end=dict(rank='enslaved',living='slave_work')),dict(living='no_living',end=None),dict(words=dict(rank='nunca dicho')),dict(character='CH-000000000000')): wf([{k:x for k,x in dict(pro,**g).items() if x is not None}]); assert build(ok=False).returncode,g
    for g in(dict(reading_1='well'),dict(reading_2='good'),dict(why_en=None),dict(reading_2=None,settled=None,why_en=None),dict(matter='treated'),dict(record='SC-000000000000'),dict(words='casa'),dict(covers='whole')): wf([],[{k:x for k,x in dict(ju,**g).items() if x is not None}]); assert build(ok=False).returncode,g
    wf([dict(pro,end=dict(rank='freed',living='service'))],[ju,dict(record=w[0][0],matter='power',reading_1='asks_power')]); build()
    assert q('select who_id,sex,rank,rank_at_end,living,living_at_end from v_voices')==[(p,'female','enslaved','freed','slave_work','service')],q('select * from v_voices'); assert set(q('select power,favour from v_words_said where record_id=?',w[0][0]))=={('asks_power','good')}
    r,_=export(); assert not r.returncode,r.stderr[-400:]
    # a voice that was put wrong is changed where it is, and the earlier value stays on record
    vo=q('select id from voices')[0][0]; vc=lambda i:put('data/sayings/voices.json',dict(schema=1,batch='voices',created_by='t',created_on='2026-12-27',reports=['t/r.md'],voices=[v],corrections=[dict(table='voice',id=i,field='stands',before='for_them',after=v['stands'],reason_es='x',on='2026-12-27')]))
    vc('VO-000000000000'); assert build(ok=False).returncode; vc(vo); build(); assert q('select before,after from corrections where about=?',vo)==[('for_them',v['stands'])]
    for g in(dict(speaker='somebody else'),dict(stands='ours'),dict(work='WK-1'),dict(source=None),dict(through_es='x'),dict(year='1583')):
        put('data/sayings/voices.json',dict(schema=1,batch='voices',created_by='t',created_on='2026-12-27',reports=['t/r.md'],voices=[dict(v,**g)])); assert build(ok=False).returncode,g
@test
def every_table_and_field_is_asked_of_a_text():
    import reading_pass as R,schema_def as D,vocabulary as V; seen={s for x in R.SECTIONS for s in x['seen'].split()}; why='put it in SECTIONS, OUTSIDE or ORDINARY of reading_pass.py (docs/READING_PASS.md, "When the model grows")'
    left=set(D.TABLES)-{t for x in R.SECTIONS for t in x['tables'].split()}-set(R.OUTSIDE); assert not left,f'no question asks for the tables {left}: {why}'
    left=set(V.VOCAB['predicate'])-{p for s in seen if s[:2]=='c:' for p in s[2:].split(',')}; assert not left,f'no question asks for the predicates {left}: {why}'
    for kind,mark in(('root','b:'),('claim','c.'),('event','e.')):
        left={k for k in VA.S[kind] if mark+k not in seen}-set(R.ORDINARY[kind]); assert not left,f'no question asks for the fields {left} of {kind}: {why}'; gone={s[2:] for s in seen if s[:2]==mark and s!='c:*'}|set(R.ORDINARY[kind]); assert not gone-set(VA.S[kind]),gone-set(VA.S[kind])
    assert all(len(x)==7 and x['en'] and x['es'] and x['of'] in('document','work','both') for x in R.SECTIONS) and len(R.BY)==len(R.SECTIONS)
@test
def an_empty_table_can_be_told_from_one_nobody_looked_at():
    import reading_pass as R; reset(); build(); a=dump(); src,pas=q("select source_id,id from passages where text=?",WORDS)[0]; A={k:'nothing' for k in R.asked('document')}; A.update(words='filled',judged={'not_done':'one reader'})
    j=dict(schema=1,batch='pass-1',created_by='t',created_on='2026-12-29',reports=['t/r.md'],texts=[dict(sources=[src],read_on='2026-12-29',answers=A,left_out=[dict(passages=[pas],why='no_statement')])])
    assert set(q('select distinct answer from v_reading_pass'))=={('not_asked',)}; put('data/pass/pass-1.json',j); build(); b=dump(); assert {t for t in a if a[t]!=b[t]}<={'reading_pass','passages_left_out','ledger'},[t for t in a if a[t]!=b[t]]
    assert dict(q('select answer,count(*) from v_reading_pass where source_id=? group by 1',src))=={'filled':1,'not_done':1,'nothing':len(A)-2}; assert q("select why_en from reading_pass where answer='not_done'")==[('one reader',)]; assert q('select left_out,taken_apart from v_passages_apart where source_id=?',src)[0]==(1,0)
    for f in(lambda x:x['answers'].pop('rules'),lambda x:x['answers'].update(rules='?'),lambda x:x['answers'].update(rules={'not_done':''}),lambda x:x['answers'].update(the_work='nothing'),lambda x:x.update(sources=['F-000000000000']),lambda x:x['left_out'][0].update(why='too long'),lambda x:x['left_out'][0].update(why='list'),lambda x:x['left_out'][0].update(why='list',like=pas)):
        x=copy.deepcopy(j); f(x['texts'][0]); put('data/pass/pass-1.json',x); assert build(ok=False).returncode,'accepted'
@test
def a_text_half_read_is_named():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R); sys.path.append(K+'/tools'); import check_pass as C; d=M+'/half-1'
    def look(f=lambda b,s,p:0,without=()):
        J={n:json.load(open(f'{K}/contributions/example-area/{n}.json')) for n in('example-area','sayings','pass')}
        for x in J.values(): x.update(batch='half-1',created_on='2026-12-29')
        f(*J.values()); shutil.rmtree(d,ignore_errors=True); os.makedirs(d); [json.dump(x,open(f'{d}/{"half-1" if n=="example-area" else n}.json','w')) for n,x in J.items() if n not in without]; return C.check(d)
    ans=lambda **k:lambda b,s,p:p['texts'][0]['answers'].update(k); one=lambda r,w:len(r[0])==1 and w in r[0][0]
    E,A=look(); assert not E and len(A)==1,E
    assert one(look(without=['pass']),'the pass is missing'); assert one(look(lambda b,s,p:p['texts'][0]['answers'].pop('goods')),'not considered: goods'); assert one(look(ans(goods='nothing')),'enters something there'); assert one(look(ans(rules='filled')),'nothing of this folder is there'); assert one(look(ans(rules={'not_done':'no time'})),'still to do')
    def half(b,s,p): s['texts'].pop()
    E,A=look(half); assert len(E)==1 and 'was not taken apart' in E[0],E
    def left(b,s,p): i=s['texts'].pop()['passages']; p['texts'][0]['left_out']=[dict(passages=i,why='no_statement')]
    assert not look(left)[0]; assert not look(lambda b,s,p:[x.update(created_on='2026-12-28') for x in(b,s)],without=['pass'])[0]
    assert any('none of its words' in x for x in look(lambda b,s,p:b.pop('passages'))[0])
    if os.path.isdir(K+'/docs'): assert not C.page(write=False),'run python3 tools/check_pass.py --page'
    look(); assert set(C.start(d)['texts'][0]['answers'].values())=={'filled','?'} and any(i[:2]=='T-' for i,_ in C.identifiers(d))
@test
def a_work_and_its_words_come_together():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R); sys.path.append(K+'/tools'); import check_pass as C,check_sayings as CS,glob
    p=next(p for p in sorted(glob.glob(K+'/contributions/*/works.json')) if json.load(open(p)).get('portrayals')); w=json.load(open(p)); d=M+'/work-1'; os.makedirs(d,exist_ok=True); w.update(batch='work-1',created_on='2026-12-29'); json.dump(w,open(d+'/works.json','w'))
    i=hid('WP','work-1','passages',w['passages'][0]['key']); words=w['passages'][0]['text'].split(' // ')[0][:25].rsplit(' ',1)[0]; text=dict(key='t',work_passages=[i],readers=1,read_on='2026-12-29',sayings=[dict(key='y1',inside=None,force='tells',voice='nobody',roles=[dict(role='speaker',who='the narrator')])],statements=[dict(key='s1',subject='x',relation='is',object='y',kind='like',holds='not_said')],stances=[dict(key='c1',saying='y1',statement='s1',stance='affirms',words=words)])
    json.dump(dict(schema=1,batch='work-1',created_by='t',created_on='2026-12-29',reports=['example-area/report.md'],texts=[text]),open(d+'/sayings.json','w')); r=CS.check(d); assert not r[0],r[0][:3]
    r=C.check(d); assert sum('the pass is missing' in x for x in r[0])==len(w['works']) and sum('was not taken apart' in x for x in r[0])==len(w['passages'])-1
@test
def a_date_with_one_limit_does_not_borrow_the_other_from_the_event():
    reset(); build(); again(lambda d:d['claims'].append(c('ines','takes_part_in','witness','trial',date='..1500-11-30',key='early')))
    build(); r=q("select s.date_from,s.date_to from v_stops s join claims c on c.id=s.claim_id where c.date_text='..1500-11-30'"); assert r and set(r)=={(None,'1500-11-30')},r
@test
def the_route_of_a_person():
    reset(); build(); p=I('one','ines'); L=q('select place_text,meaning,was_there from v_stops where who_id=?',p); D={(x[0],x[2]) for x in L}
    assert ('Jaén','stated') in D and ('Toledo','stated') in D and ('Toledo','no') in D and ('Granada','origin') in D,L
    J=q("select how,draw from v_route_steps where who_id=? and how='recorded_journey'",p); assert J==[('recorded_journey',1)],J
@test
def who_was_in_the_same_place():
    reset(); build(); a,b=I('one','judge'),I('one','boy'); assert any({a,b}<=set(r) for r in q('select * from v_same_place'))
@test
def rival_sizes_are_not_added():
    reset(); build(); again(lambda d:d['claims'].extend([c('trial','size',speaker='judge',measures=[dict(aspect='affected',amount=a,origin='stated')]) for a in('10 person','40.. person')])); build()
    r=q("select lowest,highest from v_event_size_range where aspect='affected'"); assert r and r[0][0]==10 and len(r)==1,r
def victim(**k):
    return batch('three',sources=dict(s1=S('PRUEBA, Audiencia, leg. 7','case_file','1610')),persons=dict(v=P('Lucía Escondida'),brother=P('Marcos Escondida','male'),acc=P('Diego Acusado','male')),
     events=dict(e=dict(title_es='Causa por Lucía Escondida',date='1610',description_es='Lucía Escondida denunció a Diego Acusado',type='PROSECUTION',reality='established',level='main',source='s1',place='Inca',place_role='happened')),
     claims=[c('v','sibling_of',o='brother'),c('v','native_of','Inca',quote=W2),c('acc','takes_part_in','accused','e',modality='charged',speaker='judge',offences=[dict(code='sexual_force')],note='contra Lucía Escondida')]+([c('v','takes_part_in','victim','e',speaker='self',harms=[dict(code='sexual_force')])] if k.get('harm') else []))
def export(*a):
    o=M+'/pub'; shutil.rmtree(o,ignore_errors=True); r=subprocess.run([sys.executable,B+'/tools/export_public.py',o,*a],capture_output=True,text=True); t=''
    for x,_,F in os.walk(o): t+=''.join(open(f'{x}/{f}',encoding='utf-8',errors='replace').read() for f in F)
    return r,t
@test
def the_public_copy_is_a_database_and_names_everybody():
    import tempfile as tf
    reset(); victim(harm=True); build(); o=tf.mkdtemp(dir=M)+'/pub'
    r=subprocess.run([sys.executable,B+'/tools/export_public.py',o],capture_output=True,text=True); assert not r.returncode,(r.stdout+r.stderr)[:900]
    d=sqlite3.connect(o+'/marginalia-public.sqlite'); V={x for x, in d.execute("select name from sqlite_master where type='view'")}
    assert {'v_life','v_stops','v_route_steps','v_ties','v_cases','v_money','v_group_claims','v_by_sex_and_group','v_claim_evidence','v_sex_as_reason'}<=V,V
    for v in V: d.execute(f'select * from {v}').fetchall()
    import export_public as X_; big=''.join(json.dumps(dict(id=f'H-{k:012x}',n=k))+'\n' for k in range(0,16**12,16**12//997)); W=X_.parts({'tables/claims.jsonl':big,'graph/x.csv':'a'},9000)   # a table too long for one file
    assert sorted(W)==['graph/x.csv']+[f'tables/claims.{i:02d}.jsonl' for i in range(1,17)] and ''.join(W[f] for f in sorted(W)[1:])==big and len(X_.parts({'tables/claims.jsonl':big},len(big)//2))==4 and list(X_.parts({'tables/claims.jsonl':big}))==['tables/claims.jsonl']
    for f in os.listdir(o+'/tables'): assert d.execute(f'select count(*) from "{f[:-6]}"').fetchone()[0]==sum(1 for _ in open(f'{o}/tables/{f}',encoding='utf-8')),f
    assert set(d.execute('select id,name from persons'))==set(q('select id,name from persons')),'somebody lost their name'
    for x in('claims','events','stops','route_steps','names','cases'): assert d.execute(f'select count(*) from {x}').fetchone()==q(f'select count(*) from {x}')[0],x
    assert d.execute("select title_es,description_es from events where title_es like '%Lucía Escondida%'").fetchall(); assert os.path.getsize(o+'/DICTIONARY.md')>5000
    joins={(t,r[3],r[2]) for t, in d.execute("select name from sqlite_master where type='table'").fetchall() for r in d.execute(f'pragma foreign_key_list("{t}")')}   # whoever opens the file sees how the tables connect
    assert {('claims','subject','entities'),('claims','source_id','sources'),('names','person_id','actors'),('actors','source_id','sources'),('stances','saying_id','sayings')}<=joins and not d.execute('pragma foreign_key_check').fetchall(),joins
    assert not [x for x in joins if x[2]=='records'],'a join to a table that is not published'
    r,a=export(); r,b=export(); assert a==b,'two copies of one database differ'
@test
def an_event_says_who_names_and_what_it_is_about():
    reset(); build(); again(lambda d:(d['events']['trial'].update(groups=['COM.GITANO'],offences=['theft']),d['claims'].append(c('ines','group','COM.GITANO',speaker='researcher',stance='affirms',modality='deduced',grounds=['conduct'],key='g'))))
    build(); assert q('select group_code,basis,named_by from event_groups')==[('COM.GITANO','participant','ours')]; assert q('select offences from events')[0][0]=='["theft"]'
    again(lambda d:d['claims'].append(c('ines','group','COM.GITANO',speaker='judge',stance='affirms',modality='alleged',term_unconfirmed='x'))); build(); assert q('select named_by from event_groups')==[('period',)]
    assert q("select by_the_period_word_not_copied,named_by_the_period_with_its_word from v_group_counts")==[(1,0)]
@test
def the_act_behind_a_name():
    reset(); build(); again(lambda d:d['claims'].extend([c('ines','group','COM.GITANO',speaker='judge',speaker_id='judge',stance='affirms',modality='alleged',said_in='trial',term_unconfirmed='x',key='n'),c('ines','group','COM.GITANO',speaker='judge',modality='asked',stance='reports',said_in='trial',term_unconfirmed='x'),c('ines','takes_part_in','convicted','trial',modality='ruled',decided_by='judge',penalties=[dict(kind='galleys',state='ordered')]),c('trial','proof','examen',codes=['proof.document']) if 0 else c('trial','started_by','officer')])); build()
    assert q("select said_in from claims where predicate='group' and standing=1")==[(I('one','trial','E'),)]; assert q("select count(*) from v_group_claims where standing=1")==[(1,)],'a question counted as a statement'; assert q("select office_basis from v_cases where measure='penalty'")==[('stated',)]
@test
def a_punishment_under_a_condition_is_no_punishment():
    reset(); build(); again(lambda d:d['claims'].append(c('ines','takes_part_in','convicted','trial',modality='ruled',penalties=[dict(kind='banishment',state='ordered'),dict(kind='flogging',state='conditional',condition='si quebranta el destierro')]))); build()
    assert sorted(q("select measure,code,detail from cases where code in('banishment','flogging')"))==[('conditional_penalty','flogging','conditional'),('penalty','banishment','ordered')]
@test
def correcting_an_entry():
    reset(); build(); i=q("select id from claims where predicate='occupation' and subject=?",I('one','ines'))[0][0]; X=[sys.executable,B+'/tools/correct.py']
    r=subprocess.run(X+[i,'page=f. 2','--cause','entry','--reason','wrong folio'],capture_output=True,text=True); assert not r.returncode,r.stdout+r.stderr; build(); assert q('select page from claims where id=?',i)==[('f. 2',)] and q('select 1 from corrections')
    r=subprocess.run(X+[i,'term=alfayate','--cause','entry','--reason','x'],capture_output=True,text=True); assert r.returncode; build(); assert q('select term from claims where id=?',i)==[('texedora',)]
# --- the fourth review: what its reviewers tried, kept as tests
@test
def a_line_from_the_birthplace_only_to_the_first_stop():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','native_of','Granada'),c('judge','was_in','Sevilla')])); build(); L=q("select how,draw from route_steps where who_id=? and from_meaning='origin'",I('one','judge')); assert L==[('maybe_not_first',0)],L
@test
def two_birthplaces_give_no_line():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','native_of','Granada'),c('judge','native_of','Sevilla',src='s2')])); build(); assert not q("select 1 from route_steps where who_id=? and from_meaning='origin'",I('one','judge'))
@test
def no_line_leaves_a_death():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','death',date='1600',place='Granada',modality='alleged',speaker='rumour')])); build(); assert not q("select 1 from route_steps where who_id=? and from_meaning='died'",I('one','judge'))
@test
def rival_witnesses_keep_their_own_route():
    reset(); build(); X=[('Toledo',1,'witness','W1'),('Sevilla',2,'witness','W1'),('Valencia',1,'neighbour','W2'),('Toledo',2,'neighbour','W2')]
    again(lambda d:d['claims'].extend([c('boy','was_in',p,sequence=n,speaker=s,speaker_id=i,presence='passed_through',modality='alleged') for p,n,s,i in X])); build(); L=sorted(q("select from_place,to_place from route_steps where who_id=? and how='told_order'",I('one','boy'))); assert L==[('Toledo','Sevilla'),('Valencia','Toledo')],L
@test
def married_by_proxy_is_not_there():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','spouse_of',o='mother',date='1604-05-01',place='Granada'),c('judge','was_in','Granada',date='1604-05-01',presence='not_there')])); build(); L=dict(q("select who_id,was_there from stops where meaning='married'")); assert L[I('one','judge')]=='no' and L[I('one','mother')]=='implied',L
@test
def banished_from_a_town_is_not_having_been_there():
    reset(); build(); again(lambda d:d['claims'].append(c('judge','was_in','Sevilla',presence='barred_from',modality='ordered',speaker='judge'))); build(); assert q("select what,was_there from v_life where person_id=? and place='Sevilla'",I('one','judge'))==[('barred_from','no')]
@test
def the_size_of_a_group_that_took_part_is_shown():
    reset(); d=json.load(open(B+'/incoming/one.json')); d['collectives']=dict(g=dict(description_es='Vecinos',type='other')); d['claims']+=[c('g','takes_part_in','affected','trial'),c('g','size',speaker='judge',measures=[dict(aspect='population',amount='800 person',origin='stated')])]; put('incoming/one.json',d); r=build(ok=False); assert not r.returncode,r.stdout[-400:]
    assert ('size_of_a_group_in_it',800) in q('select state,lowest from event_sizes'),q('select state,lowest from event_sizes')
@test
def decisions_that_cannot_be_right_stop_the_build():
    reset(); build(); h=q("select id from claims where predicate='mother_of'")[0][0]; p,z=I('one','ines'),I('one','trial','E')
    for x in(dict(id='a',type='refute',targets=[p]),dict(id='a',type='change_status',status='superseded',targets=[h],by=[h]),dict(id='a',type='reassign',targets=[h],**{'from':q('select subject_record from claims where id=?',h)[0][0],'to':z})): dec(x); assert build(ok=False).returncode,x
@test
def a_withdrawn_passage_cannot_come_back_in_silence():
    reset(); build(); t=q('select id from passages')[0][0]; put('data/passages/withdrawn/t.json',[dict(id=t,code='wrong_document',reason='x',withdrawn_on='2026-12-24',decided_by='t')]); build(); assert not q('select 1 from passages where id=?',t); put('data/passages/withdrawn/t.json',[]); assert build(ok=False).returncode

# --- the fifth and last review
@test
def two_papers_keep_their_own_journey():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','was_in',p,src=s,sequence=n,journey='flight',presence='passed_through') for p,n,s in(('Granada',1,'s1'),('Sevilla',2,'s1'),('Toledo',1,'s2'),('Madrid',2,'s2'))])); build(); L=sorted(q("select from_place,to_place from route_steps where who_id=? and draw=1",I('one','judge'))); assert L==[('Granada','Sevilla'),('Toledo','Madrid')],L
@test
def one_journey_completed_by_a_second_paper():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','was_in',p,src=s,sequence=n,journey='flight',presence='passed_through') for p,n,s in(('Granada',1,'s1'),('Sevilla',2,'s2'),('Madrid',3,'s1'))])); build(); L=sorted(q("select from_place,to_place from route_steps where who_id=?",I('one','judge'))); assert L==[('Granada','Sevilla'),('Sevilla','Madrid')],L
@test
def being_affected_is_not_being_there():
    reset(); build(); again(lambda d:(d['events']['trial'].update(place='Murcia',place_role='happened'),d['claims'].extend([c('mother','takes_part_in','affected','trial')]))); build(); assert q("select was_there from stops where who_id=? and event_id=?",I('one','mother'),I('one','trial','E'))==[('unknown',)]
@test
def the_text_shows_them_there():
    L=[c('mother','takes_part_in','affected','trial',presence='present'),c('boy','takes_part_in','accused','trial',presence='present')]
    for role in('happened','decided'):
        reset(); build(); again(lambda d:(d['events']['trial'].update(place='Murcia',place_role=role),d['claims'].extend(copy.deepcopy(L)))); build()
        assert dict(q("select who_id,was_there from stops where event_id=? and who_id in(?,?)",I('one','trial','E'),I('one','mother'),I('one','boy')))=={I('one','mother'):'implied',I('one','boy'):'implied'},role
    again(lambda d:d['claims'].append(c('boy','was_in','Murcia',presence='not_there'))); build(); assert q("select was_there from stops where event_id=? and who_id=?",I('one','trial','E'),I('one','boy'))==[('no',)]
@test
def a_study_names_the_document_behind_it():
    reset(); build(); again(lambda d:d.update(primary_sources=[dict(event='trial',source='s2',primary_source='s1',stated_by='scholar'),dict(source='s2',reference='PRUEBA, leg. 9',stated_by='scholar')])); build()
    assert q('select event_id,reference from primary_sources order by reference is null')==[(None,'PRUEBA, leg. 9'),(I('one','trial','E'),None)]; assert q('select s.shelfmark from primary_sources p join sources s on s.id=p.primary_source_id')==[('PRUEBA, Inquisición, leg. 1',)]
    import validate as VA; d=json.load(open(B+'/data/batches/one.json')); d['primary_sources']=[dict(source='s1',primary_source='s1',stated_by='scholar'),dict(source='s1',stated_by='scholar')]; assert sum('primary_sources' in x for x in VA.validate(d)[0])>=2
@test
def how_much_was_copied_searched_and_which_rule_is_invoked():
    from bad_batches import R_,Q_,V_
    for f in(R_(),Q_(),Q_(units_total=None,units_read=None,count_note='Nadie lo apuntó'),V_(copied='whole'),V_(copied='extract',not_copied='los testigos')): E,_=VA.validate(make(f)); assert not E,E
    reset(); build(); again(lambda d:d.update(readings=[dict(source='s1',images_read='1-3',copied='extract',not_copied='la sentencia')],
        searches=[dict(id='prueba',question='x',where_searched='y',period='1600..1650',chosen_by='random',unit='image',units_total=10,units_read=5,units_with_findings=1,status='partial')],
        rules_invoked=[dict(source='s1',event='trial',rule='Pragmática',rule_event='trial',given_as='summarised',our_words='que salgan',rule_read='not_read',invoked_by='judge',only_known_from_this_side=True),dict(source='s1',claim='trade',rule='Costumbre',given_as='named_only',rule_read='not_found',invoked_by='self')]))
    build(); build()
    assert q('select copied,not_copied from readings')==[('extract','la sentencia')]; assert q('select chosen_by,unit,units_total,units_read,date_from,date_to from searches')==[('random','image',10,5,'1600-01-01','1650-12-31')]
    e=I('one','trial','E'); assert q('select event_id,rule_event_id,our_words,only_known_from_this_side from rules_invoked where event_id is not null')==[(e,e,'que salgan',1)]; assert q("select count(*) from rules_invoked r join claims c on c.id=r.claim_id where c.predicate='occupation' and r.only_known_from_this_side=0")==[(1,)]
    put('data/searches/s.json',[dict(id='prueba',question='x')]); r=build(ok=False); assert r.returncode and 'used 2 times' in r.stdout+r.stderr
@test
def on_what_basis_a_speaker_defines_a_group():
    from bad_batches import B_
    E,_=VA.validate(make(B_())); assert not E,E
    reset(); build(); again(lambda d:(d['claims'].extend([c('ines','group','COM.GITANO',term='texedora',stance='affirms',speaker='judge',grounds=['descent'],key='g1'),c('boy','group','COM.GITANO',stance='affirms',speaker='researcher',modality='deduced',grounds=['document'],key='g2')]),
        d.update(group_bases=[dict(source='s1',claim='g1',group='COM.GITANO',basis=b,words='no tenía casa',told='stated',use=u,speaker='judge',sure=3) for b,u in(('way_of_life','defines'),('blood','rejected'))]+[dict(source='s1',event='trial',group='COM.GITANO',basis='occupation',words='texedora',told='inferred',note='x',use='sign',speaker='administration',sure=1)])))
    build(); build()
    assert sorted(q('select found_in,basis,use,said_by from v_group_bases'),key=str)==sorted([('claims','descent',None,'speaker'),('claims','document',None,'us'),('group_bases','way_of_life','defines','speaker'),('group_bases','blood','rejected','speaker'),('group_bases','occupation','sign','speaker')],key=str)
    from bad_batches import K_; E,_=VA.validate(make(K_())); assert not E,E
    k=lambda **z:dict(dict(source='s1',claim='g1',group='COM.GITANO',domain='liberty',direction='worsens',words='huyendo de su amo',told='stated',stance='asserted',speaker='judge',sure=3),**z)
    again(lambda d:d.update(group_consequences=[k(key='jail',basis_words='no tenía casa'),k(stance='undone',undoes='jail')])); build(); build()
    assert q('select stance,basis,tied_by,count(*) from v_basis_name_consequence group by 1,2,3 order by 1,2')==[('asserted','blood','document',1),('asserted','way_of_life','document',1),('undone','blood','us',1),('undone','way_of_life','us',1)]
    assert q("select a.stance from group_consequences u join group_consequences a on a.id=u.undoes_id")==[('asserted',)]
    from bad_batches import D_; E,_=VA.validate(make(D_())); assert not E,E
    r=lambda **z:dict(dict(source='s1',group='COM.GITANO',result='said',words_seen='all_we_hold'),**z)
    again(lambda d:d.update(basis_readings=[r(claim='g1'),r(claim='g2',same_words_as='g1'),r(event='trial',result='silent',group='COM.XUETA')])); build(); build()
    assert q('select result,count(*),count(distinct said_in),count(bases) from v_basis_readings group by 1 order by 1')==[('said',2,1,2),('silent',1,1,1)]
    from bad_batches import A_; E,_=VA.validate(make(A_(stance='denied',of_whom='not_all'))); assert not E,E
    a=lambda **z:dict(dict(source='s1',claim='g1',group='COM.GITANO',what_es='huyen',what_en='they run away',words='huyendo de su amo',told='stated',stance='affirmed',speaker='judge',sure=3),**z)
    again(lambda d:(d.update(group_attributes=[a(),a(stance='denied',of_whom='not_all')]),d['group_consequences'].append(k(stance='contested',even_if=True)))); build(); build()
    assert sorted(q("select level,denied,count(*) from v_denials where ref_id in(select claim_id from group_attributes) or ref_id like 'GC-%' group by 1,2"))==[('documents','ground',1),('documents','trait',1),('documents','treatment',1)],q('select level,denied,ref_id from v_denials')
    again(lambda d:d['group_bases'].append(dict(source='s1',argument='AG-0123456789ab',group='COM.GITANO',basis='blood',words='no tenía casa',told='stated',use='defines',speaker='judge',sure=3))); assert build(ok=False).returncode
@test
def an_old_claim_stays_beside_the_corrected_event():
    reset(); build(); e=I('one','trial','E'); i,v=q("select id,date_text from claims where subject=? and predicate='occurred_on'",e)[0]
    again(lambda d:(d['events']['trial'].update(date='1699-05-04',source='s2'),d['claims'].append(dict(c('trial','occurred_on',None,date=v,status='corrected',reason='A nearer source gives the day',superseded_by=['day'])|{'id':i})),d['claims'].append(c('trial','occurred_on',None,src='s2',date='1699-05-04',key='day')))); build()
    assert q('select date_text,status from claims where id=?',i)==[(v,'corrected')]; assert q('select date_text,date_disputed from events where id=?',e)==[('1699-05-04',0)]
    assert q("select l.kind from claim_links l where l.claim_id=?",i)==[('superseded_by',)] if 'kind' in {r[1] for r in q('pragma table_info(claim_links)')} else True
@test
def an_event_shows_its_nearest_date():
    reset(); build(); e=I('one','trial','E'); v=q("select date_text from claims where subject=? and predicate='occurred_on'",e)[0][0]
    again(lambda d:(d['events']['trial'].update(date=v[:4]),d['claims'].extend(c('trial','occurred_on',None,src=s,date=v[:4]+x) for s,x in(('s1','-11'),('s2','-11-20'))))); build(); assert q('select date_text,date_disputed from events where id=?',e)==[(v[:4]+'-11-20',0)]
@test
def a_decision_reaches_several_places():
    reset(); build(); e=I('one','trial','E'); again(lambda d:d['events']['trial'].update(place='Sevilla',place_role='decided',places_affected=[dict(place='Tortosa (Tarragona)'),dict(place='Cataluña',confidence=70,reason='lo deducimos')])); build()
    assert q("select place_text,modality,place_confidence from claims where subject=? and predicate='occurred_at' and value='took_effect' order by place_text",e)==[('Cataluña','deduced',70.0),('Tortosa (Tarragona)','recorded',None)]
    assert q('select place,place_role,place_affected,place_affected_id,place_disputed from events where id=?',e)==[('Sevilla','decided','Cataluña, Tortosa (Tarragona)',None,0)] and {'decided','took_effect'}<={r[0] for r in q('select reach from v_event_reach where event_id=?',e)}
    assert q("select arguments from claims where subject=? and value='took_effect' and place_text='Cataluña'",e)==[('["+ lo deducimos"]',)]
@test
def rival_places_of_an_event_are_kept():
    reset(); build(); e=I('one','trial','E'); again(lambda d:(d['events']['trial'].pop('place',None),d['events']['trial'].update(place_role='happened',places=[dict(place='Montblanc (Tarragona)',confidence=70),dict(place='Montalbán (Teruel)',confidence=30)]))); build()
    assert len(q("select 1 from place_readings r join claims c on c.id=r.claim_id where c.subject=?",e))==2 and q('select place,place_id from events where id=?',e)==[('Montblanc (Tarragona) o Montalbán (Teruel)',None)]
@test
def a_place_we_deduce_is_implied():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','resides_in','Toledo',speaker='researcher',modality='deduced',basis='inferred',probability=80,arguments=['+ x']),c('judge','was_in','Sevilla')])); build()
    assert dict(q("select place_text,was_there from stops where who_id=? and event_id is null",I('one','judge')))=={'Toledo':'implied','Sevilla':'stated'}
@test
def an_event_takes_the_names_that_its_own_papers_give():
    g=lambda who,code,**k:c(who,'group',code,**dict(dict(speaker='judge',speaker_id='judge',stance='affirms',modality='alleged',term_unconfirmed='x'),**k))
    reset(); build(); again(lambda d:(d['events']['trial'].pop('groups',None),d['events']['trial'].pop('impacts',None),d['claims'].extend([c('boy','takes_part_in','accused','trial'),c('mother','takes_part_in','mentioned','trial'),
        g('boy','OCC.QUINCALLERO'),g('boy','COM.GITANO',stance='denies',speaker='self',speaker_id='boy'),g('boy','MOV.ITINERANT',speaker='researcher',speaker_id=None,modality='deduced'),g('mother','OCC.TINSMITH')]))); build()
    assert q("select group_code,named_by from event_groups where event_id=? and basis='named_in_its_papers'",I('one','trial','E'))==[('OCC.QUINCALLERO','period')]
@test
def a_domicile_after_other_stops_says_so():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','native_of','Granada'),c('judge','was_in','Sevilla',date='1600'),c('judge','vecino_of','Toledo',date='1620')])); build(); assert q("select another_stop_may_fall_between from route_steps where who_id=? and track='domicile'",I('one','judge'))==[(1,)]
@test
def a_domicile_after_a_stop_told_in_order_says_so():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','native_of','Granada'),c('judge','was_in','Sevilla',date='1600',sequence=1),c('judge','was_in','Toledo',date='1601',sequence=2),c('judge','vecino_of','Madrid',date='1620')])); build(); assert q("select another_stop_may_fall_between from route_steps where who_id=? and track='domicile'",I('one','judge'))==[(1,)]
@test
def a_place_and_the_larger_one_that_holds_it_are_no_journey():
    reset(); build(); again(lambda d:d['claims'].extend([c('judge','resides_in','Menorca',date='1684'),c('judge','resides_in','Ciutadella (Menorca)',date='1694'),c('judge','resides_in','Toledo',date='1700')])); build()
    R=q("select from_place,to_place,draw,(select type from places where id=from_place_id) from route_steps where who_id=? and track='dated' order by from_position",I('one','judge')); assert [r[:3] for r in R][-2:]==[('Menorca','Ciutadella (Menorca)',0),('Ciutadella (Menorca)','Toledo',1)],R
@test
def claims_can_be_read_short_and_every_column_has_its_place():
    reset(); build(); assert q('select count(*) from v_claims_short')==q('select count(*) from claims')
    again(lambda d:d['claims'].append(c('judge','was_in','Toledo',date='1600',presence='arrived',sequence=1))); build()
    r=q("select about,place_text,also_filled from v_claims_short where about_id=? and predicate='was_in' and also_filled like '%sequence%'",I('one','judge')); assert r==[(q('select label from entities where id=?',I('one','judge'))[0][0],'Toledo','sequence, presence, place_confidence')],r
    t=open(R+'/schema/SCHEMA.md').read().split('### Which columns of `claims`')[1].split('\n## ')[0]; private={'exclude_from_dates','note','batch','subject_record','object_record'}
    k=[k for k in (r[1] for r in q('pragma table_info(claims)')) if k not in private and f'`{k}`' not in t]; assert not k,k
@test
def a_batch_can_be_withdrawn_and_come_back():
    reset(); build(); A_=dump(); assert q('select 1 from passages')
    dec(dict(id='w',type='withdraw',batch='one')); build(); assert not q("select 1 from persons where id=?",I('one','ines')); assert not q('select 1 from passages where source_id not in(select id from sources)')
    dec(dict(id='w',type='withdraw',batch='one'),dict(id='x',type='cancel',cancels='w')); build(); Z=dump(); assert {t for t in A_ if A_[t]!=Z[t]}<={'withdrawn'},[t for t in A_ if A_[t]!=Z[t]]
@test
def an_old_shelfmark_can_be_corrected():
    reset(); build(); f,s=q('select s.id,s.shelfmark from sources s join claims c on c.source_id=s.id where c.term is not null')[0]
    r=subprocess.run([sys.executable,B+'/tools/correct.py',f,'shelfmark='+s+', doc. 143','--cause','entry','--reason','x'],capture_output=True,text=True); assert not r.returncode,r.stdout+r.stderr; build(); assert q('select shelfmark from sources where id=?',f)==[(s+', doc. 143',)]; assert q('select 1 from claims where term is not null and source_id=?',f)
@test
def an_implausible_age_can_be_entered():
    reset(); build(); again(lambda d:d['claims'].append(c('judge','age','130',exclude_from_dates=True))); build(); assert q("select value from claims where predicate='age' and subject=?",I('one','judge'))==[('130',)]
    reset(); build(); again(lambda d:d['claims'].append(c('judge','age','130'))); assert build(ok=False).returncode
@test
def people_of_the_twentieth_century_enter_like_everybody_else():
    reset(); build(); again(lambda d:(d['sources'].update(s9=S('Archivo Prova, exp. 9','case_file','1950')),d['persons'].update(recent=P('Vera Reciente')),d['claims'].append(c('recent','birth','Lugo',src='s9',date='1935')))); r=build()
    assert q('select name,birth_from from persons where id=?',I('one','recent'))==[('Vera Reciente','1935-01-01')]; assert 'living' not in r.stdout
@test
def what_puts_an_event_under_marginalisation_is_said():
    reset(); build()
    def f(d):
        ev=lambda t,**k:dict(dict(title_es=t,date='1604',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',place='Toledo',place_role='decided'),**k)
        d['events'].update(theft=ev('Hurto'),bigamy=ev('Bigamia',offences=['bigamy']),order=ev('Orden',type='RULE',impacts=[dict(group_code='COM.GITANO',domain='residence',direction='worsens',mechanism='relocate',basis='text',agent='el rey',agent_kind='crown')]),named=ev('Pleito'),ours=ev('Riña',groups=['COM.GITANO']))
        d['claims'].extend([c('judge','takes_part_in','judge',k,speaker='judge') for k in('theft','bigamy','order','ours')]+[c('ines','takes_part_in','accused','named',modality='charged',speaker='judge',offences=[dict(code='theft')]),c('ines','group','COM.GITANO',speaker='self',stance='denies'),c('mother','takes_part_in','defendant','named',speaker='judge'),c('mother','group','COM.GITANO',speaker='judge',stance='affirms')])
    again(f); build(); W=dict(q('select title_es,concerns_because from events')); assert {k:json.loads(W[k] or '[]') for k in('Hurto','Bigamia','Orden','Pleito','Riña')}=={'Hurto':[],'Bigamia':['charge'],'Orden':['measure'],'Pleito':['name_in_source'],'Riña':['name_our_reading']},W
    S=q("select e.title_es,s.question,s.answer from v_six_questions s join events e on e.id=s.event_id"); A={(a,b):x for a,b,x in S}; assert A['Orden',1]=='yes' and A['Orden',2]=='not_stated' and A['Hurto',6]=='nothing_recorded' and A['Riña',6]=='only_a_name' and A['Pleito',4]=='yes' and A['Pleito',3]=='not_stated',S
    assert q("select named_by,sources,people from v_group_reading where group_code='COM.GITANO'")==[('period',1,1)],q('select * from v_group_reading')
@test
def a_question_and_its_answer_are_one_link_wherever_it_is_written():
    reset(); build()
    def f(d): d['claims'].extend([c('ines','other','Si tenía casa',key='q1',modality='asked',speaker='judge',answered_by=['a1']),c('ines','other','No tenía casa',key='a1',modality='alleged',speaker='self',answers=['q1']),c('ines','other','Si tenía amo',key='q2',modality='asked',speaker='judge',answered_by=['a2']),c('ines','other','Huyó de su amo',key='a2',modality='alleged',speaker='self')])
    again(f); build(); L=q("select a.value,q.value,q.standing from claim_links l join claims a on a.id=l.claim_id join claims q on q.id=l.other_id where l.relation='answers' order by 1")
    assert L==[('Huyó de su amo','Si tenía amo',0),('No tenía casa','Si tenía casa',0)],L
@test
def what_was_read_and_not_found_is_published():
    reset(); build(); again(lambda d:d.update(readings=[dict(source='s1',images_read='1-3',images_not_read='4-9',not_found='not copied: the sentence',reader='ai_model',read_on='2026-12-26')],source_remarks=[dict(source='s1',kind='misdated',value='El catálogo da otro año',speaker='researcher')])); build()
    r=subprocess.run([sys.executable,'-c','import sys;sys.path.insert(0,sys.argv[1]);import export_public as X;F,n=X.make(sys.argv[2]);print(F["tables/readings.jsonl"]+F["tables/source_remarks.jsonl"])',B+'/tools',B+'/generated/marginalia.sqlite'],capture_output=True,text=True); assert '4-9' in r.stdout and 'not copied' in r.stdout and 'misdated' in r.stdout and '"batch"' not in r.stdout,r.stdout+r.stderr[-300:]
@test
def a_sample_says_how_far_it_can_be_counted():
    reset(); d=json.load(open(B+'/incoming/one.json')); d['sources']['s1']['pares_id']='11'; put('incoming/one.json',d); build(); s=q("select id from sources where pares_id='11'")[0][0]
    pl=lambda n,how,a,r=None,**k:dict(dict(position=n,how=how,classes=dict(offence='x',period='1601-1650'),drawn_ref=a),**({'read_ref':r} if r else {}),**k)
    x=dict(key='k',name_en='n',name_es='n',unit_en='a file',population=9,size=4,list_en='l',list_url='https://a/b',list_taken_on='2026-12-30',rule_en='r',rule_es='r',seed='s',drawn_on='2026-12-30',limits_en='l',limits_es='l',places=[pl(1,'stand_in','10','11'),pl(2,'empty','12',why_empty_en='no images'),pl(3,'drawn','13','13'),pl(4,'drawn','14','14')])
    j=dict(schema=1,batch='lot',created_by='t',created_on='2026-12-30',samples=[x]); put('data/samples/lot.json',j); build()
    assert q('select position,source_id from sample_places order by 1')==[(1,s),(2,None),(3,None),(4,None)]; assert q('select population,size,unbroken,drawn,stand_ins,empty,read_further_on from v_samples')==[(9,4,2,0,1,1,0)],q('select * from v_samples')   # the first part ends where nobody has read yet
    for f in(lambda x:x['places'].pop(1),lambda x:x['places'][1].pop('why_empty_en'),lambda x:x['places'][0].update(how='drawn'),lambda x:x['places'][3].update(drawn_ref='13'),lambda x:x['places'][2].update(classes=dict(offence='x')),lambda x:x.pop('limits_en'),lambda x:x.update(population=3)):
        y=copy.deepcopy(j); f(y['samples'][0]); put('data/samples/lot.json',y); assert build(ok=False).returncode,'accepted'
@test
def people_and_collectives_are_one_list():
    reset(); batch('both',sources=dict(s1=S('PRUEBA, Cofradía 9','case_file','1610')),persons=dict(m=P('María la Prueba')),
     collectives=dict(poor=dict(description_es='Pobres que comieron en la puerta',type='people_named_together',level='main',source='s1'),gang=dict(description_es='Cuadrilla de la Prueba',type='gang',source='s1'),galley=dict(description_es='Galera Prueba',type='galley',source='s1'),
      court=dict(description_es='Audiencia de Prueba',source='s1'),odd=dict(description_es='Cosa',type='other',source='s1')),
     claims=[c('gang','group','COM.GITANO',speaker='prosecutor',stance='affirms',modality='alleged',date='1610'),c('m','member_of',o='gang',date='1612')],
     institutions=[dict(collective='court',kind='inquisition_tribunal',unit='one_body',names=['Real Audiencia de Prueba'])])
    build(); n=lambda k:I('both',k,'P' if k=='m' else 'C')
    assert dict(q("select id,form from actors where batch='both' or id=?",n('m')))=={n('m'):'person',n('poor'):'people_together',n('gang'):'lasting_group',n('galley'):'site',n('court'):'institution',n('odd'):'not_sorted'},q('select id,form from actors')
    g=q('select groups,active_from,n_sources,birth_from,life_id,story_to_check from actors where id=?',n('gang'))[0]; assert 'COM.GITANO' in g[0] and g[1][:4]=='1610' and g[2]==1 and g[3:]==(None,None,None),g
    assert q('select groups from actors where id=?',n('court'))==[('{}',)],q('select groups from actors where id=?',n('court'))
    # the old tables are the same rows under their old names
    assert q('select count(*) from persons')[0][0]+q('select count(*) from collectives')[0][0]==q('select count(*) from actors')[0][0]; assert q('select description_es,type from collectives where id=?',n('gang'))==[('Cuadrilla de la Prueba','gang')]
    assert q('select collective_id,unit from institutions')==[(n('court'),'one_body')] and q('select collective_id,name from institution_names')==[(n('court'),'Real Audiencia de Prueba')]
    assert q("select actor_id,person_id from names where wording='Real Audiencia de Prueba'")==[(n('court'),None)] and not q('select 1 from names where person_id is not null and person_id<>actor_id')
    # a field that does not apply cannot be filled, and one that a kind must have cannot be left out
    d=sqlite3.connect(B+'/generated/marginalia.sqlite')
    for s,i in(("birth_from='1600'",n('gang')),("life_id='V-1'",n('gang')),("type='gang'",n('m')),("institution_unit='system'",n('gang')),("institution_unit=null",n('court')),("level=null",n('m')),("standing=null",n('gang'))):
        try: d.execute(f'update actors set {s} where id=?',(i,))
        except sqlite3.IntegrityError: continue
        raise AssertionError('accepted: '+s)
    d.close()
@test
def an_institution_is_its_collective_and_has_no_second_identity():
    open(M+'/t/in.md','w').write('# Report\n\nPRUEBA, Inquisición 7, f. 1: «gitana» «los inquisidores de Toledo mandamos prender a la dicha gitana María» «el Consejo mandó que se le diese tormento»\n')
    reset(); batch('inst',reports=['t/in.md'],sources=dict(s1=S('PRUEBA, Inquisición 7','case_file','1600')),
     collectives=dict(tol=dict(description_es='Tribunal de la Inquisición de Toledo',type='office',level='background',source='s1'),sup=dict(description_es='Consejo de la Suprema',type='office',level='background',source='s1')),
     persons=dict(m=P('María la Prueba'),j=P('Juan Juez','male')),
     events=dict(ar=dict(title_es='Causa contra María',date='1600',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',impacts=[dict(domain='liberty',direction='worsens',basis='text',agent='la Inquisición de Toledo')])),
     claims=[c('m','takes_part_in','accused','ar',modality='charged',speaker='inquisition',speaker_id='Inquisición de Toledo',offences=[dict(code='theft')]),
      c('m','group','COM.GITANO',speaker='inquisition',speaker_id='tol',stance='affirms',term='gitana',modality='alleged')],
     institutions=[dict(collective='tol',kind='inquisition_tribunal',unit='one_body',names=['Inquisición de Toledo']),dict(collective='sup',kind='inquisition_council',unit='one_body',names=['Consejo de la Inquisición'])],
     institution_relations=[dict(institution='tol',relation='answers_to',other='sup',date='1600',source='s1',words='el Consejo mandó que se le diese tormento',sure=2),dict(institution='tol',relation='seat_at',place='Toledo',date='1600',source='s1',our_words='x',sure=2)],
     institution_powers=[dict(institution='sup',power='torture',stance='has',date='1600',source='s1',words='el Consejo mandó que se le diese tormento',sure=3)],
     institution_acts=[dict(event='ar',institution='tol',person='j',office='inquisidor',role='ordered',basis='in_the_words',words='los inquisidores de Toledo mandamos prender a la dicha gitana María',source='s1',sure=3)],
     source_makers=[dict(source='s1',institution='tol',role='made',basis='from_the_shelfmark',sure=2)])
    d=json.load(open(B+'/incoming/inst.json')); E,A=VA.validate(d); assert not E,E
    build(); n=lambda k:I('inst',k,'C' if k in('tol','sup') else 'P')
    assert q('select institution_id,field from institution_mentions order by 2,1')==[(n('tol'),'effect_agent'),(n('tol'),'speaker'),(n('tol'),'speaker')],q('select * from institution_mentions')
    assert q("select answers_to,seats,mentions,papers_made_sure,papers_made_guess from v_institutions where kind='inquisition_tribunal'")==[('Consejo de la Suprema','Toledo',3,0,1)],q('select * from v_institutions')
    assert q("select distinct role,touched_id,code from v_institution_effects where touched='person'")==[('ordered',n('m'),'theft')]; assert q("select touched_id from v_institution_effects where touched='group'")
    assert q('select speaking_institution_id,institutions_of_the_case from v_naming_and_power')==[(n('tol'),n('tol'))],q('select * from v_naming_and_power')
    assert q('select person,office from v_institution_acts where found_in="act"')==[('Juan Juez','inquisidor')]; assert q('select kind from v_source_institution')==[('inquisition_tribunal',)]
    G=dump(); build(); assert dump()==G
    d['institution_acts'][0].pop('words'); d['source_makers'][0]['sure']=3; d['institution_relations'][0].pop('other'); d['institution_powers'][0]['institution']='m'; E=' '.join(VA.validate(d)[0]); assert all(x in E for x in('copy them','is a guess','goes with "other"','does not exist in collectives')),E

@test
def a_case_from_france_enters_like_any_other():
    """Invented, and dated so that it meets what differs: a year that begins at Easter, livres of Tours, a province that changed crown in 1659, a tribunal of the faith older than that of Castile"""
    open(M+'/t/fr.md','w').write('# Report\n\nPRUEBA, Archives départementales, 1 B 1, f. 1: «Jehanne la Bohémienne, vagabonde» «le douziesme fevrier mil cinq cens quarante cinq avant Pasques»\n\nPRUEBA, traité, 1660, p. 26: «le Comté de Roussillon demeurera au Roy»\n')
    reset(); batch('francia',reports=['t/fr.md'],sources=dict(s1=S('PRUEBA, Archives départementales, 1 B 1','case_file','1546'),tr=S('PRUEBA, traité, 1660','case_file','1660')),
     collectives=dict(par=dict(description_es='Parlamento de Tolosa',type='office',level='background',source='s1')),
     persons=dict(j=P("Jehanne d'Oc"),k=P('Pierre du Bois','male'),m=P('Marie Provée')),
     events=dict(ar=dict(title_es='Arresto contra Jehanne',date='1546-02-12',calendar='year_from_easter',date_as_written='le douziesme fevrier mil cinq cens quarante cinq avant Pasques',date_basis='stated',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',place='Perpiñán',place_role='decided'),
      inq=dict(title_es='Causa ante el inquisidor de Tolosa',date='1320',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',place='Francia',place_role='decided',speaker='inquisition')),
     claims=[c('j','group','COM.GITANO',speaker='judge',stance='affirms',term='Bohémienne',modality='alleged'),c('j','takes_part_in','accused','ar',modality='charged',speaker='judge',offences=[dict(code='vagrancy')],money=[dict(kind='fine',amount='10 livre 5 sou',system='TOURNOIS')]),
      c('j','resides_in','Perpiñán',date='1650'),c('k','resides_in','Perpiñán',date='1670',date_basis='from_the_paper'),c('m','resides_in','Perpiñán',date='1655..1665')],
     place_names=[dict(place='Perpiñán',name='Perpignan',language='fra',kind='official',date='1660..',source='tr')],
     place_relations=[dict(place='Perpiñán',relation='part_of',other_place='Rosellón (Francia)',date='1500..1700',date_kind='duration',source='s1',our_words='x',sure=3),
      dict(place='Rosellón (Francia)',relation='ruled_by',other_place='España',date='1500',date_end='1659-11-06',source='tr',our_words='x',sure=2),
      dict(place='Rosellón (Francia)',relation='ruled_by',other_place='Francia',date='1659-11-07..',source='tr',page='p. 26',words='le Comté de Roussillon demeurera au Roy',sure=3),
      dict(place='Perpiñán',relation='court_district_of',collective='par',date='1546',source='s1',our_words='x',sure=1)])
    d=json.load(open(B+'/incoming/francia.json')); E,A=VA.validate(d); assert not E,E; assert not [x for x in A if 'inquisition' in x or 'Inquisition' in x or 'livre' in x],A
    d['events']['ar']['date']='1545-02-12'; d['events']['ar']['date_as_written']='12 fevrier 1545 avant Pasques'; assert any('counts otherwise' in x for x in VA.validate(d)[0])
    build(); L=q("select who_id,other_place_id,holds,steps from v_place_at where relation='ruled_by' and who_id like 'P-%'"); n=lambda k:I('francia',k); es,fr='L-espana-espana','L-francia-francia'
    assert set(L)==set([(n('j'),es,'yes',2),(n('k'),fr,'since',2),(n('m'),es,'perhaps',2),(n('m'),fr,'perhaps',2)]),L
    assert q("select distinct other,holds from v_place_at where relation='court_district_of'")==[('Parlamento de Tolosa','yes')],q("select * from v_place_at where relation='court_district_of'")
    assert q('select unit,quantity_min from money')==[('denier',2460)],q('select * from money')
    assert q("select what,date_from,precision,calendar,date_basis from v_times where what='happened' and calendar is not null")==[('happened','1546-02-12','day','year_from_easter','stated')]
    assert q("select time_of,precision from v_times where what='written' and about_id in(select id from sources where date='1660')")==[('documentary','year')]; assert q("select count(*) from v_place_history")==[(5,)]
    d['place_relations'][0].update(collective='par'); d['place_relations'][1].pop('our_words'); d['place_names'][0]['source']='nope'; E=' '.join(VA.validate(d)[0]); assert 'one of the two' in E and 'what does the document say' in E and 'nope' in E,E
    G=dump(); build(); assert dump()==G

@test
def somebody_without_a_name_is_shown_in_brackets_only_once():
    from build import in_brackets as B
    assert B('esclavo negro, Segovia')=='[esclavo negro, Segovia]'==B('[esclavo negro, Segovia]'); assert B('[…] de Padilla')=='[[…] de Padilla]'
@test
def a_loss_without_a_reason_fails_the_release():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R); sys.path.insert(0,K+'/tools'); import no_worse as NW; import contextlib,io
    def db(rows,cor=()):
        x=sqlite3.connect(':memory:'); x.executescript('create table persons(id,name,label,summary_es,not_to_confuse_with,groups,sex);create table claims(id,subject,object,predicate,value,date_from,standing);create table corrections(about,what,after,reason);')
        x.execute("insert into persons values('P-1',?,?,?,null,null,'male')",rows[0]); x.execute("insert into claims values('H-1','P-1',null,'was_in',null,?,1)",(rows[1],)); x.executemany('insert into corrections values(?,?,?,?)',cor); return x
    A=((None,'[sargento de Mallorca]',None),'1886-12-08')
    def f(b,*cor): w={}; L=NW.compare(db(A),db(b,cor),w); return [l for l in L if l not in w],[l for l in L if l in w]
    assert [len(z) for z in f((A[0],None))]==[1,0]; assert [len(z) for z in f((A[0],None),('H-1','date','(quitado)','the date is that of the paper'))]==[0,1]
    k=f((('Bautista','Bautista',None),A[1]),('P-1','name','Bautista','the page says it')); assert len(k[0])==1 and 'sargent' in k[0][0],k
    assert f((('Bautista','Bautista','Sargento de Mallorca.'),A[1]))==([],[])
    from lib import JOINED_PLACES as JP; from itertools import islice
    def pl(*ids): x=db(A); x.execute('create table places(id,lat,lon)'); x.executemany('insert into places values(?,0,0)',[(i,) for i in ids]); return x
    old,kept=next(islice(JP.items(),1)); gone=lambda i:[l for l in NW.compare(pl(i,kept),pl(kept),{}) if l[:7]=='places:']; assert gone(old)==[] and gone('L-x')==['places: L-x is gone']   # a place joined to another may go, and no other
    def co(ids,red): x=db(A); x.execute('create table collectives(id,description_es,place_id)'); x.execute('create table institutions(collective_id)'); x.execute('create table redirects(record_id,person_id,entity_id,kind)'); x.executemany("insert into collectives values(?,'a',null)",[(i,) for i in ids]); x.executemany('insert into institutions values(?)',[(i,) for i in ids]); x.executemany("insert into redirects values(?,null,?,'collective')",red); return x
    two=co(('C-1','C-2'),()); assert NW.compare(two,co(('C-1',),[('C-2','C-1')]),{})==[]; k=NW.compare(two,co(('C-1',),()),{}); assert any('C-2 is gone' in l for l in k) and any('institutions went from 2 to 1' in l for l in k),k   # two bodies found to be one: the old identifier leads to the new one
    import release_files as RF; T_=M+'/rel/'; os.makedirs(T_+'data',exist_ok=True); os.makedirs(T_+'releases/9.9.9',exist_ok=True); os.makedirs(T_+'c',exist_ok=True); json.dump(dict(release='9.9.9',previous=None),open(T_+'data/manifest.json','w')); w=lambda n,s:open(T_+'c/'+n,'w').write(s); w('t1.txt','ok    a\n'); w('verify.txt','ok    b\n'); w('contributions.txt','ok c\n')
    def all_pass():
        with contextlib.redirect_stdout(io.StringIO()): RF.tests(T_,T_+'c')
        return json.load(open(T_+'releases/9.9.9/tests.json'))['all_pass']
    assert not all_pass(); w('losses.json','[]'); assert all_pass(); w('losses.json','[{"loss":"x","reason":null}]'); assert not all_pass(); w('losses.json','[{"loss":"x","reason":"y"}]'); assert all_pass()
@test
def whatever_is_joined_leaves_its_old_identifier_in_redirects():
    reset(); build(); again(lambda d:(d.update(collectives=dict(a=dict(description_es='Cárcel de Toledo',type='office',level='background',source='s1'),b=dict(description_es='Cárceles, en Toledo',type='office',level='background',source='s1'))),d['events'].update(t2=dict({k:v for k,v in d['events']['trial'].items() if k!='id'},title_es='Causa de Inés')),d['persons'].update(j2=P('Pedro Juez','male')))); build()
    a,b=I('one','a','C'),I('one','b','C'); e,f=I('one','trial','E'),I('one','t2','E'); j,k=I('one','judge'),I('one','j2')
    look="import sys,json;sys.path.insert(0,sys.argv[1]);sys.path.append(sys.argv[2]);import export_public as X;print(X.make(sys.argv[2])[0]['tables/redirects.jsonl'])"
    def red(): r=subprocess.run([sys.executable,'-c',look,B+'/tools',B+'/generated/marginalia.sqlite'],capture_output=True,text=True); assert not r.returncode,r.stderr[-400:]; return {x['record_id']:x for x in map(json.loads,filter(None,r.stdout.splitlines()))}
    L=red(); assert {x['kind'] for x in L.values()}<={'person','place'} and L[j]==dict(record_id=j,person_id=j,entity_id=j,kind='person'),L
    dec(dict(id='c',type='same_collective',ids=[a,b],probability=97),dict(id='e',type='same_event',ids=[e,f],probability=97),dict(id='p',type='same_person',ids=[j,k],probability=97)); build(); L=red()
    for u,v,kind in((a,b,'collective'),(e,f,'event')):
        old=[x for x in(u,v) if x in L]; assert len(old)==1 and L[old[0]]==dict(record_id=old[0],entity_id=({u,v}-set(old)).pop(),kind=kind),L
    assert L[j]['person_id']==L[k]['person_id']==L[k]['entity_id'],L
@test
def two_folders_that_repeat_or_contradict_each_other_are_seen_before_the_build():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R); sys.path.append(K+'/tools'); import check_together as CT,collections as C_
    D=lambda:({},C_.defaultdict(set),C_.defaultdict(set)); v=dict(source='F-1',speaker='the clerk'); out=lambda *i:dict(texts=[dict(left_out=[dict(passages=list(i))])]); s=lambda *i,**k:dict(k,texts=[dict(passages=list(i))])
    def go(L,**k):
        T=D(); [CT.add(n,a,b,T) for n,a,b in L]; return CT.clashes(T,**k)
    fine=[('x',s('T-1',voices=[v]),out('T-2')),('y',s('T-3',voices=[dict(v,speaker='Ana')]),out('T-4'))]; assert go(fine)==([],[])
    bad=[('x',s('T-1',voices=[v]),out('T-2')),('y',s('T-2',voices=[v]),out('T-5')),('z',None,out('T-5'))]; E,A=go(bad); assert len(E)==3 and not A,E
    assert [len(z) for z in go(bad,only={'x'})]==[2,0] and [len(z) for z in go(bad,done={'x','y'})]==[1,2]
@test
def a_body_with_powers_and_no_description_is_seen_before_the_build():
    K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R)
    look="import sys,json;sys.path.insert(0,sys.argv[1]);sys.path.append(sys.argv[2]);import check_batch as C;p=[dict(institution=i) for i in('ours','kept','C-000000000000')];d=dict(batch='x-01',collectives={k:{} for k in('ours','kept')},institutions=[dict(collective='ours')],institution_powers=p,institution_acts=p[2:]);print(json.dumps([C.undescribed(d),C.undescribed(d,[dict(batch='x-01',institutions=[dict(collective='kept')]),dict(batch='x-02',institutions=[dict(collective='C-000000000000')])])]))"
    r=subprocess.run([sys.executable,'-c',look,K+'/tools',R+'/tools'],capture_output=True,text=True); assert not r.returncode,r.stderr[-400:]; a,b=json.loads(r.stdout); assert len(a)==2 and a[0].startswith('kept is in institution_powers and not') and 'institution_acts, institution_powers' in a[1] and b==[],(a,b)
@test
def a_sum_of_naples_in_several_coins_has_one_figure():
    from lib import parse_amount as A; import vocabulary as V; assert A('4 ducado 2 tarin 10 grano','NAP',V.UNITS)[:3]==A('4.5 ducado','NAP',V.UNITS)[:3]==(450,450,'grano') and A('4 ducado 2 tarin',None,V.UNITS)[0] is None
@test
def a_signature_in_a_new_batch_does_not_draw_a_statement_away_from_its_page():
    open(M+'/t/sig1.md','w').write('# One\n\nPRUEBA, Inquisición, leg. 1, f. 5: «Doctor Mendoza manda que Inés Prova quede presa en esta villa»\n')
    open(M+'/t/sig2.md','w').write('# Two\n\nPRUEBA, Inquisición, leg. 1, f. 90: «firmó el Doctor Mendoza»\n')
    s=dict(s1=S('PRUEBA, Inquisición, leg. 1','case_file','1604')); one=lambda n,r,f,w:batch(n,reports=[r],passages=[dict(source='s1',text=w,page=f['page'] or 'f. 7',words_by='document',read_from='image')],sources=s,persons=dict(x=P('Doctor Mendoza','male')),claims=[c('x','occupation','inquisidor',quote='Doctor Mendoza',**f)])
    at=lambda:{g:t for g,t in q("select c.batch,p.text from passage_links l join claims c on c.id=l.claim_id join passages p on p.id=l.passage_id where l.words='Doctor Mendoza'")}
    for f1,f2 in((dict(page='f. 5'),dict(page='f. 90')),(dict(page=None),dict(page=None))):
        reset(); build(); one('sig-01','t/sig1.md',f1,'Doctor Mendoza manda que Inés Prova quede presa en esta villa'); build(); before=at(); assert 'manda' in before['sig-01'],before
        one('sig-02','t/sig2.md',f2,'firmó el Doctor Mendoza'); build(); now=at(); assert now['sig-01']==before['sig-01'] and now['sig-02'].startswith('firmó'),now
@test
def english_from_the_translations_fills_only_what_is_empty_and_only_the_very_text():
    reset(); build(); again(lambda d:(d['persons']['ines'].update(summary_es='Tejedora de Granada.'),d['persons']['boy'].update(summary_es='Hijo de Inés.',summary_en='Son of Inés.',translation_status='reviewed'),d['persons']['judge'].update(summary_es='Juez de Toledo.')))
    put('data/translations/one.json',[dict(es='Tejedora de Granada.',en='A weaver from Granada.'),dict(es='Hijo de Inés.',en='WRONG'),dict(es='Juez de Toledo',en='WRONG'),dict(es='Proceso de Inés',en='Trial of Inés',status='machine')]); build()
    L={s:(a,b) for s,a,b in q('select summary_es,summary_en,translation_status from persons where summary_es is not null')}
    assert L['Tejedora de Granada.']==('A weaver from Granada.','machine') and L['Hijo de Inés.']==('Son of Inés.','reviewed') and L['Juez de Toledo.']==(None,None),L
    assert q("select title_en,translation_status from events where title_es='Proceso de Inés'")==[('Trial of Inés','machine')]
@test
def the_english_of_a_quotation_is_never_taken_for_a_text_of_ours():
    reset(); build(); again(lambda d:(d['persons']['ines'].update(summary_es='Tejedora.'),d['persons']['judge'].update(summary_es='Vino a Sevilla')))
    put('data/translations/one.json',[dict(es='Tejedora.',en='Weaver in Sevilla.')]); put('data/translations/quotes-one.json',[dict(es='Vino a Sevilla',en='Came to Sevilla'),dict(es='Tejedora.',en='A weaving woman.')]); build()
    assert q('select text_es,kind,text_en from translations order by 1,2')==[('Tejedora.','ours','Weaver in Seville.'),('Tejedora.','quotation','A weaving woman.'),('Vino a Sevilla','quotation','Came to Sevilla')],q('select * from translations')
    assert dict(q('select summary_es,summary_en from persons where summary_es<>"x"'))=={'Tejedora.':'Weaver in Seville.','Vino a Sevilla':None}
    r,_=export(); assert not r.returncode,r.stderr[-400:]
@test
def a_document_known_through_a_study_says_which():
    import validate as VA
    reset(); build(); again(lambda d:(d['sources'].update(st=dict(title='A study',type='article',method='study')),next(o for k,o in d['sources'].items() if k!='st').update(read_in=['st']))); build()
    assert q("select s.title from source_read_in r join sources s on s.id=r.read_in_source_id")==[('A study',)] and len(q('select 1 from source_read_in'))==1
    d=dict(schema=3,batch='x',study='none',created_on='2026-12-29',created_by='t',reports=['t/r.md'],sources=dict(a=dict(shelfmark='AHN, 1',type='letter',method='study'),b=dict(title='B',type='article',method='study')))
    E=lambda **x:(d['sources']['a'].update(x),VA.validate(d))[1]
    assert any('does not say which' in x for x in E()[1]); assert not any('read_in' in x for L in E(read_in=['b']) for x in L); assert any('another source' in x for x in E(read_in=['a'])[0]); assert any('is no source' in x for x in E(read_in=['zz'])[0])
@test
def our_english_says_places_as_the_map_does_and_leaves_names_and_quotations():
    import place_names as PN
    for a,b in(('Born in Sevilla, he went to Roma.','Born in Seville, he went to Rome.'),('Juana de Aragón lived in Aragón.','Juana de Aragón lived in Aragon.'),('The Audiencia de Sevilla wrote «in Sevilla».','The Audiencia de Sevilla wrote «in Sevilla».'),('The Spanish word for Roma people','The Spanish word for Roma people')): assert PN.names(a)==b,(PN.names(a),b)
    reset(); build(); again(lambda d:d['persons']['ines'].update(summary_es='Tejedora de Sevilla.',summary_en='A weaver from Sevilla.')); build()
    assert q("select summary_en from persons where summary_es='Tejedora de Sevilla.'")==[('A weaver from Seville.',)]

@test
def a_freedom_says_in_what_way_and_a_lawsuit_stays_one():
    import validate as VA
    reset(); build(); again(lambda d:next(iter(d['events'].values())).update(freedom='recognised')); build()
    assert ('recognised',) in q('select freedom from events'),q('select type,freedom from events')
    d=dict(schema=3,batch='x',study='none',created_on='2026-12-30',created_by='t',reports=['t/r.md'],sources=dict(a=dict(shelfmark='AHN, 1',type='letter',method='image')),events=dict(e=dict(title_es='El rey declara libre a Inés',description_es='La declara libre.',type='FREEDOM',date='1600',reality='established',level='main',source='a')))
    E=lambda **x:(d['events']['e'].update(x),VA.validate(d))[1]
    assert any('in what way' in x for x in E()[0]),E(); assert not any('in what way' in x for L in E(freedom='recognised') for x in L),E(); d['events']['e'].pop('freedom'); assert any('say in what way' in x for x in E(type='LAWSUIT')[1]),E()


if __name__=='__main__':
    bad=0; a=sys.argv[1] if len(sys.argv)>1 else ''; k,n=map(int,a.split('/')) if '/' in a else (0,0)
    for j,f in enumerate(T):
        if n and j%n!=k-1 or not n and a not in f.__name__: continue
        try: f(); print('ok   ',f.__name__.replace('_',' '),flush=True)
        except Exception as x: bad+=1; print('FAILS',f.__name__.replace('_',' '),'|',str(x)[-500:] if isinstance(x,AssertionError) else traceback.format_exc()[-300:],flush=True)
    shutil.rmtree(M,ignore_errors=True); print(f'{bad} fail' if bad else 'all pass'); sys.exit(bool(bad))
