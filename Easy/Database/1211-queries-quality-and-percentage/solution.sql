/*
1211. Queries Quality and Percentage  (Easy)
https://leetcode.com/problems/queries-quality-and-percentage/

Approach
--------
- quality = average of (rating / position) over all rows of a query_name.
  Cast rating to numeric first so the division keeps decimals.
- poor_query_percentage = share of rows with rating < 3, times 100.
  Trick: turn each row into 100.0 (poor) or 0.0 (not poor) with CASE,
  then AVG gives the percentage directly.
- GROUP BY query_name to get one row per query name.
- ROUND(..., 2) gives two decimal places.
- WHERE query_name IS NOT NULL skips rows with no name.

Time:  O(n) - one pass over Queries
Space: O(k) - one group per query_name
*/

-- Write your PostgreSQL query statement below
SELECT
    query_name,
    ROUND(AVG(rating::numeric / position), 2) AS quality,
    ROUND(AVG(CASE WHEN rating < 3 THEN 100.0 ELSE 0.0 END), 2) AS poor_query_percentage
FROM Queries
WHERE query_name IS NOT NULL
GROUP BY query_name;

/*
Solved example
--------------
Queries (query_name, result, position, rating):
Dog: (Golden Retriever, 1, 5), (German Shepherd, 2, 5), (Mule, 200, 1)
Cat: (Shirazi, 5, 2), (Siamese, 3, 3), (Sphynx, 7, 4)

Dog:
  rating / position: 5/1 = 5.00, 5/2 = 2.50, 1/200 = 0.005
  quality = (5 + 2.5 + 0.005) / 3 = 2.50
  poor (rating < 3): only Mule -> 1 of 3 -> 33.33

Cat:
  rating / position: 2/5 = 0.40, 3/3 = 1.00, 4/7 = 0.571...
  quality = (0.4 + 1 + 0.571) / 3 = 0.66
  poor (rating < 3): only Shirazi -> 1 of 3 -> 33.33

Output: (Dog, 2.50, 33.33), (Cat, 0.66, 33.33)
*/
