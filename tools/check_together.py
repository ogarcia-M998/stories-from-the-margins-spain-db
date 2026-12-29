#!/usr/bin/env python3
"""Checks that two contributions do not contradict or repeat each other.   python3 tools/check_together.py [contributions/<folder>…]
Each folder may be right by itself, and the build still stops when two of them are put together. This looks for that before:
  - a passage that is taken apart in one folder (sayings.json) and left out in another (pass.json), or left out in two
  - the same voice, side, person of a voice, profile, judgement, placed phrase or idea of a trait in the sayings.json of two folders
A clash between folders that are all in the database already was mended when they were loaded: it is only a note.
With folders, it says only what touches them; without, everything. check_sayings.py and check_pass.py ask it too, so nobody has to run it by hand."""
import sys,os,re,json,glob,copy,collections
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(HERE); sys.path.insert(0,HERE)
from sayings import letters
def keys(j):
    """-> what a sayings.json says once and nobody else may say again: (kind, key, how to call it)"""
    home=lambda x:x.get('source') or x.get('work')
    for x in j.get('voices') or []: yield 'voice',(home(x),x.get('speaker')),f'the voice "{x.get("speaker")}" of {home(x)}'
    for x in j.get('sides') or []: yield 'side',(home(x),x.get('speaker'),x.get('group')),f'the side of "{x.get("speaker")}" of {home(x)} for {x.get("group")}'
    for x in j.get('voice_people') or []: yield 'person',(home(x),x.get('speaker'),x.get('id')),f'{x.get("id")} as the voice "{x.get("speaker")}" of {home(x)}'
    for x in j.get('profiles') or []: yield 'profile',(x.get('character') or (home(x),x.get('speaker')),),f'the profile of {x.get("character") or chr(34)+str(x.get("speaker"))+chr(34)+" of "+str(home(x))}'
    for x in j.get('judgements') or []: yield 'judgement',(x.get('record'),letters(x.get('words')),x.get('matter')),f'the judgement of {x.get("matter")} of {x.get("record")}'
    for x in j.get('placed') or []: yield 'placed',(x.get('record'),letters(x.get('words')),x.get('group')),f'the phrase of {x.get("record")} under {x.get("group")}'
    for x in j.get('trait_ideas') or []: yield 'trait',(x.get('record'),x.get('words'),x.get('idea')),f'the idea "{x.get("idea")}" of {x.get("record")}'
def add(name,sayings,passes,T):
    """Puts what one folder says into T"""
    said,apart,out=T
    for kind,key,call in keys(sayings or {}): said.setdefault((kind,key),(call,set()))[1].add(name)
    for x in (sayings or {}).get('texts') or []:
        for i in (x.get('passages') or [])+(x.get('work_passages') or []): apart[i].add(name)
    for x in (passes or {}).get('texts') or []:
        for z in x.get('left_out') or []:
            for i in z.get('passages') or []: out[i].add(name)
def clashes(T,only=None,done=()):
    """-> (errors, notes), of the folders in only if it is given. done: the folders that are in the database"""
    said,apart,out=T; E=[]; A=[]; put=lambda L,m:(A if set(L)<=set(done) else E).append(m); mine=lambda L:only is None or bool(set(L)&set(only)); at=lambda L:', '.join(sorted(L))
    for call,L in said.values():
        if len(L)>1 and mine(L): put(L,f'{call} is in {len(L)} folders: {at(L)}. Keep it in one, and change it there with a correction')
    for i,L in out.items():
        if len(L)>1 and mine(L): put(L,f'the passage {i} is left out in {len(L)} folders: {at(L)}. Keep one')
        if apart.get(i) and mine(L|apart[i]): put(L|apart[i],f'the passage {i} is taken apart in {at(apart[i])} and left out in {at(L)}. If it was taken apart, take it off the list of what is left out')
    return sorted(E),sorted(A)
def loaded():
    """-> the batches that are already in the database, and since which release"""
    p=os.path.join(BASE,'contributions','LOADED.md')
    return dict(re.findall(r'^\| \[?`?([\w-]+)`?(?:\]\([^)]*\))? \| ([\d.]+) \|',open(p,encoding='utf-8').read(),re.M)) if os.path.exists(p) else {}
_all=[]
def everything(*folders):
    """What all the folders of contributions/ say, read once, and these folders too if they are somewhere else. The example is not data, and whoever copies it to begin is not repeating anything"""
    def read(d,f):
        try: j=json.load(open(os.path.join(d,f),encoding='utf-8')); return j if isinstance(j,dict) else None
        except (OSError,ValueError): return None   # its own check says what is wrong with it
    def put(d,T):
        try: add(os.path.basename(os.path.abspath(d)),read(d,'sayings.json'),read(d,'pass.json'),T)
        except (AttributeError,TypeError): pass   # badly made: its own check says it
    if not _all:
        T=({},collections.defaultdict(set),collections.defaultdict(set)); _all.append(T)
        for d in sorted(glob.glob(os.path.join(BASE,'contributions','*',''))):
            if os.path.basename(d[:-1])!='example-area': put(d,T)
    away=[f for f in folders if os.path.dirname(os.path.abspath(f))!=os.path.join(BASE,'contributions')]; T=copy.deepcopy(_all[0]) if away else _all[0]
    for f in away: put(f,T)
    return T
def of(folder):
    return clashes(everything(folder),{os.path.basename(os.path.abspath(folder))},loaded())
def main(a):
    if a and a[0].startswith('-'): print(__doc__); return 2
    E,A=clashes(everything(*a),{os.path.basename(os.path.abspath(f)) for f in a} if a else None,loaded())
    for n,L in(('ERROR ',E),('note  ',A)):
        for x in L: print('  '+n,x)
    print(f'{len(E)} clashes between folders, and {len(A)} between folders that are in the database already'); return int(bool(E))
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
