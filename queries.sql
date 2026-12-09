-- One row per order in this synthetic store.
SELECT substr(date,1,7) month,SUM(quantity*unit_price) revenue FROM orders GROUP BY month ORDER BY month;
SELECT customer,SUM(quantity*unit_price) revenue FROM orders GROUP BY customer ORDER BY revenue DESC LIMIT 10;
SELECT customer,MAX(date) last_order FROM orders GROUP BY customer HAVING MAX(date)<date('2026-11-30','-60 days');
SELECT product,SUM(quantity*unit_price) revenue FROM orders GROUP BY product ORDER BY revenue DESC;
SELECT region,SUM(quantity*unit_price) revenue FROM orders GROUP BY region ORDER BY revenue DESC;
SELECT AVG(quantity*unit_price) average_order_value FROM orders;
SELECT customer,COUNT(DISTINCT id) orders FROM orders GROUP BY customer HAVING COUNT(DISTINCT id)>1;
SELECT substr(date,1,7) month,COUNT(DISTINCT id) orders FROM orders GROUP BY month ORDER BY month;
SELECT product,SUM(quantity) units FROM orders GROUP BY product ORDER BY units DESC;
WITH c AS (SELECT customer,COUNT(DISTINCT id) n FROM orders GROUP BY customer) SELECT AVG(CASE WHEN n>1 THEN 1.0 ELSE 0.0 END) repeat_rate FROM c;
