"""
54. Spiral Matrix  (Medium)
https://leetcode.com/problems/spiral-matrix/

Approach
--------
Return all elements of an m x n matrix in spiral order.
- Keep four boundaries of the part not yet visited: top, bottom, left, right.
- Walk one ring at a time, shrinking a boundary after each side:
    1. left -> right along the top row,       then top += 1
    2. top -> bottom down the right column,   then right -= 1
    3. right -> left along the bottom row,    then bottom -= 1
    4. bottom -> top up the left column,      then left += 1
- Steps 3 and 4 need a guard (top <= bottom, left <= right). After steps
  1 and 2 the ring may be a single row or column, and walking it again
  would add the same elements twice.
- Stop when the boundaries cross.

Time:  O(m * n) - every cell is visited once
Space: O(1) extra - besides the output list
"""


class Solution(object):
    def spiralOrder(self, matrix):
        result = []

        top = 0
        bottom = len(matrix) - 1

        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:
            # 1. Left to right
            for j in range(left, right + 1):
                result.append(matrix[top][j])

            top += 1

            # 2. Top to bottom
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])

            right -= 1

            # 3. Right to left
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])

                bottom -= 1

            # 4. Bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])

                left += 1

        return result


# --- Solved example --------------------------------------------------------
# Input: matrix = [[1, 2, 3],
#                  [4, 5, 6],
#                  [7, 8, 9]]
# top=0, bottom=2, left=0, right=2
#
# Ring 1:
#   1. top row 1, 2, 3            -> top=1
#   2. right column 6, 9          -> right=1
#   3. bottom row (right to left) 8, 7 -> bottom=1
#   4. left column (up)           4    -> left=1
# Ring 2 (top=1, bottom=1, left=1, right=1):
#   1. top row 5                  -> top=2
#   2. nothing (top > bottom)     -> right=0
#   3. guard top <= bottom fails, skip
#   4. guard left <= right fails, skip
# Loop ends.
#
# Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

if __name__ == "__main__":
    s = Solution()
    print(s.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    # [1, 2, 3, 6, 9, 8, 7, 4, 5]
    print(s.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
    # [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    print(s.spiralOrder([[1], [2], [3]]))   # [1, 2, 3]
