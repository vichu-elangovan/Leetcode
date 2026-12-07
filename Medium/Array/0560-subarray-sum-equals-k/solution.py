"""
560. Subarray Sum Equals K  (Medium)
https://leetcode.com/problems/subarray-sum-equals-k/

Approach
--------
Let prefix[i] be the sum of nums[0..i]. A subarray (j+1 .. i) sums to k
exactly when prefix[i] - prefix[j] == k, i.e. prefix[j] == prefix[i] - k.
- Walk through nums keeping current_sum (the running prefix sum).
- required = current_sum - k. Every earlier prefix equal to `required`
  marks the start of one valid subarray ending here, so add
  prefix_count[required] to the answer.
- Then record current_sum in the map (lookup BEFORE update, so we never
  match the current position with itself).
- Start with {0: 1} for the empty prefix, so subarrays starting at
  index 0 are counted.
- Sliding window does not work because nums can contain negatives.

Time:  O(n) - one pass, O(1) average per dictionary operation
Space: O(n) - up to n distinct prefix sums
"""


class Solution:
    def subarraySum(self, nums, k):
        prefix_count = {0: 1}
        current_sum = 0
        count = 0

        for num in nums:
            current_sum += num

            required = current_sum - k

            if required in prefix_count:
                count += prefix_count[required]

            if current_sum in prefix_count:
                prefix_count[current_sum] += 1
            else:
                prefix_count[current_sum] = 1

        return count


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 2, 3], k = 3
# prefix_count = {0: 1}, current_sum = 0, count = 0
#
# num=1: sum=1, required=1-3=-2 -> not found.      map={0:1, 1:1}
# num=2: sum=3, required=3-3=0  -> found 1, count=1 ([1,2]).
#                                                  map={0:1, 1:1, 3:1}
# num=3: sum=6, required=6-3=3  -> found 1, count=2 ([3]).
#                                                  map={0:1, 1:1, 3:1, 6:1}
#
# Output: 2   (subarrays [1,2] and [3])

if __name__ == "__main__":
    s = Solution()
    print(s.subarraySum([1, 1, 1], 2))   # 2
    print(s.subarraySum([1, 2, 3], 3))   # 2
    print(s.subarraySum([1, -1, 0], 0))  # 3
