"""
189. Rotate Array  (Medium)
https://leetcode.com/problems/rotate-array/

Approach
--------
Rotate nums to the right by k steps, in place: the last k elements move
to the front.
Three reversals do it with O(1) extra space:
1. Reverse the whole array. The last k elements are now at the front,
   but backwards, and the rest is at the back, also backwards.
2. Reverse the first k elements: that block is back in its original order.
3. Reverse the remaining n - k elements: the other block is fixed too.
- First do k %= n. Rotating by n is a full circle, so extra turns are
  wasted, and k must not be larger than the array.
- If k becomes 0, there is nothing to do.
- Alternative: nums[:] = nums[-k:] + nums[:-k] (builds new lists, O(n) space).

Time:  O(n) - each element is moved a constant number of times
Space: O(1) - in place
"""


class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k %= n

        if k == 0:
            return

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 2, 3, 4, 5, 6, 7], k = 3
# k %= 7 -> 3
#
# 1. Reverse all:          [7, 6, 5, 4, 3, 2, 1]
# 2. Reverse first 3:      [5, 6, 7, 4, 3, 2, 1]
# 3. Reverse the last 4:   [5, 6, 7, 1, 2, 3, 4]
#
# Output: [5, 6, 7, 1, 2, 3, 4]
#
# Large k: nums = [1, 2], k = 5 -> k %= 2 -> 1
# Reverse all: [2, 1]. Reverse first 1: [2, 1]. Reverse last 1: [2, 1].
#
# Output: [2, 1]

if __name__ == "__main__":
    s = Solution()

    nums = [1, 2, 3, 4, 5, 6, 7]
    s.rotate(nums, 3)
    print(nums)   # [5, 6, 7, 1, 2, 3, 4]

    nums = [-1, -100, 3, 99]
    s.rotate(nums, 2)
    print(nums)   # [3, 99, -1, -100]

    nums = [1, 2]
    s.rotate(nums, 5)
    print(nums)   # [2, 1]
