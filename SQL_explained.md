# Ten business questions
1. Monthly revenue: group by year-month; compare complete periods.
2. Top customers: sum order values by customer; assess concentration.
3. Inactivity: last order older than 60 days at fixed cutoff; proxy only.
4. Top products: aggregate revenue by product, not profit.
5. Regional revenue: geographic contribution, not market penetration.
6. AOV: mean order revenue; valid because one row per order.
7. Repeat buyers: distinct order count >1 per customer.
8. Monthly volume: distinct order counts, separate from revenue.
9. Units: total quantities by product, not transaction count.
10. Repeat rate: average binary repeat flag across identifiable customers.
Run python projects.py to execute all ten against SQLite and export CSVs.
