# OJ Analytics Intelligence

Custom Business Intelligence & Statistical Analytics Platform | Ovayo Jack

This NexLevr portfolio uses HTML, CSS, JavaScript, Python and SQL to demonstrate programming, mathematical statistics and reproducible analytics rather than relying solely on conventional BI tools. The custom dashboard is not a Power BI report; confirm acceptance with NexLevr.

## Real retail dashboard
Source: [Kaggle E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data), originally [UCI Online Retail](https://doi.org/10.24432/C5BW33), historical UK retail transactions. No synthetic fallback. The snapshot has not yet been verified in a successful execution.

Run `pip install -r requirements-real.txt` and `python build_dashboard.py`, then `python -m http.server 8000` and visit http://localhost:8000. Alternatively open index.html and upload dashboard-data.json. On GitHub, run Actions > Build observed retail dashboard > Run workflow. Enable Pages from main/root in Settings to host it. The scheduled workflow refreshes a historical dataset, not a live business feed.

The dashboard reports gross positive sales, distinct orders, AOV, repeat buyers, median and IQR, product and regional rankings, monthly trends, and chronological forecast validation. Country filters affect retail metrics; forecast and data quality are explicitly global. Exact duplicates are treated as redundant; non-merchandise lines may remain. Partial December 2011 is excluded from best-month comparisons. Forecasts are historical demonstrations, not current business predictions.

## Other quests
`real_retail.py` and `real_queries.sql` implement real-data cleaning, retail summaries, SQL and forecasting. Marketing and social-media migrations remain pending: Google Analytics competition data lacks full spend and content metrics; UCI Facebook Metrics provides observed posts. Legacy `projects.py` produces synthetic examples only and is not submission evidence. The old weekly workflow is demo-based unless a real endpoint is configured. Kaggle certificates must be earned personally. See STATISTICS.md for statistical assumptions and limitations.
