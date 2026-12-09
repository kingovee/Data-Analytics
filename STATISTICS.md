# Statistical methodology

## Observed data and scope
The published retail dashboard uses Kaggle carrie1/ecommerce-data, a mirror of UCI Online Retail (December 2010–December 2011). Currency is GBP. Each row represents an invoice line, not necessarily an entire order. The snapshot records the source file SHA-256, date range and before/after row counts. No synthetic fallback is used.

## Cleaning and measurement
Exact duplicate rows are treated as redundant (an assumption); dates are parsed, missing invoice/date/country rows removed, and cancellations, nonpositive quantities and prices excluded. Results measure gross positive sales, not net revenue or profit. Missing customer IDs remain in sales totals but are excluded from repeat-rate calculation. Product rankings group by description; differing descriptions can split a product and charge lines may remain. December 2011 is partial and excluded from the best-month comparison.

Revenue = sum(quantity × unit price). AOV = revenue / distinct invoices. Repeat rate = identifiable customers with at least two distinct invoices / identifiable customers. Mean, median and IQR are calculated at invoice level within the selected market. IQR = Q3 − Q1. Country views are calculated independently; repeat rates cannot be averaged across countries to obtain the overall rate.

## Forecasting
Weekly gross sales use Sunday-ending weeks; first and last weeks are omitted conservatively. Compare last observation, trailing four-week mean and trailing eight-week mean at common chronological origins. Select the lowest validation MAE, then evaluate the selected model on the final eight weeks using rolling one-step predictions. MAE = mean absolute error; RMSE = square root of mean squared error. The next complete-week point forecast is historical and global, not a current forecast or country-specific result. Holdout observations enter training only after their own prediction. No calibrated prediction interval is implemented.

## Interpretation
Observed summaries describe the recorded transactions, not a random sample of all retailers. Country differences may reflect market size, product mix or exposure; they are not causal. Repeat rate is sensitive to the observation window and missing IDs; inactivity is a churn proxy, not observed cancellation.

## Planned marketing and social extensions
Weighted conversion = total purchase sessions / total sessions; CPA = spend / conversions when observed spend exists. Wilson intervals require defensible independent Bernoulli trials; repeated visitors can invalidate them. Compare content within platform and period to reduce confounding; engagement = interactions / reach when reach is available. Randomized experiments, regression, cohort analysis and calibrated uncertainty are extensions, not results of the current retail dashboard. Legacy synthetic examples are not submission evidence.
