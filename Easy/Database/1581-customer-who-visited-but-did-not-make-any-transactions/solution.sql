/*
1581. Customer Who Visited but Did Not Make Any Transactions  (Easy)
https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/

Approach
--------
- Visits lists every visit; Transactions lists visits that ended in a purchase.
- LEFT JOIN Visits to Transactions on visit_id: a visit with no purchase
  gets NULL in all the Transactions columns.
- WHERE t.transaction_id IS NULL keeps only those no-purchase visits
  (this is the "anti-join" pattern).
- GROUP BY customer_id and COUNT the remaining visits per customer.

Time:  O(n + m) - with a hash join
Space: O(k) - one group per customer with a no-purchase visit
*/

SELECT
    v.customer_id,
    COUNT(v.visit_id) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t
    ON v.visit_id = t.visit_id
WHERE t.transaction_id IS NULL
GROUP BY v.customer_id;

/*
Solved example
--------------
Visits:                    Transactions:
| visit_id | customer_id | | transaction_id | visit_id | amount |
| 1        | 23          | | 2              | 5        | 310    |
| 2        | 9           | | 3              | 5        | 300    |
| 4        | 30          | | 9              | 5        | 200    |
| 5        | 54          | | 12             | 1        | 910    |
| 6        | 96          | | 13             | 2        | 970    |
| 7        | 54          |
| 8        | 54          |

After LEFT JOIN, visits with no match (transaction_id = NULL):
visit 4 (customer 30), visit 6 (customer 96),
visit 7 (customer 54), visit 8 (customer 54)

Visits 1, 2, 5 had transactions, so they are filtered out.

GROUP BY customer_id:
30 -> 1,  96 -> 1,  54 -> 2

Output: (30, 1), (96, 1), (54, 2)
*/
