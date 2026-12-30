"""
258. Add Digits  (Easy)
https://leetcode.com/problems/add-digits/

Approach
--------
Keep adding the digits of num until a single digit is left.
Method 1: simulate the process
- While num has more than one digit (num >= 10):
    add up its digits (peel them with % 10 and // 10)
    and make that sum the new num.
- When num < 10, it is the answer. (0 never enters the loop, so it is
  returned as 0.)
Time:  O(log n) per round, and the number shrinks very fast
Space: O(1)

Method 2: digital root formula (O(1))
- A number and its digit sum leave the same remainder when divided by 9,
  so repeated digit sums never change num % 9.
- The result is 0 for num = 0, otherwise 1 + (num - 1) % 9.
  (Multiples of 9 give 9, not 0, which is what the "1 + (num - 1)" shift fixes.)
Time:  O(1)
Space: O(1)
"""


class Solution(object):
    # Method 1: simulate
    def addDigits(self, num):
        while num >= 10:
            total = 0

            while num > 0:
                total += num % 10
                num = num // 10

            num = total

        return num

    # Method 2: digital root formula
    def addDigitsFormula(self, num):
        if num == 0:
            return 0

        return 1 + (num - 1) % 9


# --- Solved example --------------------------------------------------------
# Input: num = 38
#
# Method 1:
# 38 >= 10: digits 3 + 8 = 11, num = 11
# 11 >= 10: digits 1 + 1 = 2,  num = 2
# 2 < 10, stop
#
# Method 2:
# 1 + (38 - 1) % 9 = 1 + 37 % 9 = 1 + 1 = 2
#
# Output: 2
#
# Multiple of 9: num = 18
# Method 1: 1 + 8 = 9. Method 2: 1 + 17 % 9 = 1 + 8 = 9.
#
# Output: 9

if __name__ == "__main__":
    s = Solution()
    print(s.addDigits(38))          # 2
    print(s.addDigits(0))           # 0
    print(s.addDigits(18))          # 9
    print(s.addDigitsFormula(38))   # 2
    print(s.addDigitsFormula(0))    # 0
    print(s.addDigitsFormula(18))   # 9
