"""
303. Range Sum Query - Immutable  (Easy)
https://leetcode.com/problems/range-sum-query-immutable/

Approach
--------
Many queries ask for the sum of nums[left..right], so we precompute
once and answer each query in constant time.
- In __init__, build a prefix array: prefix[i] = nums[0] + ... + nums[i].
- sum(left..right) = prefix[right] - prefix[left - 1]
  (prefix[right] includes everything up to right, and subtracting
  prefix[left - 1] removes everything before left).
- If left == 0 there is nothing to remove, so return prefix[right].
  (Without this guard, prefix[-1] would wrap to the last element in Python.)

Time:  O(n) to build, O(1) per sumRange query
Space: O(n) - the prefix array
"""


class NumArray(object):

    def __init__(self, nums):
        self.prefix = []
        total = 0

        for num in nums:
            total += num
            self.prefix.append(total)

    def sumRange(self, left, right):
        if left == 0:
            return self.prefix[right]

        return self.prefix[right] - self.prefix[left - 1]


# --- Solved example --------------------------------------------------------
# Input: nums = [-2, 0, 3, -5, 2, -1]
#
# Build prefix:
# total: -2 -> -2 -> 1 -> -4 -> -2 -> -3
# prefix = [-2, -2, 1, -4, -2, -3]
#
# sumRange(0, 2): left == 0 -> prefix[2] = 1
#                 check: -2 + 0 + 3 = 1
# sumRange(2, 5): prefix[5] - prefix[1] = -3 - (-2) = -1
#                 check: 3 + -5 + 2 + -1 = -1
# sumRange(0, 5): left == 0 -> prefix[5] = -3
#                 check: -2 + 0 + 3 - 5 + 2 - 1 = -3

if __name__ == "__main__":
    obj = NumArray([-2, 0, 3, -5, 2, -1])
    print(obj.sumRange(0, 2))  # 1
    print(obj.sumRange(2, 5))  # -1
    print(obj.sumRange(0, 5))  # -3
