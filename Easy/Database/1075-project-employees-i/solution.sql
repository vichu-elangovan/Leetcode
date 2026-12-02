/*
1075. Project Employees I  (Easy)
https://leetcode.com/problems/project-employees-i/

Approach
--------
- Project links employees to projects; experience_years lives in Employee.
- JOIN the two tables on employee_id so each project row carries the
  employee's experience.
- GROUP BY project_id and take AVG(experience_years) per project.
- ROUND(..., 2) gives two decimal places. In PostgreSQL, AVG of an
  integer column returns numeric, so ROUND with 2 digits works directly.
- employee_id in Project is a foreign key, so INNER JOIN loses nothing.

Time:  O(n + m) - with a hash join, then one aggregation pass
Space: O(k) - one group per project
*/

-- Write your PostgreSQL query statement below
SELECT
    p.project_id,
    ROUND(AVG(e.experience_years), 2) AS average_years
FROM Project p
JOIN Employee e
    ON p.employee_id = e.employee_id
GROUP BY p.project_id;

/*
Solved example
--------------
Project:                      Employee:
| project_id | employee_id |  | employee_id | name   | experience_years |
| 1          | 1           |  | 1           | Khaled | 3                |
| 1          | 2           |  | 2           | Ali    | 2                |
| 1          | 3           |  | 3           | John   | 1                |
| 2          | 1           |  | 4           | Doe    | 2                |
| 2          | 4           |

Project 1: employees 1, 2, 3 -> years 3, 2, 1 -> (3 + 2 + 1) / 3 = 2.00
Project 2: employees 1, 4    -> years 3, 2    -> (3 + 2) / 2     = 2.50

Output: (1, 2.00), (2, 2.50)
*/
