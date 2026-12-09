"""Download observed UCI retail transactions via Kaggle; no synthetic fallback."""
from pathlib import Path
import pandas as pd
import numpy as np
import kagglehub, sqlite3
root=Path(kagglehub.dataset_download("carrie1/ecommerce-data"))
out=Path("real_results");out.mkdir(exist_ok=True)
raw=pd.read_csv(root/"data.csv",encoding="latin1",dtype={"InvoiceNo":str,"StockCode":str})
d=raw.copy()
audit=[]
def step(name,new):
 global d
 audit.append((name,len(d),len(new),len(d)-len(new)))
 d=new.copy()
step("Exact duplicate rows (assumption: redundant)",d.drop_duplicates())
d["InvoiceDate"]=pd.to_datetime(d.InvoiceDate,format="%m/%d/%Y %H:%M",errors="coerce")
step("Invalid dates",d.dropna(subset=["InvoiceDate"]))
step("Positive gross sales only",d[(~d.InvoiceNo.str.startswith("C",na=False))&(d.Quantity>0)&(d.UnitPrice>0)])
d["Revenue"]=d.Quantity*d.UnitPrice
d["Month"]=d.InvoiceDate.dt.to_period("M").astype(str)
d["Description"]=d.Description.str.strip()
d.to_csv(out/"clean.csv",index=False)
pd.DataFrame(audit,columns=["step","before","after","removed"]).to_csv(out/"audit.csv",index=False)
orders=d.groupby("InvoiceNo").Revenue.sum()
buyers=d.dropna(subset=["CustomerID"]).groupby("CustomerID").InvoiceNo.nunique()
pd.Series({"gross_revenue":d.Revenue.sum(),"orders":len(orders),"AOV":orders.mean(),"median_order":orders.median(),"IQR":orders.quantile(.75)-orders.quantile(.25),"repeat_rate":buyers.gt(1).mean()}).to_csv(out/"kpis.csv")
d.groupby("StockCode").agg(description=("Description","first"),revenue=("Revenue","sum"),units=("Quantity","sum")).sort_values("revenue",ascending=False).to_csv(out/"products.csv")
d.groupby("Country").Revenue.sum().sort_values(ascending=False).to_csv(out/"regions.csv")
d.groupby("Month").Revenue.sum().to_csv(out/"months.csv")
# Weekly sales forecast: exclude boundary weeks; rolling validation and final holdout.
y=d.set_index("InvoiceDate").Revenue.resample("W-SUN").sum().iloc[1:-1].to_numpy()
models={"last":lambda h:h[-1],"mean4":lambda h:np.mean(h[-4:]),"mean8":lambda h:np.mean(h[-8:])}
def evaluate(f,indices):
 e=np.array([y[i]-f(y[:i]) for i in indices])
 return np.mean(abs(e)),np.sqrt(np.mean(e**2))
scores={k:evaluate(f,range(12,len(y)-8)) for k,f in models.items()}
best=min(scores,key=lambda k:scores[k][0])
pd.DataFrame(scores,index=["MAE","RMSE"]).T.to_csv(out/"validation.csv")
pd.Series(dict(zip(["MAE","RMSE"],evaluate(models[best],range(len(y)-8,len(y)))))).to_csv(out/"holdout.csv")
h=list(y);pred=[]
for _ in range(4):
 v=models[best](h);pred.append(v);h.append(v)
pd.DataFrame({"week_ahead":range(1,5),"gross_sales_GBP":pred,"model":best}).to_csv(out/"forecast.csv",index=False)
with sqlite3.connect(out/"retail.sqlite") as db:
 d.to_sql("transactions",db,index=False,if_exists="replace")
 for i,q in enumerate((Path(__file__).parent/"real_queries.sql").read_text().split(";"),1):
  if q.strip():pd.read_sql_query(q,db).to_csv(out/f"sql_{i:02}.csv",index=False)
