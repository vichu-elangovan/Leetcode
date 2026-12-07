"""
238. Product of Array Except Self  (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Approach
--------
answer[i] = (product of everything left of i) * (product of everything right of i).
We can't use division (and zeros would break it anyway), so we build it in two passes.
- Pass 1 (left to right): result[i] = product of nums[0..i-1].
  Keep a running `prefix`, store it, then multiply nums[i] into it.
- Pass 2 (right to left): multiply result[i] by `suffix`, the product of
  nums[i+1..n-1], then multiply nums[i] into suffix.
- Zeros work automatically because we never divide.

Time:  O(n) - two passes
Space: O(1) extra - result is the required output, only two variables on top
"""


class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        # First pass: prefix products
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        # Second pass: suffix products
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 2, 3, 4]
#
# Pass 1 (prefix, left to right):
# i=0: result[0]=1,  prefix=1*1=1
# i=1: result[1]=1,  prefix=1*2=2
# i=2: result[2]=2,  prefix=2*3=6
# i=3: result[3]=6,  prefix=6*4=24
# result = [1, 1, 2, 6]
#
# Pass 2 (suffix, right to left):
# i=3: result[3]=6*1=6,   suffix=1*4=4
# i=2: result[2]=2*4=8,   suffix=4*3=12
# i=1: result[1]=1*12=12, suffix=12*2=24
# i=0: result[0]=1*24=24, suffix=24*1=24
#
# Output: [24, 12, 8, 6]

if __name__ == "__main__":
    s = Solution()
    print(s.productExceptSelf([1, 2, 3, 4]))      # [24, 12, 8, 6]
    print(s.productExceptSelf([-1, 1, 0, -3, 3])) # [0, 0, 9, 0, 0]
