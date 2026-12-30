import csv,hashlib,re,json,collections,sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
SEED='Toledo-2026-12-30|'; SIZE=353
B=[(23,'Bigamy'),(31,'Blasphemy'),(69,'Indecency'),(76,'Forgers'),(79,'Abetting'),(82,'Sorcery'),(98,'Heresy (illuminists, Lutherans and others)'),(113,'False visionaries'),(116,'Obstructing the Inquisition'),(119,'Unfit for office'),(121,'Insults to the Inquisition'),(128,'Posing as officials'),(130,'Judaizing'),(190,'Forbidden books'),(191,'Moriscos'),(199,'Scandalous words'),(212,'Perjury'),(213,'Erroneous propositions'),(217,'Scandalous propositions'),(221,'Heretical propositions'),(224,'Married clergy'),(225,'Sacrilege'),(227,'Soliciting in confession'),(234,'Various')]
STRAY=json.load(open(D+'strays.json')) if os.path.exists(D+'strays.json') else {}
OUT={'INQUISICIÓN,233,Exp.12','INQUISICIÓN,233,Exp.13','INQUISICIÓN,233,Exp.14'}
def load():
    R=[]
    for l in open(D+'pares-list-2026-12-30.tsv',encoding='utf8'):
        i,t,d,s,im,lv=l.rstrip('\n').split('\t')
        if s in OUT: continue
        b=int(re.search(r'N,(\d+),',s)[1]); y=re.search(r'\d{4}',d)
        o=STRAY.get(s) or [n for a,n in B if a<=b][-1]
        p=(int(y[0])-1)//50*50+1 if y else None
        R.append(dict(id=i,title=t,dates=d,shelfmark=s,images=im=='1',offence=o,period=p))
    R.sort(key=lambda r:hashlib.sha256((SEED+r['id']).encode()).hexdigest())
    for n,r in enumerate(R,1): r['order']=n
    return R
def draw(R,size=SIZE):
    used=set(); out=[]
    P=[r for r in R if r['images']]
    for r in R[:size]:
        if r['images'] and r['id'] not in used: g=r; how='itself'
        else:
            c=[x for x in P if x['offence']==r['offence'] and x['id'] not in used]
            k=lambda x:(0 if x['period']==r['period'] else abs((x['period'] or 0)-(r['period'] or 0)) , (x['period'] or 0), x['order'])
            g=min(c,key=k) if c else None
            how='empty' if not g else ('stand-in, same period' if g['period']==r['period'] else 'stand-in, nearest period')
        if g: used.add(g['id'])
        out.append((r,g,how))
    return out
if __name__=='__main__':
    R=load(); O=draw(R)
    w=csv.writer(open(D+'sample.tsv','w',encoding='utf8'),delimiter='\t',lineterminator='\n')
    w.writerow('place drawn_id drawn_title drawn_dates drawn_shelfmark offence period how read_id read_title read_dates read_shelfmark'.split())
    for n,(r,g,h) in enumerate(O,1):
        w.writerow([n,r['id'],r['title'],r['dates'],r['shelfmark'],r['offence'],r['period'] or 'no date',h]+([g['id'],g['title'],g['dates'],g['shelfmark']] if g else ['']*4))
