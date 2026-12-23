"""
35. Search Insert Position  (Easy)
https://leetcode.com/problems/search-insert-position/

Approach
--------
In a sorted array of distinct numbers, return the index of target, or the
index where it would be inserted to keep the array sorted. O(log n).
- Run a normal binary search on [left .. right].
- If nums[mid] == target, return mid.
- If nums[mid] < target, go right: left = mid + 1.
- If nums[mid] > target, go left:  right = mid - 1.
- Meaning of the pointers: everything before left is smaller than target,
  everything after right is bigger. When the loop ends, left = right + 1,
  so left is the first position whose value is not smaller than target.
  That is exactly the insert position, so return left.
- It also covers the edges: left stays 0 if target is smaller than
  everything, and reaches len(nums) if it is bigger than everything.

Time:  O(log n) - the range halves every step
Space: O(1) - a few variables
"""


class Solution(object):
    def searchInsert(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                left = mid + 1

            if nums[mid] > target:
                right = mid - 1

        return left


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 3, 5, 6], target = 2
#
# left=0, right=3: mid=1, nums[1]=3 > 2 -> right = 0
# left=0, right=0: mid=0, nums[0]=1 < 2 -> left = 1
# left=1 > right=0, stop -> return left = 1
#
# Output: 1   (2 would go between 1 and 3)
#
# Found case: target = 5
# left=0, right=3: mid=1, 3 < 5 -> left = 2
# left=2, right=3: mid=2, 5 == 5 -> return 2
#
# Bigger than everything: target = 7
# mid=1 (3) < 7 -> left=2; mid=2 (5) < 7 -> left=3; mid=3 (6) < 7 -> left=4
# left=4 > right=3, stop -> return 4   (insert at the end)

if __name__ == "__main__":
    s = Solution()
    print(s.searchInsert([1, 3, 5, 6], 5))   # 2
    print(s.searchInsert([1, 3, 5, 6], 2))   # 1
    print(s.searchInsert([1, 3, 5, 6], 7))   # 4
    print(s.searchInsert([1, 3, 5, 6], 0))   # 0
