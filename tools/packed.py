"""The published database, wherever this copy keeps it: data/marginalia-public.sqlite.xz, or .gz as releases up to 6.0.89 have it. If neither is there, it is made from data/tables/ with the program of pipeline/.
  python3 tools/packed.py                       writes data/marginalia-public.sqlite, ready to open
  python3 tools/packed.py pack <file.sqlite>    writes <file.sqlite>.xz, always with the same bytes for the same file and version of liblzma
Needs only Python 3.9 or later."""
import sys,os,gzip,lzma,json,hashlib,tempfile,shutil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAME='data/marginalia-public.sqlite'; NAMES=(NAME+'.xz',NAME+'.gz')
XZ=dict(format=lzma.FORMAT_XZ,check=lzma.CHECK_CRC64,preset=9)   # fixed here, so that the same file always gives the same bytes; no name and no date go in
def pack(raw): return lzma.compress(raw,**XZ)
def unpack(b): return lzma.decompress(b) if b[:6]==b'\xfd7zXZ\0' else gzip.decompress(b)
def where(R=R): return next((n for n in NAMES if os.path.exists(os.path.join(R,n))),None)
def tables(R=R):
    """{table: its rows, as text}, from data/tables/. A long table is in several files, claims.1.jsonl, claims.2.jsonl…: one after another they are the table"""
    d=os.path.join(R,'data/tables'); F={}
    for f in sorted(os.listdir(d)):
        if f.endswith('.jsonl'):
            with open(os.path.join(d,f),encoding='utf-8') as x: t=f.split('.')[0]; F[t]=F.get(t,'')+x.read()
    return F
def build(R=R):
    """the same file, made again from data/tables/"""
    F={f'tables/{t}.jsonl':b for t,b in tables(R).items()}
    sys.path.insert(0,os.path.join(R,'pipeline/tools')); sys.dont_write_bytecode=True; import export_public
    t=tempfile.mkdtemp(prefix='packed-')
    try:
        export_public.database(t+'/a.sqlite',F)
        with open(t+'/a.sqlite','rb') as x: raw=x.read()
    finally: shutil.rmtree(t,ignore_errors=True)
    try:
        with open(os.path.join(R,'data/manifest.json'),encoding='utf-8') as x: want=json.load(x)['sqlite_sha256']
        if hashlib.sha256(raw).hexdigest()!=want: print('note: made from data/tables/. The bytes are not those of the manifest, because the version of SQLite is another; python3 tools/verify_release.py --full compares the content',file=sys.stderr)
    except (OSError,KeyError): pass
    return raw
def content(R=R):
    n=where(R)
    if not n: return build(R)
    with open(os.path.join(R,n),'rb') as f: return unpack(f.read())
def main(a):
    if not a:
        with open(os.path.join(R,NAME),'wb') as f: f.write(content())
        print(NAME); return 0
    if len(a)==2 and a[0]=='pack':
        with open(a[1],'rb') as f: b=pack(f.read())
        with open(a[1]+'.xz','wb') as f: f.write(b)
        print(a[1]+'.xz',len(b)); return 0
    print(__doc__); return 2
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
