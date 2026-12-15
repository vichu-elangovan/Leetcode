"""
643. Maximum Average Subarray I  (Easy)
https://leetcode.com/problems/maximum-average-subarray-i/

Approach
--------
Find the contiguous subarray of length k with the largest average.
- All windows have the same length k, so the biggest SUM is also the
  biggest average. Work with sums and divide once at the end.
- Compute the sum of the first k elements: that is the first window.
- Slide the window one step right at a time:
    add the new element entering on the right (nums[i])
    subtract the element leaving on the left (nums[i - k])
  This updates the sum in O(1) instead of re-adding k numbers.
- Track the maximum window sum, then return max_sum / k.

Time:  O(n) - one pass
Space: O(1) - a few variables
"""


class Solution:
    def findMaxAverage(self, nums, k):
        window_sum = sum(nums[:k])
        max_sum = window_sum

        for i in range(k, len(nums)):
            window_sum += nums[i]
            window_sum -= nums[i - k]

            max_sum = max(max_sum, window_sum)

        return max_sum / float(k)


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 12, -5, -6, 50, 3], k = 4
#
# First window [1, 12, -5, -6]: window_sum = 2, max_sum = 2
#
# i=4: add 50, remove nums[0]=1  -> window_sum = 51  ([12, -5, -6, 50])
#      max_sum = 51
# i=5: add 3,  remove nums[1]=12 -> window_sum = 42  ([-5, -6, 50, 3])
#      max_sum stays 51
#
# Output: 51 / 4 = 12.75

if __name__ == "__main__":
    s = Solution()
    print(s.findMaxAverage([1, 12, -5, -6, 50, 3], 4))  # 12.75
    print(s.findMaxAverage([5], 1))                     # 5.0
    print(s.findMaxAverage([-1, -2, -3], 2))            # -1.5
