#!/usr/bin/env python3
"""Checks texts broken down into who says what.   python3 tools/check_sayings.py [--show] contributions/<folder> [another folder…]
It reads <folder>/sayings.json. docs/SAYINGS.md explains every field. It says whether the file is well formed, whether every quotation stands letter
by letter in its passage, and whether everything it points to is in the database. It cannot say whether a text was well understood.
A passage, a person, an event or a claim may also come in a batch of the same folder, and a literary work with its characters in works.json of
the same folder: use the identifiers that python3 tools/check_pass.py --ids contributions/<folder> prints. A voice or a
judgement may also be about a text broken down in another folder of contributions/ that is not in the database yet. --show prints each text in plain lines, to compare it with the words."""
import sys,os,json,glob,copy,sqlite3,functools
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
from lib import hid,source_key,IDS
import find,sayings as SY,passages as PS,stamp as ST
def waiting(batch,passages,_read={}):
    """What the other folders of contributions/ say of texts of documents, which this copy of the database may not have yet.  -> ({(document, who speaks)}, {SC-…})"""
    if not _read:
        for f in glob.glob(os.path.join(BASE,'contributions','*','sayings.json')):
            try: d=json.load(open(f,encoding='utf-8')); _read[d['batch']]=d.get('texts') or []
            except (OSError,ValueError,KeyError,TypeError): continue   # its own check says what is wrong with it
    who=set(); ids=set()
    for b,texts in _read.items():
        if b==batch: continue
        for x in texts:
            home=next((passages[i][0] for i in x.get('passages') or [] if i in passages),None)
            for y in x.get('sayings') or []:
                R=y.get('roles') or []; said=[r['who'] for r in R if r['role']=='speaker'] or [r['who'] for r in R if r['role']=='writer']
                if home and said: who.add((home,'; '.join(said)))
            ids|={hid('SC',b,x['key'],s['key']) for s in x.get('stances') or [] if 'key' in s}
    return who,ids
@functools.lru_cache(None)
def words_kept():
    """The passages of the documents and of the works, read once for all the files of a run"""
    return {r['id']:(r['source_id'],r['text']) for r in find.q('SELECT id,source_id,text FROM passages')},{r['id']:(r['edition_id'],r['text']) for r in find.q('SELECT id,edition_id,text FROM work_passages')}
def check(folder):
    """-> (errors, notes, tables, the file)"""
    p=folder if folder.endswith('.json') else os.path.join(folder,'sayings.json')
    try: j=json.load(open(p,encoding='utf-8'))
    except (OSError,ValueError) as x: return [f'{p}: {x}'],[],None,None
    P,Q=map(dict,words_kept()); E=[]
    for i in Q: P.pop(i,None)   # the words of a work are among the passages too: here they belong to its edition
    fresh=set()   # people, events, bodies and claims of a batch that waits in the same folder: they have no identifier yet, and these are the ones they will be given
    for f in glob.glob(os.path.join(os.path.dirname(p),'*.json')):   # what waits in the same folder
        d=json.load(open(f,encoding='utf-8'))
        if not isinstance(d,dict) or not isinstance(d.get('sources'),dict): continue
        w=copy.deepcopy(d); ST.stamp(w,set(),{},{}); fresh|={o['id'] for z in IDS.values() for o in (w.get(z) or {}).values()}|{h['id'] for h in w.get('claims') or []}
        for x in d.get('passages') or []:
            o=d['sources'].get(x.get('source')) or {}; s=o.get('id') or (o and hid('F',source_key(o)))   # a new document has no identifier yet: this is the one it will be given
            if s: t=PS.clean(x['text']); P[hid('T',s,t)]=(s,t)
    here=os.path.join(os.path.dirname(p),'works.json'); W={}   # a literary work that waits in the same folder, with the identifiers that it will be given
    if os.path.exists(here):
        import check_works
        try: W=check_works.rows(here)
        except (KeyError,TypeError,ValueError) as x: E.append(f'works.json cannot be read: {x}. Check it first with tools/check_works.py')
    new=lambda k:W.get(k) or []; Q.update({r['id']:(r['edition'],r['text']) for r in new('work_passages')})
    two=lambda s,*more:{**{r[0]:r[1] for r in find.q(s)},**{r['id']:r[more[1]] for r in (new(more[0]) if more else [])}}
    ch=two('SELECT id,work_id FROM characters','characters','work'); of_work=two('SELECT id,work_id FROM work_editions','work_editions','work')
    ids=find.identifiers()|set(ch)|fresh; there=lambda i:i if i in ids else None
    shown=[dict(r) for r in find.q('SELECT id,passage_id,words,attributes FROM portrayals')]; have={r['id'] for r in shown}; shown+=[dict(id=r['id'],passage_id=r['passage'],words=r['words'],attributes=r['attributes']) for r in new('portrayals') if r['id'] not in have]
    old=SY.kept(P,Q,find.q('SELECT id,source_id,words FROM arguments'),shown)
    old['traits']=SY.traits([dict(r) for r in find.q('SELECT claim_id,event_id,argument_id,words FROM group_attributes')],shown)
    T,e,A=SY.rows_of(j,there,P,Q,there,old); E+=e
    if T['phrase_groups']: E+=SY.misplaced(T,{(a['id'],a['words']) for a in T['stances']}|{(r['id'],r['words']) for r in find.q('SELECT id,words FROM stances')},old['traits'])
    if T['voice_people'] or T['profiles'] or T['judgements']:
        key=lambda r:r.get('id') or (r['voice_id'],r['who_id'])
        def has(t): own={key(r) for r in T[t]}; return [dict(r,batch='the database') for r in map(dict,find.q(f'SELECT * FROM {t}')) if key(r) not in own] if find.q(f"SELECT 1 FROM sqlite_master WHERE name='{t}'") else []   # a table may be newer than this copy, and this file may already be in it
        V_={r['id']:r for r in has('voices')+T['voices']}; ties=has('voice_people')+T['voice_people']
        now=dict(map(tuple,find.q(find.REDIRECTS))); mine={(r['voice_id'],now.get(r['who_id'],r['who_id'])):r['who_id'] for r in T['voice_people']}
        ties=[r for r in ties if r in T['voice_people'] or mine.get((r['voice_id'],r['who_id'])) in (None,r['who_id'])]   # a person who was joined to another after this file was written is still one person
        E+=SY.nobody(ties,{i:r['work_id'] for i,r in V_.items()},ch)
        E+=SY.unfounded(T['profiles'],T['judgements'],dict(old,voices={i:r['source_id'] or r['work_id'] for i,r in V_.items()},joined={r['voice_id']:r['who_id'] for r in ties if r['how']=='is'},characters=ch,read=two('SELECT id,read FROM works','works','read'),sexes=two('SELECT id,sex FROM persons'),
            said=SY.passages_of(P,Q,of_work),stances={r[0] for r in find.q('SELECT id FROM stances')}|{a['id'] for a in T['stances']}|waiting(j.get('batch'),P)[1],portrayals={r['id'] for r in shown}))
    if T['voice_sides']: E+=SY.lost_sides(T['voice_sides'],{r['id'] for r in T['voices']}|{r[0] for r in find.q('SELECT id FROM voices')})
    try: judged={tuple(r) for r in find.q('SELECT voice_id,group_code FROM voice_sides')}
    except sqlite3.OperationalError: judged=set()   # a copy older than this table
    for h,s,L in SY.many_sided(T,of_work,judged): A.append(f'"{s}" in {h} speaks of {", ".join(L)}. On which side is this voice for each of them? One row of "sides" for each group')
    S_={s['id']:s for s in T['statements']}; put={(r['record_id'],r['words']) for r in T['phrase_groups']}|{(r[0],r[1]) for r in find.q('SELECT record_id,words FROM phrase_groups')}
    for a in T['stances']:   # the words name a group and may speak of one person: "Juan Perez su esclavo"
        s=S_.get(a['statement_id']) or {}
        if s.get('subject_group') and s.get('ideas') and (a['id'],a['words']) not in put: A.append(f'does this phrase speak of the group, of these people or of one person? In "placed": '+json.dumps(dict(record=a['id'],words=a['words'],group=s['subject_group'],about='group | these | person'),ensure_ascii=False))
    if T['voices']:
        works=of_work; rows=lambda t:[dict(r) for r in find.q(f'SELECT * FROM {t}')]
        known=SY.speakers(T,works)|SY.speakers({t:rows(t) for t in('saying_texts','sayings','saying_roles')},works)|SY.tellers(rows('group_attributes'),[dict(r) for r in find.q('SELECT p.*,h.name FROM portrayals p LEFT JOIN characters h ON h.id=p.speaker_id')]+[dict(r,work_id=r['work'],name=next((c['name'] for c in new('characters') if c['id']==r['speaker']),None)) for r in new('portrayals')])|waiting(j.get('batch'),P)[0]
        E+=[f'nobody called "{r["speaker"]}" speaks in {r["source_id"] or r["work_id"]}' for r in T['voices'] if (r['source_id'] or r['work_id'],r['speaker']) not in known]
    for r in j.get('reports') or []:
        if not os.path.isfile(os.path.join(BASE,'contributions',str(r))): E.append(f'the report {r} is not there')
    if os.path.basename(p)=='sayings.json' and j.get('batch')!=os.path.basename(os.path.dirname(os.path.abspath(p))): E.append('"batch" is the name of the folder')
    if os.path.basename(p)=='sayings.json': import check_together; e,n=check_together.of(os.path.dirname(os.path.abspath(p))); E+=e; A+=n   # another folder may say the same, or the contrary
    return E,A,T,j
def show(T):
    S={s['id']:s for s in SY.join([T])['statements']}; say={y['id']:y for y in T['sayings']}; mark={}; also={}
    for r in T['stance_records']: also.setdefault(r['stance_id'],[]).append(f'{r["how"]} {r["record_id"]}')
    for m in T['stance_markers']: mark.setdefault(m['stance_id'],[]).append(f'{m["effect"]} «{m["words"]}»'+(' (?)' if m['reach']=='open' else ''))
    who=lambda y,r='speaker':', '.join(x['who'] for x in T['saying_roles'] if x['saying_id']==y and x['role']==r)
    def plain(i,no=False):
        if not i: return '?'
        s=S[i]
        if s['kind']=='link': return f'[{plain(s["from_id"],s["from_denied"])}] {s["relation"]} [{plain(s["to_id"],s["to_denied"])}]'
        end=lambda e:s.get(e) or (s.get(e+'_statement_id') and f'({plain(s[e+"_statement_id"])})') or ''
        return ('NOT: ' if no else '')+' '.join(x for x in(end('subject'),{'none':''}.get(s['norm'],s['norm']),s['relation'],end('object')) if x)+(' {'+', '.join(f'{k}: {v}' for k,v in s['pieces'].items())+'}' if s['pieces'] else '')
    for t in T['saying_texts']:
        print(f'\n{t["id"]}  {t["source_id"] or t["edition_id"]}')
        for y in T['sayings']:
            if y['text_id']!=t['id']: continue
            to=who(y['id'],'addressee'); up=y['inside_id']; print(f'  {who(y["id"]) or who(y["id"],"writer") or who(y["id"],"composer")} {y["force"]}'+(f' to {to}' if to else '')+(f' (told by {who(up) or who(up,"writer")})' if up else '')+(f'   answers «{(say[y["answers_id"]]["words"] or "")[:60]}»' if y['answers_id'] else ''))
            for a in T['stances']:
                if a['saying_id']==y['id']: s=S[a['statement_id']]; print(f'    {a["stance"]:<11} {plain(s["id"])}   '+' '.join(x for x in(s['kind'],s.get('holds'),s.get('amount') if s.get('amount')!='none' else '') if x)+f'   «{a["words"]}»'+(f'   {"; ".join(mark[a["id"]])}' if a['id'] in mark else '')+(f'   = {", ".join(also[a["id"]])}' if a['id'] in also else ''))
        for r in T['interpretations']:
            if r['text_id']==t['id']: print(f'    READER ({r["sure"]}) {r["says_en"]}'+(f' [{r["response"]}{" ("+", ".join(r["accepts_how"])+")" if r["accepts_how"] else ""}: {r["rule_en"]}]' if r['response'] else ''))
        for r in T['question_replies']:
            if r['text_id']==t['id']: print(f'    QUESTION {"«"+(say[r["question_id"]]["words"] or "")[:60]+"»" if r["question_id"] else "not written: "+r["asked_en"]+", asked of "+r["asked"]}: {r["met"]}'+(f', by «{(say[r["answer_id"]]["words"] or "")[:60]}»' if r['answer_id'] else '')+(f' (the text: «{r["words"]}»)' if r['told_by']=='text' else ' (seen by the reader)'))
        for r in T['unknowns']:
            if r['text_id']==t['id']: print(f'    UNKNOWN ({r["mark"]}) {r["what_en"]}')
if __name__=='__main__':
    F=[a for a in sys.argv[1:] if a!='--show']
    if not F: sys.exit(__doc__)
    bad=0
    for f in F:
        E,A,T,j=check(f); bad+=len(E); print(f)
        for e in E: print('  ERROR ',e)
        for a in A: print('  note  ',a)
        if T and not E:
            print('  '+', '.join(f'{len(v)} {k}' for k,v in T.items()))
            if '--show' in sys.argv: show(T)
        print(f'  {len(E)} errors, {len(A)} notes')
    sys.exit(1 if bad else 0)
