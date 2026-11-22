/*
1068. Product Sales Analysis I  (Easy)
https://leetcode.com/problems/product-sales-analysis-i/

Approach
--------
- Sales has product_id but not the product name; Product has the name.
- Join the two tables on product_id to bring product_name next to
  each sale's year and price.
- Every Sales row has a matching Product (foreign key), so INNER JOIN
  keeps all sales and there are no NULLs to worry about.

Time:  O(n + m) - with a hash join
Space: O(1) - no extra structures beyond the join itself
*/

SELECT
    p.product_name,
    s.year,
    s.price
FROM Sales s
INNER JOIN Product p
    ON s.product_id = p.product_id;

/*
Solved example
--------------
Sales:                                  Product:
| sale_id | product_id | year | price | | product_id | product_name |
| 1       | 100        | 2008 | 5000  | | 100        | Nokia        |
| 2       | 100        | 2009 | 5000  | | 200        | Apple        |
| 7       | 200        | 2011 | 9000  | | 300        | Samsung      |

Join on product_id:
sale 1 (100) -> Nokia   -> (Nokia, 2008, 5000)
sale 2 (100) -> Nokia   -> (Nokia, 2009, 5000)
sale 7 (200) -> Apple   -> (Apple, 2011, 9000)

Samsung (300) has no sales, so it never appears.

Output: (Nokia, 2008, 5000), (Nokia, 2009, 5000), (Apple, 2011, 9000)
*/
