-- SQLite. November 2011 CSV. Bind lo=2011-11-01 and hi=2011-12-01. Amounts in pence.
SELECT CASE WHEN NULLIF(TRIM(customer_id), '') IS NULL
            THEN 'excluded' ELSE 'included' END AS population,
       COUNT(*) AS lines,
       SUM(CAST(ROUND(quantity * unit_price_gbp * 100)
           AS INTEGER)) AS amount
FROM csv_data
WHERE invoice_date >= :lo AND invoice_date < :hi
  AND unit_price_gbp > 0
GROUP BY 1 ORDER BY 1;

SELECT SUM(CAST(ROUND(unit_price_gbp * quantity * 100) AS INTEGER))
FROM csv_data WHERE unit_price_gbp > 0
AND invoice_date >= :lo AND invoice_date < :hi;

WITH eligible AS (SELECT customer_id, CAST(ROUND(quantity * unit_price_gbp * 100) AS INTEGER) AS p FROM csv_data WHERE invoice_date >= :lo AND invoice_date < :hi AND unit_price_gbp > 0)
SELECT 'included' AS population, COUNT(*) AS lines, SUM(p) AS amount FROM eligible WHERE LENGTH(TRIM(COALESCE(customer_id,'')))>0
UNION ALL SELECT 'excluded', COUNT(*), SUM(p) FROM eligible WHERE LENGTH(TRIM(COALESCE(customer_id,'')))=0;

WITH t AS (SELECT CASE WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 5 THEN '01-05' WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 10 THEN '06-10' WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 15 THEN '11-15' WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 20 THEN '16-20' WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 25 THEN '21-25' WHEN CAST(SUBSTR(invoice_date,9,2) AS INTEGER) <= 30 THEN '26-30' END AS days,
   NULLIF(TRIM(customer_id),'') AS id,
   CAST(ROUND(quantity*unit_price_gbp*100) AS INTEGER) AS p
   FROM csv_data WHERE unit_price_gbp>0 AND invoice_date>=:lo AND invoice_date<:hi)
SELECT days,SUM(CASE WHEN id IS NOT NULL THEN p ELSE 0 END) AS known,
 SUM(CASE WHEN id IS NULL THEN p ELSE 0 END) AS missing FROM t GROUP BY days ORDER BY days;

SELECT SUM(CAST(ROUND(unit_price_gbp * quantity * 100) AS INTEGER))
FROM csv_data WHERE unit_price_gbp > 0
AND invoice_date >= :lo AND invoice_date < :hi AND LENGTH(TRIM(COALESCE(customer_id,'')))=0;
