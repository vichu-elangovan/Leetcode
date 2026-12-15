"""
209. Minimum Size Subarray Sum  (Medium)
https://leetcode.com/problems/minimum-size-subarray-sum/

Approach
--------
Find the shortest contiguous subarray whose sum is >= target.
All numbers are positive, so a sliding window works.
- Grow the window with right and add nums[right] to current_sum.
- While current_sum >= target, the window is good. Record its length
  as a candidate, then shrink from the left (subtract nums[left],
  move left forward) to try for an even shorter one.
- The inner loop is a while, not an if: one new element can allow
  several elements to leave from the left.
- If no window ever reached the target, min_length stays infinity,
  so return 0.
- Needs positive numbers. With negatives, shrinking could raise the
  sum and the window logic breaks (use prefix sums + hash map, as in 560).

Time:  O(n) - right and left each only move forward
Space: O(1) - a few variables
"""


class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = 0
        current_sum = 0
        min_length = float('inf')

        for right in range(len(nums)):
            current_sum += nums[right]

            while current_sum >= target:
                window_length = right - left + 1
                min_length = min(min_length, window_length)

                current_sum -= nums[left]
                left += 1

        if min_length == float('inf'):
            return 0

        return min_length


# --- Solved example --------------------------------------------------------
# Input: target = 7, nums = [2, 3, 1, 2, 4, 3]
#
# r=0: sum=2                          < 7
# r=1: sum=5                          < 7
# r=2: sum=6                          < 7
# r=3: sum=8 >= 7: len 4 [2,3,1,2],   min=4. drop 2 -> sum=6, left=1
# r=4: sum=10 >= 7: len 4 [3,1,2,4],  min=4. drop 3 -> sum=7, left=2
#      sum=7 >= 7:  len 3 [1,2,4],    min=3. drop 1 -> sum=6, left=3
# r=5: sum=9 >= 7: len 3 [2,4,3],     min=3. drop 2 -> sum=7, left=4
#      sum=7 >= 7:  len 2 [4,3],      min=2. drop 4 -> sum=3, left=5
#
# Output: 2   (the subarray [4, 3])

if __name__ == "__main__":
    s = Solution()
    print(s.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]))   # 2
    print(s.minSubArrayLen(4, [1, 4, 4]))            # 1
    print(s.minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1]))  # 0
