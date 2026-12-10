"""
11. Container With Most Water  (Medium)
https://leetcode.com/problems/container-with-most-water/

Approach
--------
Pick two lines; the water they hold is width * min(height of the two).
- Start with the widest container: left at index 0, right at the last index.
- Compute the area and keep the maximum seen.
- Then move the pointer at the SHORTER line inward. The shorter line is
  the limit on the water height, so keeping it and shrinking the width
  can never give a bigger area. Moving it is the only chance to find a
  taller line.
- Stop when the pointers meet.

Time:  O(n) - each pointer only moves one way
Space: O(1) - a few variables
"""


class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1

        max_area = 0

        while left < right:
            width = right - left
            water_height = min(height[left], height[right])

            area = width * water_height

            max_area = max(max_area, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area


# --- Solved example --------------------------------------------------------
# Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
#
# l=0 (1), r=8 (7): width 8, h 1 -> area  8, max  8. 1 < 7, move left
# l=1 (8), r=8 (7): width 7, h 7 -> area 49, max 49. 8 >= 7, move right
# l=1 (8), r=7 (3): width 6, h 3 -> area 18, max 49. move right
# l=1 (8), r=6 (8): width 5, h 8 -> area 40, max 49. equal, move right
# l=1 (8), r=5 (4): width 4, h 4 -> area 16, max 49. move right
# l=1 (8), r=4 (5): width 3, h 5 -> area 15, max 49. move right
# l=1 (8), r=3 (2): width 2, h 2 -> area  4, max 49. move right
# l=1 (8), r=2 (6): width 1, h 6 -> area  6, max 49. move right
# pointers meet, stop
#
# Output: 49

if __name__ == "__main__":
    s = Solution()
    print(s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
    print(s.maxArea([1, 1]))                       # 1
    print(s.maxArea([4, 3, 2, 1, 4]))              # 16
