/*
1280. Students and Examinations  (Easy)
https://leetcode.com/problems/students-and-examinations/

Approach
--------
- The output needs EVERY student-subject pair, even if the student never
  took that exam. Examinations alone can't give that.
- CROSS JOIN Students with Subjects builds all possible pairs.
- LEFT JOIN Examinations on student_id AND subject_name attaches the
  exam rows; pairs with no exams get NULL.
- COUNT(e.student_id) ignores NULLs, so unattended pairs count as 0.
  (COUNT(*) would wrongly give 1 for them.)
- GROUP BY the pair, then ORDER BY student_id, subject_name.

Time:  O(S * Sub + E) - building the pairs plus joining the exam rows
Space: O(S * Sub) - one group per student-subject pair
*/

-- Write your PostgreSQL query statement below
SELECT
    s.student_id,
    s.student_name,
    sub.subject_name,
    COUNT(e.student_id) AS attended_exams
FROM Students s
CROSS JOIN Subjects sub
LEFT JOIN Examinations e
    ON s.student_id = e.student_id
   AND sub.subject_name = e.subject_name
GROUP BY
    s.student_id,
    s.student_name,
    sub.subject_name
ORDER BY
    s.student_id,
    sub.subject_name;

/*
Solved example
--------------
Students: (1, Alice), (2, Bob), (13, John), (6, Alex)
Subjects: Math, Physics, Programming

Examinations (student_id, subject_name):
(1, Math) x3, (1, Physics) x2, (1, Programming) x1,
(2, Math) x1, (2, Programming) x1,
(13, Math) x1, (13, Physics) x1, (13, Programming) x1

CROSS JOIN gives 4 students x 3 subjects = 12 pairs.
LEFT JOIN + COUNT per pair:
Alice: Math 3, Physics 2, Programming 1
Bob:   Math 1, Physics 0, Programming 1   <- Physics: no match -> 0
John:  Math 1, Physics 1, Programming 1
Alex:  Math 0, Physics 0, Programming 0   <- never took an exam, still listed

Output: 12 rows, ordered by student_id then subject_name.
*/
