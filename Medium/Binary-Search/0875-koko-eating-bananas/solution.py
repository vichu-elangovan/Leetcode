"""
875. Koko Eating Bananas  (Medium)
https://leetcode.com/problems/koko-eating-bananas/

Approach
--------
Koko eats at speed k bananas per hour, one pile at a time (a pile smaller
than k still takes a whole hour). Find the smallest k that finishes all
piles within h hours.
Binary search on the ANSWER (the speed), not on the array:
- If speed k works, any faster speed works too (hours never increase),
  so speeds split into "too slow" then "fast enough". We want the first
  fast-enough one.
- Search range: 1 .. max(piles). Faster than the biggest pile gains
  nothing, and max(piles) always works (h >= number of piles).
- For a candidate speed mid, the hours needed are the sum over piles of
  ceil(pile / mid). Compute the ceiling with integers:
  (pile + mid - 1) // mid
- If hours <= h: mid works. Save it and try a smaller speed (right = mid - 1).
- Otherwise it is too slow: try a bigger one (left = mid + 1).

Time:  O(n log m) - log m speeds tried, each checked in O(n) (m = max pile)
Space: O(1) - a few variables
"""


class Solution(object):
    def minEatingSpeed(self, piles, h):
        left = 1
        right = max(piles)

        answer = right

        while left <= right:
            mid = (left + right) // 2

            hours = 0

            for pile in piles:
                hours += (pile + mid - 1) // mid   # ceiling division

            if hours <= h:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer


# --- Solved example --------------------------------------------------------
# Input: piles = [3, 6, 7, 11], h = 8
# left = 1, right = 11, answer = 11
#
# mid=6: hours = 1 + 1 + 2 + 2 = 6  <= 8 -> works, answer = 6, right = 5
# mid=3: hours = 1 + 2 + 3 + 4 = 10  > 8 -> too slow, left = 4
# mid=4: hours = 1 + 2 + 2 + 3 = 8  <= 8 -> works, answer = 4, right = 3
# left=4 > right=3, stop
#
# Output: 4

if __name__ == "__main__":
    s = Solution()
    print(s.minEatingSpeed([3, 6, 7, 11], 8))        # 4
    print(s.minEatingSpeed([30, 11, 23, 4, 20], 5))  # 30
    print(s.minEatingSpeed([30, 11, 23, 4, 20], 6))  # 23
