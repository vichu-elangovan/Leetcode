"""
724. Find Pivot Index  (Easy)
https://leetcode.com/problems/find-pivot-index/

Approach
--------
The pivot index is where the sum of everything to its left equals the
sum of everything to its right (the pivot itself is in neither side).
- Compute total = sum(nums) once.
- Walk left to right, keeping left_sum = sum of elements before i.
- The right sum is then: total - left_sum - nums[i].
- If left_sum == right_sum, i is the pivot. Return it right away, so
  we get the leftmost one.
- Otherwise add nums[i] to left_sum and move on.
- If no index works, return -1.

Time:  O(n) - one pass for the total, one pass to check
Space: O(1) - only a few variables
"""


class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        left_sum = 0

        for i in range(len(nums)):
            right_sum = total - left_sum - nums[i]

            if left_sum == right_sum:
                return i

            left_sum += nums[i]

        return -1


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 7, 3, 6, 5, 6]
# total = 28
#
# i=0: left=0,  right=28-0-1  = 27 -> not equal, left becomes 1
# i=1: left=1,  right=28-1-7  = 20 -> not equal, left becomes 8
# i=2: left=8,  right=28-8-3  = 17 -> not equal, left becomes 11
# i=3: left=11, right=28-11-6 = 11 -> equal! return 3
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.pivotIndex([1, 7, 3, 6, 5, 6]))  # 3
    print(s.pivotIndex([1, 2, 3]))           # -1
    print(s.pivotIndex([2, 1, -1]))          # 0
