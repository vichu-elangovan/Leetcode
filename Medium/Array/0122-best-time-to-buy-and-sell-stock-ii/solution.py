"""
122. Best Time to Buy and Sell Stock II  (Medium)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/

Approach
--------
You may buy and sell as many times as you like, but you hold at most one
share at a time. Return the maximum total profit.
Greedy idea: a climb from a low to a high equals the sum of the small
day-to-day rises in between. So:
- Compare each day with the day before (prev).
- If today is higher, add the difference to the total.
- If today is lower or equal, add nothing (we would not hold through a fall).
- Update prev to today's price and continue.
- The total of all positive steps is the best profit.
- Compare with 121: there only ONE trade is allowed, so it tracks the
  minimum price; here every rise is collected.

Time:  O(n) - one pass
Space: O(1) - two variables
"""


class Solution(object):
    def maxProfit(self, prices):
        prev = prices[0]
        total_profit = 0

        for price in prices:
            gain = max(0, price - prev)
            total_profit += gain
            prev = price

        return total_profit


# --- Solved example --------------------------------------------------------
# Input: prices = [7, 1, 5, 3, 6, 4]
# prev = 7, total = 0
#
# price=7: gain 0,  total 0, prev 7
# price=1: gain 0 (fall),  total 0, prev 1
# price=5: gain 4,  total 4, prev 5    (buy at 1, sell at 5)
# price=3: gain 0 (fall),  total 4, prev 3
# price=6: gain 3,  total 7, prev 6    (buy at 3, sell at 6)
# price=4: gain 0 (fall),  total 7, prev 4
#
# Output: 7
#
# Steady climb: [1, 2, 3, 4, 5]
# gains 1 + 1 + 1 + 1 = 4 (same as buying at 1 and selling at 5)
#
# Output: 4

if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))   # 7
    print(s.maxProfit([1, 2, 3, 4, 5]))      # 4
    print(s.maxProfit([7, 6, 4, 3, 1]))      # 0
