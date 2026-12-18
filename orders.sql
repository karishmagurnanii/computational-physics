WITH reviews AS (
 SELECT order_id,review_score,ROW_NUMBER() OVER
 (PARTITION BY order_id ORDER BY review_answer_timestamp DESC,review_id DESC) AS rn
 FROM order_reviews
), items AS (
 SELECT order_id,count(*) AS units,sum(price) AS value_brl FROM order_items GROUP BY order_id
)
SELECT o.order_id,c.customer_state AS state,substr(order_purchase_timestamp,1,7) AS month,
 cast(julianday(date(order_delivered_customer_date))-julianday(date(order_estimated_delivery_date)) AS INTEGER) AS days_late,
 r.review_score, i.units, round(i.value_brl,2) AS value_brl
FROM orders o JOIN customers c USING(customer_id)
LEFT JOIN reviews r ON r.order_id=o.order_id AND r.rn=1
LEFT JOIN items i ON i.order_id=o.order_id
WHERE order_status='delivered' AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL;