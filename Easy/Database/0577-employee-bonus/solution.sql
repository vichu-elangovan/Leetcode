/*
577. Employee Bonus  (Easy)
https://leetcode.com/problems/employee-bonus/

Approach
--------
- We want every employee whose bonus is less than 1000, including
  employees who have no bonus row at all.
- LEFT JOIN Employee to Bonus on empId: employees without a bonus row
  get NULL in the bonus column.
- NULL < 1000 is UNKNOWN, not true, so the WHERE would drop them.
  Fix: also accept rows where b.bonus IS NULL.
- Employees with bonus >= 1000 fail both conditions and are filtered out.

Time:  O(n + m) - with a hash join
Space: O(1) - no extra structures beyond the join itself
*/

-- Write your PostgreSQL query statement below
SELECT
    e.name,
    b.bonus
FROM Employee e
LEFT JOIN Bonus b
    ON e.empId = b.empId
WHERE b.bonus < 1000
   OR b.bonus IS NULL;

/*
Solved example
--------------
Employee:                       Bonus:
| empId | name   |              | empId | bonus |
| 3     | Brad   |              | 2     | 500   |
| 1     | John   |              | 4     | 2000  |
| 2     | Dan    |
| 4     | Thomas |

After LEFT JOIN:
Brad   (3) -> no bonus row -> bonus NULL -> IS NULL true     -> keep
John   (1) -> no bonus row -> bonus NULL -> IS NULL true     -> keep
Dan    (2) -> bonus 500    -> 500 < 1000 true                -> keep
Thomas (4) -> bonus 2000   -> 2000 < 1000 false, not NULL    -> skip

Output: (Brad, NULL), (John, NULL), (Dan, 500)
*/
