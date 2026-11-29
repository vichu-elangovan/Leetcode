/*
1251. Average Selling Price  (Easy)
https://leetcode.com/problems/average-selling-price/

Approach
--------
- Average price = total revenue / total units, i.e. SUM(price * units) / SUM(units).
- Each sale must use the price whose period contains its purchase_date,
  so join Prices to UnitsSold on product_id AND
  purchase_date BETWEEN start_date AND end_date.
- Use LEFT JOIN from Prices: products with no sales must still appear.
  The date condition goes in ON (not WHERE), otherwise unsold products
  are filtered out.
- For unsold products SUM(units) is NULL. NULLIF(..., 0) prevents a
  divide-by-zero and COALESCE(..., 0) turns the result into 0.
- ::numeric avoids integer division in PostgreSQL (bigint / bigint truncates).
- ROUND(..., 2) gives two decimal places.

Time:  O(n + m) - with a hash/merge join, then one aggregation pass
Space: O(k) - one group per product
*/

-- Write your PostgreSQL query statement below
SELECT
    p.product_id,
    ROUND(
        COALESCE(
            SUM(p.price * u.units)::numeric / NULLIF(SUM(u.units), 0),
            0
        ),
        2
    ) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u
    ON p.product_id = u.product_id
   AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;

/*
Solved example
--------------
Prices:
| product_id | start_date | end_date   | price |
| 1          | 2019-02-17 | 2019-02-28 | 5     |
| 1          | 2019-03-01 | 2019-03-22 | 20    |
| 2          | 2019-02-01 | 2019-02-20 | 15    |
| 2          | 2019-02-21 | 2019-03-31 | 30    |

UnitsSold:
| product_id | purchase_date | units |
| 1          | 2019-02-25    | 100   |
| 1          | 2019-03-01    | 15    |
| 2          | 2019-02-10    | 200   |
| 2          | 2019-03-22    | 30    |

Product 1:
  02-25 falls in the first period  -> 5  * 100 = 500
  03-01 falls in the second period -> 20 * 15  = 300
  revenue = 800, units = 115 -> 800 / 115 = 6.956... -> 6.96

Product 2:
  02-10 falls in the first period  -> 15 * 200 = 3000
  03-22 falls in the second period -> 30 * 30  = 900
  revenue = 3900, units = 230 -> 3900 / 230 = 16.956... -> 16.96

(If a product had no sales, SUM(units) would be NULL -> result 0.)

Output: (1, 6.96), (2, 16.96)
*/
