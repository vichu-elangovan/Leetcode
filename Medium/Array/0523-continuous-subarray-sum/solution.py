"""
523. Continuous Subarray Sum  (Medium)
https://leetcode.com/problems/continuous-subarray-sum/

Approach
--------
We need a subarray of length >= 2 whose sum is a multiple of k.
- Two prefix sums with the same remainder mod k mean the elements
  between them sum to a multiple of k.
- Keep a running prefix_sum and remainder = prefix_sum % k.
- Store the FIRST index where each remainder appears (earliest index
  gives the longest subarray, so never overwrite it).
- If the remainder was seen at index j and i - j >= 2, the subarray
  (j+1 .. i) has length >= 2 and sums to a multiple of k. Return True.
- Start with {0: -1}: the empty prefix, so subarrays starting at
  index 0 are counted.

Time:  O(n) - one pass, O(1) average per dictionary operation
Space: O(min(n, k)) - at most k different remainders
"""


class Solution:
    def checkSubarraySum(self, nums, k):
        remainder_index = {0: -1}
        prefix_sum = 0

        for i in range(len(nums)):
            prefix_sum += nums[i]
            remainder = prefix_sum % k

            if remainder in remainder_index:
                if i - remainder_index[remainder] >= 2:
                    return True
            else:
                remainder_index[remainder] = i

        return False


# --- Solved example --------------------------------------------------------
# Input: nums = [23, 2, 4, 6, 7], k = 6
# remainder_index = {0: -1}, prefix_sum = 0
#
# i=0: sum=23, rem=5. Not seen -> store.        {0:-1, 5:0}
# i=1: sum=25, rem=1. Not seen -> store.        {0:-1, 5:0, 1:1}
# i=2: sum=29, rem=5. Seen at 0, gap = 2-0 = 2 >= 2 -> return True
#      (subarray [2, 4] sums to 6)
#
# Output: True

if __name__ == "__main__":
    s = Solution()
    print(s.checkSubarraySum([23, 2, 4, 6, 7], 6))  # True
    print(s.checkSubarraySum([23, 2, 6, 4, 7], 13)) # False
    print(s.checkSubarraySum([5, 0, 0, 0], 3))      # True
