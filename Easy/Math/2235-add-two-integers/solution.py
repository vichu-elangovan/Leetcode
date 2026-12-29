"""
2235. Add Two Integers  (Easy)
https://leetcode.com/problems/add-two-integers/

Approach
--------
Return the sum of two integers.
- Both numbers are in the range -100 .. 100, so a plain + is enough:
  negatives work the same way and nothing can overflow.

Time:  O(1) - one addition
Space: O(1) - no extra memory
"""


class Solution(object):
    def sum(self, num1, num2):
        return num1 + num2


# --- Solved example --------------------------------------------------------
# Input: num1 = 12, num2 = 5
# 12 + 5 = 17
#
# Output: 17
#
# Negative case: num1 = -10, num2 = 4
# -10 + 4 = -6
#
# Output: -6

if __name__ == "__main__":
    s = Solution()
    print(s.sum(12, 5))     # 17
    print(s.sum(-10, 4))    # -6
    print(s.sum(0, 0))      # 0
