"""Build public, aggregate-only dashboard data from observed Kaggle retail records."""
import json
from pathlib import Path
import pandas as pd
import numpy as np
import kagglehub
from scipy.stats import spearmanr
from hashlib import sha256
root=Path(__file__).resolve().parent
path=Path(kagglehub.dataset_download("carrie1/ecommerce-data"))/"data.csv"
raw=pd.read_csv(path,encoding="latin1",dtype={"InvoiceNo":str,"StockCode":str})
d=raw.drop_duplicates().copy()
d["InvoiceDate"]=pd.to_datetime(d.InvoiceDate,format="%m/%d/%Y %H:%M",errors="coerce")
d=d.dropna(subset=["InvoiceDate","InvoiceNo","Country"])
d=d[(~d.InvoiceNo.str.startswith("C"))&(d.Quantity>0)&(d.UnitPrice>0)].copy()
d["Revenue"]=d.Quantity*d.UnitPrice
d["Month"]=d.InvoiceDate.dt.strftime("%Y-%m")
d["Description"]=d.Description.fillna(d.StockCode).str.strip()
# Aggregate at country/month level; no customer identifiers published.
def summarize(g):
 o=g.groupby("InvoiceNo").Revenue.sum()
 b=g.dropna(subset=["CustomerID"]).groupby("CustomerID").InvoiceNo.nunique()
 products=g.groupby("Description").agg(revenue=("Revenue","sum"),units=("Quantity","sum")).nlargest(10,"revenue")
 return dict(revenue=round(g.Revenue.sum(),2),orders=len(o),aov=round(o.mean(),2),median=round(o.median(),2),iqr=round(o.quantile(.75)-o.quantile(.25),2),buyers=len(b),repeat=int(b.gt(1).sum()),products=[dict(name=str(k),revenue=round(v.revenue,2),units=int(v.units)) for k,v in products.iterrows()])
def view(g):
 base=summarize(g)
 base["months"]=[dict(name=k,revenue=round(v.Revenue.sum(),2)) for k,v in g.groupby("Month")]
 base["regions"]=[dict(name=k,revenue=round(v.Revenue.sum(),2)) for k,v in g.groupby("Country")]
 return base
views={"All":view(d)}
for k,g in d.groupby("Country"): views[str(k)]=view(g)
# Historical forecast: comparable rolling one-step errors; final holdout not used for selection.
y=d.set_index("InvoiceDate").Revenue.resample("W-SUN").sum().iloc[1:-1]
models={"Last week":lambda h:h[-1],"4-week mean":lambda h:np.mean(h[-4:]),"8-week mean":lambda h:np.mean(h[-8:])}
a=y.to_numpy()
def errors(f,indices):return np.array([a[i]-f(a[:i]) for i in indices])
scores={k:float(np.mean(abs(errors(f,range(12,len(a)-8))))) for k,f in models.items()}
best=min(scores,key=scores.get);e=errors(models[best],range(len(a)-8,len(a)));pred=float(models[best](a))
obj={"source":"Kaggle carrie1/ecommerce-data (UCI Online Retail)","sha256":sha256(path.read_bytes()).hexdigest(),"raw_rows":len(raw),"clean_rows":len(d),"start":str(d.InvoiceDate.min().date()),"end":str(d.InvoiceDate.max().date()),"views":views,"forecast":{"model":best,"validation_mae":scores,"holdout_mae":float(np.mean(abs(e))),"holdout_rmse":float(np.sqrt(np.mean(e**2))),"next_complete_week":pred,"last_complete_week":str(y.index[-1].date())}}
(root/"dashboard-data.json").write_text(json.dumps(obj,allow_nan=False),encoding="utf-8")
print("Published aggregate snapshot",len(d),"rows")
