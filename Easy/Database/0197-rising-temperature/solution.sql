
/*
197. Rising Temperature  (Easy)
https://leetcode.com/problems/rising-temperature/

Approach
--------
- We need days that are warmer than the day before.
- Self join: treat Weather as two copies. w1 is "today", w2 is "yesterday".
- Match them with w1.recordDate = w2.recordDate + 1 (w2 is exactly one
  day before w1). Joining on date, not id, because ids may be unordered.
- WHERE w1.temperature > w2.temperature keeps only the warmer days.
- Days with no previous-day row (the first date, or after a gap) never
  find a match, so they are skipped automatically.

Time:  O(n) - with a hash join on the date; O(n^2) if the planner compares
       every pair, as it may with w1.recordDate - w2.recordDate = 1
Space: O(1) - no extra structures beyond the join itself
*/

-- Write your PostgreSQL query statement below
SELECT w1.id
FROM Weather w1
JOIN Weather w2
    ON w1.recordDate = w2.recordDate + 1
WHERE w1.temperature > w2.temperature;

/*
Solved example
--------------
Weather:
| id | recordDate | temperature |
| 1  | 2015-01-01 | 10          |
| 2  | 2015-01-02 | 25          |
| 3  | 2015-01-03 | 20          |
| 4  | 2015-01-04 | 30          |

Pair each day (w1) with the day before it (w2):
id 1 (01-01) -> no previous day          -> no pair
id 2 (01-02) -> w2 = id 1, 25 > 10 true  -> keep
id 3 (01-03) -> w2 = id 2, 20 > 25 false -> skip
id 4 (01-04) -> w2 = id 3, 30 > 20 true  -> keep

Output: id = 2, 4
*/
