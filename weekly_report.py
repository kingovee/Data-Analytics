import csv,datetime as dt,os,urllib.request,io
from pathlib import Path
p=Path(__file__).resolve().parent
url=os.environ.get('SALES_CSV_URL')
raw=urllib.request.urlopen(url,timeout=30).read().decode('utf-8-sig') if url else (p/'data/orders.csv').read_text()
rows=list(csv.DictReader(io.StringIO(raw)))
end=max(dt.date.fromisoformat(r['date']) for r in rows);start=end-dt.timedelta(days=6)
r=[x for x in rows if start<=dt.date.fromisoformat(x['date'])<=end]
total=sum(int(x['quantity'])*float(x['unit_price']) for x in r);n=len({x['id'] for x in r})
(p/'weekly_report.md').write_text(f'# Weekly sales report\n\nSource: {"Live configured CSV" if url else "Synthetic demo"}\n\nLatest available window: {start} – {end}\n\nRevenue: R{total:,.2f}\n\nOrders: {n}\n\nAOV: R{total/n:,.2f}\n')
