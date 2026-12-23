"""
704. Binary Search  (Easy)
https://leetcode.com/problems/binary-search/

Approach
--------
Find target in a sorted array and return its index, or -1 if it is absent.
- Keep a search range [low .. high], starting as the whole array.
- Look at the middle element:
    equal to target   -> found, return mid
    smaller than target -> the target can only be to the right: low = mid + 1
    bigger than target  -> the target can only be to the left:  high = mid - 1
- Each step halves the range. Use mid + 1 / mid - 1 because mid itself
  has already been checked.
- Loop while low <= high, so a range of one element is still checked.
- If the range becomes empty, the target is not there: return -1.
- In Java, write mid = low + (high - low) / 2 to avoid overflow.

Time:  O(log n) - the range halves every step
Space: O(1) - a few variables
"""


class Solution(object):
    def search(self, nums, target):
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                low = mid + 1

            if nums[mid] > target:
                high = mid - 1

        return -1


# --- Solved example --------------------------------------------------------
# Input: nums = [-1, 0, 3, 5, 9, 12], target = 9
#
# low=0, high=5: mid=2, nums[2]=3  < 9 -> low = 3
# low=3, high=5: mid=4, nums[4]=9 == 9 -> return 4
#
# Output: 4
#
# Not-found case: target = 2
# low=0, high=5: mid=2, 3 > 2 -> high = 1
# low=0, high=1: mid=0, -1 < 2 -> low = 1
# low=1, high=1: mid=1, 0 < 2 -> low = 2
# low=2 > high=1, stop -> return -1

if __name__ == "__main__":
    s = Solution()
    print(s.search([-1, 0, 3, 5, 9, 12], 9))   # 4
    print(s.search([-1, 0, 3, 5, 9, 12], 2))   # -1
    print(s.search([5], 5))                    # 0
