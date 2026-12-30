#!/usr/bin/env python3
"""python3 tools/demo.py [folder of a contribution]
The whole road from a contribution to a public copy, in a temporary folder: checks the batch, builds a database that holds only it, exports it, does it all a second time, and compares both copies byte for byte.
Without a folder it takes contributions/example-area. It works with batches that define everything they mention: a batch that adds to people already in the database needs the working files, which are not public (see docs/BUILDING_A_RELEASE.md)."""
import sys,os,shutil,subprocess,tempfile,hashlib,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K=R+'/public-kit' if os.path.isdir(R+'/public-kit') else os.path.dirname(R)
def run(d,*a):
    r=subprocess.run([sys.executable,*a],cwd=d,capture_output=True,text=True,env=dict(os.environ,PROJECT_ROOT=os.path.dirname(d)))
    if r.returncode: sys.exit(f'{a[0]} stopped:\n'+(r.stdout+r.stderr)[-1500:])
    return r.stdout
def once(M,src,n):
    B=f'{M}/{n}/db'; x=os.path.basename(src.rstrip('/')); os.makedirs(B+'/data/batches'); os.makedirs(B+'/incoming'); os.makedirs(f'{M}/{n}/{x}')
    for f in('tools','schema'): shutil.copytree(f'{R}/{f}',f'{B}/{f}',ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy(R+'/data/places.json',B+'/data/')
    for f in glob.glob(src+'/*.md'): shutil.copy(f,f'{M}/{n}/{x}/')
    shutil.copy(f'{src}/{x}.json',B+'/incoming/')
    for f in('arguments','works','sayings','pass','sample'):   # each has a folder of its own, with the name of the contribution
        if os.path.exists(f'{src}/{f}.json'): g=f if f!='sample' else 'samples'; os.makedirs(f'{B}/data/{g}',exist_ok=True); shutil.copy(f'{src}/{f}.json',f'{B}/data/{g}/{x}.json')
    run(B,'tools/build.py','--incorporate'); run(B,'tools/build.py'); run(B,'tools/export_public.py',f'{M}/{n}/out')
    return {os.path.relpath(p,f'{M}/{n}/out'):hashlib.sha256(open(p,'rb').read()).hexdigest() for p in glob.glob(f'{M}/{n}/out/**/*',recursive=True) if os.path.isfile(p)}
def main(a):
    src=os.path.abspath(a[0] if a else K+'/contributions/example-area').rstrip('/'); M=tempfile.mkdtemp(prefix='demo-')
    try: x,y=once(M,src,'one'),once(M,src,'two')
    finally: shutil.rmtree(M,ignore_errors=True)
    d=[k for k in x if x[k]!=y.get(k)]; print(f'{len(x)} files built and exported twice: '+('the same bytes' if not d else f'{len(d)} DIFFER: {d[:5]}')); return bool(d)
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
