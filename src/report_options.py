import json,sys
sys.path.insert(0,'.')
from clients_data import CLIENTS
def ann(r): i=r/12; return (1-(1+i)**-360)/i
INC={"silva":(95000,40000),"tanaka":(72000,60000),"mensah":(110000,25000),"hughes":(48000,90000),"kowalski":(78000,30000),"haddad":(65000,15000),"park":(140000,80000),"tremblay":(58000,35000),
 "nair":(88000,30000),"martin":(54000,45000),"larsen":(82000,70000),"mendoza":(67000,25000),"demir":(78000,10000),"chen":(52000,35000),"obrien":(76000,60000)}
def maxp(k,r=.04): i,o=INC[k]; return i/12*.25*ann(r)+o
def ok(h,w):
  x=h[w['f']]; v=w['v']
  return (x in v) if w['op']=='in' else (x not in v) if w['op']=='notin' else (x>=v) if w['op']=='>=' else (x<=v)
H=json.load(open('homes240.json'))
out={}
for c in CLIENTS:
  k=c['id']; mp=maxp(k); th=[maxp(k,r) for r in (.04,.045,.05,.055)]
  sc={}
  for drop in [None]+[w['dim'] for w in c['wishes']]:
    sc[drop]=[h for h in H if h['price']<=mp and all(ok(h,w) for w in c['wishes'] if w['dim']!=drop)]
  def g(h): return 'A' if h['price']>th[1] else 'B' if h['price']>th[2] else 'C' if h['price']>th[3] else 'C-'
  flex=[w['dim'] for w in c['wishes'] if w['imp']=='flexible']
  print(f"{k:9} maxp {round(mp):,} | all wishes: {[(h['id'],h['price'],g(h)) for h in sc[None]]}")
  for d in flex: print(f"{'':9} without {d}: {[(h['id'],h['price'],g(h)) for h in sc[d]]}")
  print(f"{'':9} counts per dropped wish: { {d:len(v) for d,v in sc.items() if d} }")
