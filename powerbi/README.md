# Native Power BI report — build specification (not a finished PBIX)
Power BI Desktop must be used to create and validate a native report. Import observed Google Analytics competition session data after accepting the competition terms. Flatten trafficSource and totals JSON; preserve fullVisitorId as text, parse date YYYYMMDD, and use one row per session. Create a table named Sessions with Date, Source, Medium, Pageviews, Transactions, Revenue (convert micro-units to currency), and SessionID. Verify unique session grain.
## DAX measures
Sessions Count = COUNTROWS(Sessions)
Purchase Sessions = CALCULATE([Sessions Count], Sessions[Transactions] > 0)
Conversion Rate = DIVIDE([Purchase Sessions], [Sessions Count])
Total Revenue = SUM(Sessions[Revenue])
Page Views = SUM(Sessions[Pageviews])
Revenue per Session = DIVIDE([Total Revenue], [Sessions Count])
## Story
1. Traffic over time: date vs sessions (line).
2. Acquisition: source vs sessions (bar).
3. Conversion efficiency: medium vs conversion rate (bar).
4. Engagement: medium vs pageviews per session (bar; not content-level data).
5. Monetization: source vs revenue per session (bar; not spend).
Add date, source and medium slicers, KPI cards, cross-filtering, tooltips and drill-through. Do not relabel revenue as spend. An observed spend/content source is required to fully meet the marketing quest. Native PBIX remains uncreated and untested.
