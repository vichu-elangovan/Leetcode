"""
452. Minimum Number of Arrows to Burst Balloons  (Medium)
https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Approach
--------
Each balloon is a horizontal range [start, end]. An arrow shot at x bursts
every balloon whose range contains x. Find the fewest arrows.
- Sort by END. The best place for the first arrow is the end of the first
  balloon: it still bursts that balloon and reaches as far right as possible.
- Walk through the rest. If a balloon starts at or before the arrow, the
  arrow already bursts it (it ends later than the arrow, since we sorted by end).
- If a balloon starts AFTER the arrow (start > arrow), this arrow cannot reach
  it: use a new arrow and place it at this balloon's end.
- Use > (not >=): an arrow exactly at a balloon's edge still bursts it,
  so touching balloons share an arrow.

Time:  O(n log n) - sorting dominates, the pass is O(n)
Space: O(1) extra - besides the sort
"""


class Solution(object):
    def findMinArrowShots(self, points):
        if not points:
            return 0

        points.sort(key=lambda x: x[1])

        arrows = 1
        arrow = points[0][1]

        for i in range(1, len(points)):
            if points[i][0] > arrow:
                arrows += 1
                arrow = points[i][1]

        return arrows


# --- Solved example --------------------------------------------------------
# Input: points = [[10, 16], [2, 8], [1, 6], [7, 12]]
# Sorted by end: [[1, 6], [2, 8], [7, 12], [10, 16]]
# arrows = 1, arrow = 6
#
# [2, 8]:   2 > 6? no  -> already burst by the arrow at 6
# [7, 12]:  7 > 6? yes -> new arrow, arrows = 2, arrow = 12
# [10, 16]: 10 > 12? no -> already burst by the arrow at 12
#
# Output: 2

if __name__ == "__main__":
    s = Solution()
    print(s.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]))  # 2
    print(s.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]))     # 4
    print(s.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]))     # 2
