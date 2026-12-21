"""
48. Rotate Image  (Medium)
https://leetcode.com/problems/rotate-image/

Approach
--------
Rotate an n x n matrix 90 degrees clockwise, in place.
A clockwise rotation is the same as two simple steps:
1. Transpose: swap matrix[i][j] with matrix[j][i], which turns rows into
   columns. Only go over the upper triangle (j starts at i + 1), so every
   pair is swapped once. Swapping a pair twice would undo it.
2. Reverse every row (two pointers, left and right, swapping inward).
- No second matrix is used, so the rotation is done in place.

Time:  O(n^2) - every cell is touched a constant number of times
Space: O(1) - only a few variables
"""


class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)

        # Step 1: Transpose
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Step 2: Reverse every row
        for row in matrix:
            left = 0
            right = n - 1

            while left < right:
                row[left], row[right] = row[right], row[left]

                left += 1
                right -= 1


# --- Solved example --------------------------------------------------------
# Input: matrix = [[1, 2, 3],
#                  [4, 5, 6],
#                  [7, 8, 9]]
#
# Step 1: transpose (swap across the diagonal)
#   [[1, 4, 7],
#    [2, 5, 8],
#    [3, 6, 9]]
#
# Step 2: reverse each row
#   [[7, 4, 1],
#    [8, 5, 2],
#    [9, 6, 3]]
#
# Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

if __name__ == "__main__":
    s = Solution()

    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    s.rotate(m)
    print(m)   # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    m = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    s.rotate(m)
    print(m)   # [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
