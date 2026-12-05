/*
2356. Number of Unique Subjects Taught by Each Teacher  (Easy)
https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/

Approach
--------
- Teacher has one row per (teacher_id, subject_id, dept_id), so a teacher
  can appear several times with the same subject (different departments).
- GROUP BY teacher_id gives one row per teacher.
- COUNT(DISTINCT subject_id) counts each subject only once per teacher.
  A plain COUNT(subject_id) would count the repeats too.

Time:  O(n) - one pass over Teacher (hashing the distinct values)
Space: O(n) - distinct subject ids tracked per teacher
*/

-- Write your PostgreSQL query statement below
SELECT
    teacher_id,
    COUNT(DISTINCT subject_id) AS cnt
FROM Teacher
GROUP BY teacher_id;

/*
Solved example
--------------
Teacher (teacher_id, subject_id, dept_id):
(1, 2, 3), (1, 2, 4), (1, 3, 3),
(2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1)

Teacher 1: subjects 2, 2, 3 -> distinct {2, 3}       -> 2
Teacher 2: subjects 1, 2, 3, 4 -> distinct {1,2,3,4} -> 4

Output: (1, 2), (2, 4)
*/
