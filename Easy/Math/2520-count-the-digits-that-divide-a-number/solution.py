"""
2520. Count the Digits That Divide a Number  (Easy)
https://leetcode.com/problems/count-the-digits-that-divide-a-number/

Approach
--------
Count how many digits of num divide num evenly. A digit that appears
several times is counted every time.
- Peel the digits one by one from a COPY of the number:
    digit = temp % 10      (last digit)
    temp  = temp // 10     (drop the last digit)
- For each digit, check num % digit == 0, always using the ORIGINAL num.
  (Testing the shrinking temp instead would check the wrong number.)
- The problem says num has no zero digit, so there is no division by
  zero. The a != 0 guard keeps the code safe anyway.

Time:  O(log num) - one step per digit
Space: O(1) - a few variables
"""


class Solution(object):
    def countDigits(self, num):
        temp = num
        count = 0

        while temp > 0:
            a = temp % 10

            if a != 0 and num % a == 0:
                count += 1

            temp = temp // 10

        return count


# --- Solved example --------------------------------------------------------
# Input: num = 1248
#
# temp=1248: a=8, 1248 % 8 = 0 -> count = 1, temp = 124
# temp=124:  a=4, 1248 % 4 = 0 -> count = 2, temp = 12
# temp=12:   a=2, 1248 % 2 = 0 -> count = 3, temp = 1
# temp=1:    a=1, 1248 % 1 = 0 -> count = 4, temp = 0
# temp=0, stop
#
# Output: 4
#
# Repeated digit: num = 121
# temp=121: a=1, 121 % 1 = 0 -> count = 1, temp = 12
# temp=12:  a=2, 121 % 2 = 1 -> no,        temp = 1
# temp=1:   a=1, 121 % 1 = 0 -> count = 2, temp = 0
#
# Output: 2   (the digit 1 is counted twice)

if __name__ == "__main__":
    s = Solution()
    print(s.countDigits(7))      # 1
    print(s.countDigits(121))    # 2
    print(s.countDigits(1248))   # 4
