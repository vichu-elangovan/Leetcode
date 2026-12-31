"""
1486. XOR Operation in an Array  (Easy)
https://leetcode.com/problems/xor-operation-in-an-array/

Approach
--------
The array is nums[i] = start + 2 * i for i in 0 .. n - 1.
Return the bitwise XOR of all its elements.
- No need to build the array: compute each value on the fly.
- Keep a running XOR, ans, starting at 0 (0 ^ x = x, so the first value
  passes through unchanged).
- For each i, do ans ^= start + 2 * i.
- XOR facts that make this work: x ^ x = 0, x ^ 0 = x, and the order of
  the operands does not matter.

Time:  O(n) - one pass
Space: O(1) - one variable
"""


class Solution(object):
    def xorOperation(self, n, start):
        ans = 0

        for i in range(n):
            ans ^= start + 2 * i

        return ans


# --- Solved example --------------------------------------------------------
# Input: n = 5, start = 0
# nums = [0, 2, 4, 6, 8]
#
# i=0: ans = 0 ^ 0 = 0
# i=1: ans = 0 ^ 2 = 2
# i=2: ans = 2 ^ 4 = 6
# i=3: ans = 6 ^ 6 = 0     (a value XORed with itself cancels out)
# i=4: ans = 0 ^ 8 = 8
#
# Output: 8
#
# Second example: n = 4, start = 3
# nums = [3, 5, 7, 9]
# 3 ^ 5 = 6, 6 ^ 7 = 1, 1 ^ 9 = 8
#
# Output: 8

if __name__ == "__main__":
    s = Solution()
    print(s.xorOperation(5, 0))    # 8
    print(s.xorOperation(4, 3))    # 8
    print(s.xorOperation(1, 7))    # 7
    print(s.xorOperation(10, 5))   # 2
