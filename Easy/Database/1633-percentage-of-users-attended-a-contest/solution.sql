/*
1633. Percentage of Users Attended a Contest  (Easy)
https://leetcode.com/problems/percentage-of-users-attended-a-contest/

Approach
--------
- Percentage for a contest = registered users / total users * 100.
- GROUP BY contest_id and COUNT(user_id) gives registered users per contest.
- The total number of users comes from a scalar subquery on Users; it
  returns a single value, so it can be used inside the division.
- Multiply by 100.0 (not 100) so the division is decimal, not integer.
- ROUND(..., 2) gives two decimal places.
- Sort by percentage descending, then contest_id ascending for ties.

Time:  O(n + u) - one pass over Register, one count over Users
Space: O(k) - one group per contest
*/

-- Write your PostgreSQL query statement below
SELECT
    contest_id,
    ROUND(
        COUNT(user_id) * 100.0 / (SELECT COUNT(*) FROM Users),
        2
    ) AS percentage
FROM Register
GROUP BY contest_id
ORDER BY percentage DESC, contest_id ASC;

/*
Solved example
--------------
Users:  (6, Alice), (2, Bob), (7, Alex)          -> 3 users total

Register (contest_id, user_id):
(215, 6), (209, 2), (208, 2), (210, 6), (208, 6), (209, 7),
(209, 6), (215, 7), (208, 7), (210, 2), (207, 2), (210, 7)

Count per contest:
207 -> 1 user  -> 1 / 3 * 100 = 33.33
208 -> 3 users -> 3 / 3 * 100 = 100.00
209 -> 3 users -> 3 / 3 * 100 = 100.00
210 -> 3 users -> 3 / 3 * 100 = 100.00
215 -> 2 users -> 2 / 3 * 100 = 66.67

Sort by percentage DESC, contest_id ASC:

Output: (208, 100.00), (209, 100.00), (210, 100.00), (215, 66.67), (207, 33.33)
*/
