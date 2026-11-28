/*
620. Not Boring Movies  (Easy)
https://leetcode.com/problems/not-boring-movies/

Approach
--------
- Keep only movies with an odd id: id % 2 = 1 (remainder 1 when divided by 2).
- Also drop movies whose description is 'boring'.
- Sort the survivors by rating, highest first.
- description is never NULL in this table, so != 'boring' is safe
  and no IS NULL check is needed.

Time:  O(n log n) - filtering is O(n), the sort dominates
Space: O(n) - the sort may need space for the filtered rows
*/

-- Write your PostgreSQL query statement below
SELECT id, movie, description, rating
FROM Cinema
WHERE id % 2 = 1
  AND description != 'boring'
ORDER BY rating DESC;

/*
Solved example
--------------
Cinema:
| id | movie       | description | rating |
| 1  | War         | great 3D    | 8.9    |  -> odd, not boring, keep
| 2  | Science     | fiction     | 8.5    |  -> even id, skip
| 3  | irish       | boring      | 6.2    |  -> odd, but boring, skip
| 4  | Ice song    | Fantacy     | 8.6    |  -> even id, skip
| 5  | House card  | Interesting | 9.1    |  -> odd, not boring, keep

Survivors: id 1 (8.9), id 5 (9.1)
Sort by rating DESC: id 5, then id 1

Output: (5, House card, Interesting, 9.1), (1, War, great 3D, 8.9)
*/
