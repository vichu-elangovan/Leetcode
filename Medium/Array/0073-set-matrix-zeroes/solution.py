"""
73. Set Matrix Zeroes  (Medium)
https://leetcode.com/problems/set-matrix-zeroes/

Approach
--------
If a cell is 0, set its whole row and column to 0, in place.
Using extra row/column flag arrays costs O(m + n) space. To use O(1),
store the flags inside the matrix: the first row and first column act
as markers for every other row and column.
1. Before touching anything, record whether the first row and first
   column contain a zero (first_row_zero, first_col_zero). They are about
   to be used as markers, so this information would otherwise be lost.
2. For every inner cell (r >= 1, c >= 1) that is 0, mark its row and
   column: matrix[r][0] = 0 and matrix[0][c] = 0.
3. For every inner cell, if its row marker or its column marker is 0,
   set it to 0.
4. Last, use the saved flags to zero the first row and the first column.
   This must come last, or the markers would be erased too early.

Time:  O(m * n) - a few passes over the matrix
Space: O(1) - only two boolean flags
"""


class Solution(object):
    def setZeroes(self, matrix):
        m, n = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][c] == 0 for c in range(n))
        first_col_zero = any(matrix[r][0] == 0 for r in range(m))

        for r in range(1, m):
            for c in range(1, n):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        for r in range(1, m):
            for c in range(1, n):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        if first_row_zero:
            for c in range(n):
                matrix[0][c] = 0

        if first_col_zero:
            for r in range(m):
                matrix[r][0] = 0


# --- Solved example --------------------------------------------------------
# Input: matrix = [[1, 1, 1],
#                  [1, 0, 1],
#                  [1, 1, 1]]
#
# Step 1: first row has no zero, first column has no zero.
#         first_row_zero = False, first_col_zero = False
#
# Step 2: inner cell (1,1) is 0 -> matrix[1][0] = 0, matrix[0][1] = 0
#   [[1, 0, 1],
#    [0, 0, 1],
#    [1, 1, 1]]
#
# Step 3: zero inner cells whose row or column marker is 0
#   (1,1): marker [1][0] = 0 -> 0
#   (1,2): marker [1][0] = 0 -> 0
#   (2,1): marker [0][1] = 0 -> 0
#   (2,2): markers [2][0] = 1 and [0][2] = 1 -> stays 1
#   [[1, 0, 1],
#    [0, 0, 0],
#    [1, 0, 1]]
#
# Step 4: both flags are False, nothing more to do.
#
# Output: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

if __name__ == "__main__":
    s = Solution()

    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    s.setZeroes(m)
    print(m)   # [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

    m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    s.setZeroes(m)
    print(m)   # [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
