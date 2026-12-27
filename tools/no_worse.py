#!/usr/bin/env python3
"""Says whether a change makes the repository poorer.   python3 tools/no_worse.py [base, by default origin/main]
It compares the files here with those of another commit. The rule is in AGENTS.md: what is here may be corrected, completed and made clearer, never lost, cut or blurred.
  data/           no identifier may vanish (joined people stay in redirects), no field that had something may be left empty, no text may lose more than a fifth of its length, nothing may rest on a
                  weaker reading than before, no charge, outcome, penalty, harm, sum, effect or name may be dropped, and no code of what a claim says (stance, force, speaker,
                  reasons, object) may change without a correction that says so. Nothing may move more than 40 km to another place without one
  contributions/  no file may vanish and no batch may lose entries
  docs, prompts   no file may vanish or lose more than a fifth of its words
It cannot tell whether a new text is truer than the old one. That is for whoever reviews. Each line it prints must be put right, or explained in the pull request."""
import sys,os,subprocess,json,gzip,sqlite3,tempfile,math
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RANK=dict(image=5,blind_rereading=5,htr=4,ocr=4,study=3,catalogue=2,index=2,search=1)   # how near to the document
TEXTS={'persons':('name','label','summary_es','life_story_es','summary_en','life_story_en','not_to_confuse_with'),'events':('title_es','description_es','title_en','description_en'),'claims':('value','term'),'sources':('shelfmark','title'),'passages':('text',),'collectives':('description_es',)}
FIELDS={'persons':('sex','birth_from','death_from'),'events':('date_from','place_id','source_id','page'),'claims':('object','date_from','place_id','source_id','page','speaker'),'sources':('url','pares_id','date'),'passages':('source_id',),'collectives':('place_id',)}
def git(*a,text=True):
    r=subprocess.run(['git','-C',B,*a],capture_output=True,text=text); return r.stdout if not r.returncode else None
def shorter(a,b): return bool(a) and len(str(b or ''))<min(0.8*len(str(a)),len(str(a))-40)
# What a claim or an event SAYS, in codes. If one of these changes, the table corrections must say so: a wrong code misleads as much as a lost one
SAYS={'claims':('subject','predicate','object','value','stance','modality','speaker','grounds','basis','on_behalf_of','heard_from','said_in','decided_by','alternative_reading'),'event_impacts':('group_code','domain','direction','mechanism','grounds','speaker'),'persons':('sex',),'events':('type','reality'),'passages':('text','words_by')}
# Tables whose rows hang from something: {table: (owner, what tells one row from another)}. No owner may have fewer rows than before
HANGS={'names':('person_id','wording'),'versions':('entity_id',None),'event_impacts':('event_id',None),'claim_links':('claim_id','relation'),'place_readings':('claim_id','place_text'),'money':('claim_id','kind'),'measures':('claim_id','aspect'),'claim_codes':('claim_id','code'),'offences':('claim_id','code'),'outcomes':('claim_id','code'),'penalties':('claim_id','kind'),'harms':('claim_id','code'),'source_remarks':('source_id','kind'),'primary_sources':('source_id',None),'passage_locations':('passage_id',None),'readings':('source_id',None),'hypothesis_evidence':('hypothesis_id',None),'novelty':('about',None),'event_groups':('event_id','group_code'),'claim_trades':('claim_id','code')}
WHOLE=('records','collectives','groups','vocabulary','places','place_wordings','corrections','discarded','searches','rules_invoked','place_names','place_relations','institutions','institution_names','institution_relations','institution_powers','institution_acts','source_makers','group_bases','group_consequences','group_attributes','basis_readings','saying_texts','sayings','statements','stances','stance_records','stance_markers','idea_words','trait_ideas','interpretations','question_replies','voices','voice_people','profiles','judgements','phrase_groups','unknowns','leads','hypotheses','batches','decisions','passage_links','stops','route_steps','event_sizes','cases','by_sex_and_group','group_counts')   # these may not shrink by more than one row in a hundred, and the lists of our own work by none
NEVER=('corrections','searches','rules_invoked','place_names','place_relations','institutions','institution_names','institution_relations','institution_powers','institution_acts','source_makers','group_bases','group_consequences','group_attributes','basis_readings','saying_texts','sayings','stances','interpretations','question_replies','voices','voice_people','profiles','judgements','phrase_groups','leads','hypotheses','batches','decisions','groups','vocabulary','discarded')
def compare(old,new):
    """-> list of losses between two copies of the database"""
    import collections
    bad=[]; cols=lambda c,t:[r[1] for r in c.execute(f'PRAGMA table_info({t})')]; both=lambda t:[x for x in cols(old,t) if x in cols(new,t)]
    moved=dict(new.execute('SELECT record_id,person_id FROM redirects')) if cols(new,'redirects') else {}; told=collections.defaultdict(set)
    if cols(new,'corrections'):
        was=set(old.execute('SELECT about,what,after FROM corrections')) if cols(old,'corrections') else set()
        for a,w,z in new.execute('SELECT about,what,after FROM corrections'):
            if (a,w,z) not in was: told[a].add(w)   # only what this change itself explains
    put_aside={r[0] for r in new.execute("SELECT id FROM claims WHERE COALESCE(standing,1)=0")} if 'standing' in cols(new,'claims') else set(); subject={}
    if both('claims'): subject=dict(old.execute('SELECT id,subject FROM claims'))
    for t in dict.fromkeys(list(TEXTS)+list(SAYS)):
        if not both(t): continue
        says=SAYS.get(t,()); k=['id']+[x for x in dict.fromkeys(TEXTS.get(t,())+FIELDS.get(t,())+says+('method',)) if x in both(t)]
        A={r[0]:dict(zip(k,r)) for r in old.execute(f'SELECT {",".join(k)} FROM {t}')}; Z={r[0]:dict(zip(k,r)) for r in new.execute(f'SELECT {",".join(k)} FROM {t}')}
        for i,a in A.items():
            z=Z.get(i)
            if not z:
                if i in moved or t=='event_impacts' and 'impacts' in told[(old.execute('SELECT event_id FROM event_impacts WHERE id=?',(i,)).fetchone() or [None])[0]]: continue   # an effect that no source says may go, when a correction of that event says why
                bad.append(f'{t}: {i} is gone')
                continue
            for f in k[1:]:
                if f=='method':
                    if RANK.get(z[f],0)<RANK.get(a[f],0): bad.append(f'{i}: it rested on {a[f]} and now on {z[f]}')
                elif a[f] not in(None,'') and z[f] in(None,'') and f not in told[i]: bad.append(f'{i}: {f} was "{str(a[f])[:60]}" and is empty')
                elif f=='label' and not a.get('name') and z.get('name') and str(a[f]).strip('[]') in str(z.get('not_to_confuse_with') or ''): pass   # a person without a name has got one, and the old description is kept
                elif f in TEXTS.get(t,()) and shorter(a[f],z[f]): bad.append(f'{i}: {f} went from {len(str(a[f]))} to {len(str(z[f]))} letters')
                elif f in says and a[f]!=z[f] and a[f] not in(None,'','unknown') and moved.get(a[f])!=z[f] and not told[i] and not told[subject.get(i)]: bad.append(f'{i}: {f} was "{str(a[f])[:40]}" and is "{str(z[f])[:40]}", and no correction says so')
    if both('places') and both('events') and both('claims'):   # the same name may be two places far apart: nothing goes from one to the other in silence
        at={**{r[0]:r for r in old.execute('SELECT id,lat,lon FROM places')},**{r[0]:r for r in new.execute('SELECT id,lat,lon FROM places')}}
        for t in('events','claims'):
            A=dict(old.execute(f'SELECT id,place_id FROM {t} WHERE place_id IS NOT NULL'))
            for i,z in new.execute(f'SELECT id,place_id FROM {t} WHERE place_id IS NOT NULL'):
                a=A.get(i,z)
                if a!=z and a in at and z in at and None not in at[a]+at[z] and math.hypot((at[a][1]-at[z][1])*111,(at[a][2]-at[z][2])*85)>40 and not told[i] and not told[subject.get(i)]: bad.append(f'{i}: it was at {a} and is at {z}, more than 40 km away, and no correction says so')
    for t,(who,what) in HANGS.items():
        if who not in both(t): 
            if cols(old,t): bad.append(f'the table {t} is gone')
            continue
        q=f'SELECT {who},{what or "NULL"} FROM {t} WHERE {who} IS NOT NULL'; A=collections.Counter((moved.get(a,a),b) for a,b in old.execute(q)); Z=collections.Counter((moved.get(a,a),b) for a,b in new.execute(q)); n=0
        for (i,b),m in A.items():
            z=Z.get((i,b),0)
            if z<m and not told[i] and not told[subject.get(i)] and i not in put_aside: bad.append(f'{t}: {i} had {m}{" «"+str(b)[:40]+"»" if b else ""} and has {z}')
    for t in WHOLE:
        if not cols(old,t): continue
        a=old.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]; z=new.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0] if cols(new,t) else 0
        if z<a and (t in NEVER or z<0.99*a): bad.append(f'the table {t} went from {a} to {z} rows')
    return bad
def database(raw):
    f=tempfile.NamedTemporaryFile(suffix='.sqlite',delete=False); f.write(gzip.decompress(raw)); f.close(); return sqlite3.connect(f.name),f.name
def entries(t):
    try: d=json.loads(t)
    except ValueError: return {}
    return {k:len(v) for k,v in d.items() if isinstance(v,(list,dict))} if isinstance(d,dict) else {}
def main(base='origin/main'):
    names=git('ls-tree','-r','--name-only',base)
    if names is None: print(f'{base} is not here. Bring it with: git fetch origin main'); return 2
    bad=[]; gz='data/marginalia-public.sqlite.gz'; read=lambda p:open(os.path.join(B,p),encoding='utf-8').read()
    for p in names.splitlines():
        watched=p.endswith('.md') or p.startswith(('contributions/','docs/','prompts/','tools/'))
        if not os.path.exists(os.path.join(B,p)):
            if watched or p.startswith('data/'): bad.append(f'{p} is gone')
        elif watched and p.endswith(('.md','.json')):
            a,z=git('show',f'{base}:{p}'),read(p)
            if a==z: continue
            if p.endswith('.md') and len(z.split())<0.8*len(a.split()): bad.append(f'{p} went from {len(a.split())} to {len(z.split())} words')
            if p.endswith('.json') and p.startswith('contributions/'): bad+=[f'{p}: {k} went from {n} to {entries(z).get(k,0)} entries' for k,n in entries(a).items() if entries(z).get(k,0)<n]
    raw=git('show',f'{base}:{gz}',text=False); now=open(os.path.join(B,gz),'rb').read()
    if raw and raw!=now:
        (o,x),(n,y)=database(raw),database(now); bad+=compare(o,n); o.close(); n.close(); os.remove(x); os.remove(y); print('data/ has changed: only the program that makes the releases may do that')
    for x in bad: print('  POORER',x)
    print(f'{len(bad)} losses against {base}'); return int(bool(bad))
if __name__=='__main__': sys.exit(main(*sys.argv[1:2]))
