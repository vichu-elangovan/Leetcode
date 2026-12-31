"""
2535. Difference Between Element Sum and Digit Sum of an Array  (Easy)
https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/

Approach
--------
Return |element sum - digit sum|:
  element sum = the sum of the numbers themselves
  digit sum   = the sum of every digit of every number
- Do both in one pass over nums.
- For each num: add it to the element sum FIRST, then peel its digits
  with % 10 (last digit) and // 10 (drop it) and add them to the digit
  sum. Peeling shrinks num to 0, so the order matters.
- Return abs(element - digit). All numbers are positive, so the element
  sum is never smaller than the digit sum and abs is only for safety.

Time:  O(n log m) - n numbers, about log10(m) digits each (m = largest number)
Space: O(1) - two counters
"""


class Solution(object):
    def differenceOfSum(self, nums):
        element = 0
        digit = 0

        for num in nums:
            element += num

            while num > 0:
                digit += num % 10
                num = num // 10

        return abs(element - digit)


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 15, 6, 3]
#
# num=1:  element = 1.   digits: 1            -> digit = 1
# num=15: element = 16.  digits: 5, 1         -> digit = 7
# num=6:  element = 22.  digits: 6            -> digit = 13
# num=3:  element = 25.  digits: 3            -> digit = 16
#
# |25 - 16| = 9
#
# Output: 9

if __name__ == "__main__":
    s = Solution()
    print(s.differenceOfSum([1, 15, 6, 3]))   # 9
    print(s.differenceOfSum([1, 2, 3, 4]))    # 0
    print(s.differenceOfSum([10, 20]))        # 27
