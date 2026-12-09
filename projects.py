"""Reproducible synthetic portfolio; Python standard library only."""
import csv, random, sqlite3, statistics as st, math, datetime as dt
from pathlib import Path
P=Path(__file__).resolve().parent
random.seed(42)
def write(name,header,rows):
 p=P/name;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
 return p
products={'Laptop':8000,'Mouse':250,'Keyboard':600,'Headphones':900}
rows=[]
for i in range(240):
 d=dt.date(2026,9,1)+dt.timedelta(days=random.randrange(91))
 p=random.choice(list(products))
 rows.append((i+1,str(d),f'C{random.randrange(1,81):03}',p,random.choice(['Gauteng','Western Cape','Eastern Cape']),random.randint(1,3),products[p]))
write('data/orders.csv',['id','date','customer','product','region','quantity','unit_price'],rows)
db=sqlite3.connect(P/'store.sqlite')
db.execute('DROP TABLE IF EXISTS orders')
db.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY,date TEXT,customer TEXT,product TEXT,region TEXT,quantity INTEGER,unit_price REAL)')
db.executemany('INSERT INTO orders VALUES(?,?,?,?,?,?,?)',rows);db.commit()
for i,q in enumerate((P/'queries.sql').read_text().split(';'),1):
 if q.strip():
  c=db.execute(q);write(f'results/sql_{i:02}.csv',[x[0] for x in c.description],c.fetchall())
db.close()
# Sales summaries and robust order value
vals=[r[5]*r[6] for r in rows]; counts={}
for r in rows: counts[r[2]]=counts.get(r[2],0)+1
write('results/kpis.csv',['metric','value'], [('revenue',sum(vals)),('orders',len(vals)),('mean_order',st.mean(vals)),('median_order',st.median(vals)),('IQR',st.quantiles(vals,n=4)[2]-st.quantiles(vals,n=4)[0]),('repeat_rate',sum(v>1 for v in counts.values())/len(counts))])
# Explicit cleaning audit on synthetic example
raw=[['1','01/09/2026','Lapotp'],['1','01/09/2026','Lapotp'],['2','2026-09-02',' Mouse ']]
write('data/messy.csv',['id','date','product'],raw)
clean=[];audit=[]
for i,(id,d,p) in enumerate(raw,1):
 if id in {r[0] for r in clean}: audit.append((i,'duplicate',id,'removed'));continue
 nd=dt.datetime.strptime(d,'%d/%m/%Y').date().isoformat() if '/' in d else dt.date.fromisoformat(d).isoformat()
 np={'Lapotp':'Laptop'}.get(p.strip(),p.strip())
 for col,a,b in [('date',d,nd),('product',p,np)]:
  if a!=b:audit.append((i,col,a,b))
 clean.append([id,nd,np])
write('data/clean.csv',['id','date','product'],clean);write('results/audit.csv',['row','field','before','after'],audit)
# Three-month social demo: rates weighted by reach
posts=[]
for i in range(90):
 fmt=random.choice(['Video','Image','Carousel']);platform=random.choice(['Instagram','Facebook']);reach=random.randint(200,3000)
 rate={'Video':.07,'Image':.025,'Carousel':.05}[fmt]
 posts.append((str(dt.date(2026,9,1)+dt.timedelta(days=i)),platform,fmt,reach,round(reach*rate*random.uniform(.7,1.3))))
write('data/social.csv',['date','platform','format','reach','interactions'],posts)
for dim,fn in [('format',lambda r:r[2]),('platform',lambda r:r[1]),('month',lambda r:r[0][:7])]:
 groups={}
 for r in posts:groups.setdefault(fn(r),[]).append(r)
 write('results/social_'+dim+'.csv',['group','posts','reach','engagement_rate'],[(k,len(v),sum(r[3] for r in v),sum(r[4] for r in v)/sum(r[3] for r in v)) for k,v in sorted(groups.items())])
# Chronological validation + untouched final six months
y=[round(50000+800*i+7000*math.sin(i*math.pi/6)+random.gauss(0,2500)) for i in range(36)]
write('data/monthly_sales.csv',['month','sales'],[(f'{2023+i//12}-{i%12+1:02}',v) for i,v in enumerate(y)])
models={'last':lambda h:h[-1],'seasonal':lambda h:h[-12],'mean3':lambda h:st.mean(h[-3:])}
scores=[]
for name,f in models.items():
 e=[y[i]-f(y[:i]) for i in range(18,30)]
 scores.append((name,st.mean(map(abs,e)),math.sqrt(st.mean(v*v for v in e))))
write('results/validation.csv',['model','MAE','RMSE'],scores)
name=min(scores,key=lambda r:r[1])[0];f=models[name]
errors=[y[i]-f(y[:i]) for i in range(30,36)]
write('results/holdout.csv',['model','MAE','RMSE'],[(name,st.mean(map(abs,errors)),math.sqrt(st.mean(v*v for v in errors)))])
h=y[:];out=[]
for i in range(3):
 pred=f(h);out.append((f'2026-{i+1:02}',round(pred,2)));h.append(pred)
write('results/forecast.csv',['month','forecast'],out)
print('Generated portfolio outputs; selected forecast:',name)
