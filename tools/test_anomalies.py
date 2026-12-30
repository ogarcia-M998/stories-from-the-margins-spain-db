#!/usr/bin/env python3
"""python3 tools/test_anomalies.py   Puts one contradiction of each kind in a copy of the database, in memory, and says whether anomalies.py finds it.
A kind with no cases may mean that there are none, or that the search does not work. This tells the two apart."""
import sys,os,sqlite3
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import find as F, anomalies
def copy():
    F.db(); c=sqlite3.connect(':memory:'); F.db().backup(c); c.row_factory=sqlite3.Row; return c
def add(c,table,**x): c.execute(f"INSERT INTO {table} ({','.join(x)}) VALUES ({','.join('?'*len(x))})",list(x.values()))
def person(c,i,**x):
    t='actors' if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='actors'").fetchone() else 'persons'   # up to 6.0.96 people had a table of their own
    must={r[1]:'' if 'CHAR' in (r[2] or '').upper() or 'TEXT' in (r[2] or '').upper() else 0 for r in c.execute(f'PRAGMA table_info({t})') if r[3] and r[4] is None}
    add(c,t,**{**must,**({'kind':'person'} if t=='actors' else {}),'id':i,'name':i,'label':i,**x}); add(c,'entities',id=i,kind='person',label=i)
def event(c,i,**x):
    must={r[1]:'' if 'TEXT' in (r[2] or '').upper() else 0 for r in c.execute('PRAGMA table_info(events)') if r[3] and r[4] is None}
    add(c,'events',**{**must,'id':i,'title_es':i,'date_text':'x','standing':1,**x}); add(c,'entities',id=i,kind='event',label=i)
N=[0]
def claim(c,s,q,**x):
    N[0]+=1; must={r[1]:'' if 'TEXT' in (r[2] or '').upper() else 0 for r in c.execute('PRAGMA table_info(claims)') if r[3] and r[4] is None}
    i=f'H-test{N[0]}'; add(c,'claims',**{**must,'id':i,'subject':s,'predicate':q,'standing':1,'status':'current','made_by':'reader','method':'image',**x}); return i
def main():
    c=copy(); c.execute('PRAGMA foreign_keys=OFF'); c.execute('PRAGMA ignore_check_constraints=ON')
    person(c,'P-dead',death_to='1600-12-31'); person(c,'P-young',birth_from='1650-01-01',birth_to='1650-12-31'); event(c,'E-1620',date_from='1620-01-01',date_to='1620-12-31',date_end_to=None); event(c,'E-1700',date_from='1700-01-01',date_to='1700-12-31')
    claim(c,'P-dead','takes_part_in',object='E-1620',value='witness'); claim(c,'P-young','takes_part_in',object='E-1620',value='accused')
    person(c,'P-long'); claim(c,'P-long','occupation',value='x',date_from='1500-01-01',date_to='1500-12-31'); claim(c,'P-long','occupation',value='x',date_from='1620-01-01',date_to='1620-12-31')
    person(c,'P-ages',birth_basis='computed_ages_disagree',birth_from='1600-01-01',birth_to='1620-01-01')
    person(c,'P-child',birth_from='1655-01-01',birth_to='1655-12-31'); claim(c,'P-young','mother_of',object='P-child',basis='written'); claim(c,'P-child','spouse_of',object='P-young')
    claim(c,'E-1620','responds_to',object='E-1700')
    person(c,'P-far'); [add(c,'stops',**{**{r[1]:0 for r in c.execute('PRAGMA table_info(stops)') if r[3] and r[4] is None},'who_id':'P-far','who_kind':'person','position':n,'was_there':'stated','stands':1,'date_from':f'1600-01-0{n}','date_to':f'1600-01-0{n}','lat':lat,'lon':-3,'place':str(lat),'claim_id':f'H-far{n}'}) for n,lat in ((1,36),(2,43))]
    person(c,'P-a'); person(c,'P-b'); claim(c,'P-a','father_of',object='P-b'); claim(c,'P-b','father_of',object='P-a')
    k=claim(c,'P-a','takes_part_in',object='E-1700',value='accused'); add(c,'outcomes',claim_id=k,code='acquitted',derived=0); add(c,'penalties',claim_id=k,kind='galleys',state='ordered',derived=0,joint=0)
    person(c,'P-m',sex='male'); person(c,'P-f',sex='female'); claim(c,'P-m','possibly_same',object='P-f',probability=90,arguments='["x"]')
    person(c,'P-son'); [(person(c,f'P-father{n}'),claim(c,f'P-father{n}','father_of',object='P-son',basis='written')) for n in (1,2)]
    person(c,'P-guess',label='Zacarías'); claim(c,'P-guess','father_of',object='P-son',basis='inferred',probability=80)
    person(c,'P-two'); person(c,'P-w',label='Tomás'); person(c,'P-t',label='Tomás Gil'); claim(c,'P-w','father_of',object='P-two',basis='written'); claim(c,'P-t','father_of',object='P-two',basis='inferred')
    claim(c,'P-m','group',value='COM.GITANO',stance='affirms',voice='ours'); claim(c,'P-m','group',value='COM.GITANO',stance='denies',voice='period')
    event(c,'E-versions',date_disputed=1); event(c,'E-study',reality='established',method='study'); person(c,'P-said',death_basis='alleged'); claim(c,'P-m','was_in',value='x',method='search'); claim(c,'P-m','was_in',value='x',evidence='transcribed')
    add(c,'unverified_quotes',claim_id=k,why='in_the_row_of_another_source')
    WANT=dict(act_after_death='P-dead',act_before_birth='P-young',life_too_long='P-long',ages_disagree='P-ages',parent_out_of_age='P-young',two_ties_at_once='P-young',effect_before_cause='E-1620',far_apart_at_once='P-far',parentage_circle='P-a',acquitted_and_punished='P-a',maybe_same_but_different='P-m',two_parents_written='P-son',name_given_and_denied='P-m',event_versions_differ='E-versions',proposed_parent_beside_another='P-son',parent_entered_twice='P-two',estimate_without_reasons='P-guess',group_only_from_us='P-m',established_second_hand='E-study',death_not_stated='P-said',only_a_search_result='P-m',words_not_of_the_document='P-m',quotation_of_another_document=k)
    bad=0
    for x in anomalies.find(c):
        w=WANT.get(x['kind']); ok=w is not None and w in {y['id'] for y in x['cases']}; bad+=not ok; print('ok   ' if ok else 'FAILS',x['kind'],'' if ok else f'did not find {w}')
    gone=[k for k in anomalies.reviewed() if k[0] not in WANT]; bad+=len(gone); [print('FAILS',k,'a review of a kind that does not exist') for k in gone]
    sys.exit(bool(bad))
if __name__=='__main__': main()
