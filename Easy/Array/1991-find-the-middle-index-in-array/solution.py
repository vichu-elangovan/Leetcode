"""
1991. Find the Middle Index in Array  (Easy)
https://leetcode.com/problems/find-the-middle-index-in-array/

Approach
--------
Find the leftmost index where the sum of the elements to its left equals
the sum of the elements to its right (the index itself is in neither side).
- Compute total = sum(nums) once.
- Walk left to right, keeping left_sum = sum of the elements before i.
- The right sum is then: total - left_sum - nums[i].
- If left_sum == right_sum, i is the middle index. Return it right away,
  so we get the leftmost one.
- Otherwise add nums[i] to left_sum and move on.
- If no index works, return -1.
- An empty side counts as 0, so index 0 and the last index can qualify.

Time:  O(n) - one pass for the total, one pass to check
Space: O(1) - a few variables
"""


class Solution(object):
    def findMiddleIndex(self, nums):
        left_sum = 0
        total = sum(nums)

        for i in range(len(nums)):
            right_sum = total - left_sum - nums[i]

            if left_sum == right_sum:
                return i

            left_sum += nums[i]

        return -1


# --- Solved example --------------------------------------------------------
# Input: nums = [2, 3, -1, 8, 4]
# total = 16
#
# i=0: left=0,  right=16-0-2  = 14 -> not equal, left becomes 2
# i=1: left=2,  right=16-2-3  = 11 -> not equal, left becomes 5
# i=2: left=5,  right=16-5-(-1) = 12 -> not equal, left becomes 4
# i=3: left=4,  right=16-4-8  = 4  -> equal! return 3
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.findMiddleIndex([2, 3, -1, 8, 4]))  # 3
    print(s.findMiddleIndex([1, -1, 4]))        # 2
    print(s.findMiddleIndex([2, 5]))            # -1
