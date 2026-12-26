"""
1011. Capacity To Ship Packages Within D Days  (Medium)
https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Approach
--------
Packages must be shipped in the given order, and each day the ship carries
packages up to its weight capacity. Find the smallest capacity that ships
everything within `days` days.
Binary search on the ANSWER (the capacity):
- If capacity c works, any bigger capacity works too, so capacities split
  into "too small" then "big enough". We want the first big-enough one.
- Search range: max(weights) .. sum(weights).
    Lower bound: packages cannot be split, so the ship must carry the heaviest.
    Upper bound: the total weight ships everything in one day.
- Check a candidate capacity mid greedily:
    load packages in order while they fit;
    when the next package would exceed mid, start a new day with it.
    Count the days used.
- If required_days <= days: mid works. Save it and try smaller (right = mid - 1).
- Otherwise it is too small: try bigger (left = mid + 1).

Time:  O(n log s) - log s capacities tried, each checked in O(n) (s = total weight)
Space: O(1) - a few variables
"""


class Solution(object):
    def shipWithinDays(self, weights, days):
        left = max(weights)
        right = sum(weights)
        answer = right

        while left <= right:
            mid = (left + right) // 2

            required_days = 1
            current_load = 0

            for weight in weights:
                if current_load + weight > mid:
                    required_days += 1
                    current_load = weight
                else:
                    current_load += weight

            if required_days <= days:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer


# --- Solved example --------------------------------------------------------
# Input: weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5
# left = 10, right = 55, answer = 55
#
# mid=32: days used = 2   <= 5 -> works, answer = 32, right = 31
# mid=20: days used = 4   <= 5 -> works, answer = 20, right = 19
# mid=14: days used = 6    > 5 -> too small, left = 15
# mid=17: days used = 4   <= 5 -> works, answer = 17, right = 16
# mid=15: days used = 5   <= 5 -> works, answer = 15, right = 14
# left=15 > right=14, stop
#
# How capacity 15 ships the packages:
#   day 1: 1+2+3+4+5 = 15
#   day 2: 6+7       = 13
#   day 3: 8         = 8
#   day 4: 9         = 9
#   day 5: 10        = 10
#
# Output: 15

if __name__ == "__main__":
    s = Solution()
    print(s.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))  # 15
    print(s.shipWithinDays([3, 2, 2, 4, 1, 4], 3))               # 6
    print(s.shipWithinDays([1, 2, 3, 1, 1], 4))                  # 3
