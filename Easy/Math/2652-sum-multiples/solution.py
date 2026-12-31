"""
2652. Sum Multiples  (Easy)
https://leetcode.com/problems/sum-multiples/

Return the sum of all numbers from 1 to n that are divisible by 3, 5 or 7.

Method 1: check every number
----------------------------
- Go through 1 .. n. If a number is divisible by 3, 5 or 7, add it.
- Using "or" in one condition adds each number only once, even if it
  is a multiple of several of them (like 15 or 21).
Time:  O(n)
Space: O(1)

Method 2: inclusion-exclusion formula
-------------------------------------
- Sum of the multiples of k up to n:  k * m * (m + 1) / 2,  m = n // k
  (an arithmetic series k, 2k, 3k, ..., mk).
- Adding the sums for 3, 5 and 7 counts numbers divisible by two of
  them twice, so subtract the sums for 15, 21 and 35.
- Numbers divisible by all three were added three times and subtracted
  three times, so add back the sum for 105.
Time:  O(1)
Space: O(1)
"""


class Solution(object):
    # Method 1: loop
    def sumOfMultiples(self, n):
        total = 0

        for i in range(1, n + 1):
            if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
                total += i

        return total

    # Method 2: inclusion-exclusion
    def sumOfMultiplesFormula(self, n):
        def multiples_sum(k):
            m = n // k
            return k * m * (m + 1) // 2

        return (multiples_sum(3) + multiples_sum(5) + multiples_sum(7)
                - multiples_sum(15) - multiples_sum(21) - multiples_sum(35)
                + multiples_sum(105))


# --- Solved example --------------------------------------------------------
# Input: n = 7
#
# Method 1:
# i=1: no.  i=2: no.
# i=3: divisible by 3 -> total = 3
# i=4: no.
# i=5: divisible by 5 -> total = 8
# i=6: divisible by 3 -> total = 14
# i=7: divisible by 7 -> total = 21
#
# Output: 21
#
# Overlap case: n = 15 (15 is a multiple of both 3 and 5, added once)
# Method 2 for n = 10:
#   multiples of 3: 3 * (3*4/2) = 18      multiples of 15: 0
#   multiples of 5: 5 * (2*3/2) = 15      multiples of 21: 0
#   multiples of 7: 7 * (1*2/2) = 7       multiples of 35, 105: 0
#   18 + 15 + 7 = 40
#
# Output: 40

if __name__ == "__main__":
    s = Solution()
    print(s.sumOfMultiples(7))              # 21
    print(s.sumOfMultiples(10))             # 40
    print(s.sumOfMultiples(9))              # 30
    print(s.sumOfMultiplesFormula(7))       # 21
    print(s.sumOfMultiplesFormula(10))      # 40
    print(s.sumOfMultiplesFormula(1000) == s.sumOfMultiples(1000))  # True
