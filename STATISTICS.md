# Statistical methodology
## Measurement
Revenue = sum(quantity × price); average order value = revenue / distinct invoices. Repeat rate uses identifiable customers with >=2 distinct invoices. Exclude returns only when reporting gross positive sales; missing IDs remain in revenue. Compare complete months. Report median and IQR alongside mean because order values are right-skewed.
## Marketing
Conversion rate = total conversions / total visits (not mean of row rates). CPA = total spend / total conversions. Wilson 95% intervals quantify binomial sampling uncertainty under independent visits; repeated visitors and campaign clustering can invalidate this assumption. Traffic mix, seasonality and targeting confound channel comparisons; attribution is not causation. A randomized user-level A/B test with predefined primary metric and sample size is needed for causal claims. Avoid multiple testing or use Holm adjustment.
## Social
Use total interactions / total reach, not an unweighted average of post rates. Compare format within platform and month; uneven reach, posting times and audience mix may produce Simpson's paradox. Bootstrap posts within strata for descriptive uncertainty, accounting for repeated campaigns if available.
## Forecast
Use chronological rolling-origin validation, never random splits. Compare seasonal naive, last observation and trailing mean at identical origins. Report MAE and RMSE (large errors weighted more). Select on validation, evaluate separately on final holdout. Empirical residual intervals are approximate, not guaranteed coverage; multi-step errors differ from one-step errors. Monitor drift and revalidate monthly.
## SQL
Order grain is one row per order in demo database. For line-level tables aggregate by order before AOV or repeat counts. Inactivity is a proxy for churn, not observed cancellation.
## Limitations
Synthetic inputs are for reproducibility, not evidence of actual business performance. Intervals are model illustrations, not real-world inference.
