"""
525. Contiguous Array  (Medium)
https://leetcode.com/problems/contiguous-array/

Approach
--------
We want the longest subarray with equal numbers of 0s and 1s.
- Treat each 0 as -1 and each 1 as +1. Then "equal 0s and 1s" means
  the subarray sums to 0.
- Keep a running sum. If the same running sum appears at index j and
  later at index i, the elements between them add up to 0, so
  the subarray (j+1 .. i) is balanced, with length i - j.
- Store only the FIRST index where each sum appears. The earliest index
  gives the longest length, so never overwrite it.
- Start with {0: -1}: the empty prefix before index 0, so subarrays
  that start at index 0 are counted.

Time:  O(n) - one pass, O(1) average per dictionary operation
Space: O(n) - up to n distinct running sums
"""


class Solution:
    def findMaxLength(self, nums):
        first_seen = {0: -1}

        current_sum = 0
        max_length = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                current_sum -= 1
            else:
                current_sum += 1

            if current_sum in first_seen:
                length = i - first_seen[current_sum]
                if length > max_length:
                    max_length = length
            else:
                first_seen[current_sum] = i

        return max_length


# --- Solved example --------------------------------------------------------
# Input: nums = [0, 1, 0]
# first_seen = {0: -1}, current_sum = 0, max_length = 0
#
# i=0: num=0 -> sum=-1. Not seen -> first_seen = {0:-1, -1:0}
# i=1: num=1 -> sum=0.  Seen at -1 -> length = 1-(-1) = 2, max_length=2
# i=2: num=0 -> sum=-1. Seen at 0  -> length = 2-0    = 2, max_length=2
#
# Output: 2   (subarray [0, 1] or [1, 0])

if __name__ == "__main__":
    s = Solution()
    print(s.findMaxLength([0, 1]))              # 2
    print(s.findMaxLength([0, 1, 0]))           # 2
    print(s.findMaxLength([0, 0, 1, 0, 0, 0, 1, 1]))  # 6
