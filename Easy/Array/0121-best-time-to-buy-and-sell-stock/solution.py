"""
121. Best Time to Buy and Sell Stock  (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Approach
--------
Buy on one day and sell on a LATER day to get the biggest profit.
Return 0 if no profit is possible.
- If you sell today, the best day to have bought is the cheapest day
  before today. So keep the lowest price seen so far (min_price).
- For each price: profit = price - min_price. Keep the biggest profit.
- Then update min_price. Computing the profit first keeps the buy day
  before the sell day.
- max_profit starts at 0, so falling prices give 0 (no trade).
- Brute force (every buy/sell pair) would be O(n^2).

Time:  O(n) - one pass
Space: O(1) - two variables
"""


class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            profit = price - min_price
            max_profit = max(max_profit, profit)
            min_price = min(min_price, price)

        return max_profit


# --- Solved example --------------------------------------------------------
# Input: prices = [7, 1, 5, 3, 6, 4]
# min_price = 7, max_profit = 0
#
# price=7: profit 0,  max_profit 0, min_price 7
# price=1: profit -6, max_profit 0, min_price 1
# price=5: profit 4,  max_profit 4, min_price 1
# price=3: profit 2,  max_profit 4, min_price 1
# price=6: profit 5,  max_profit 5, min_price 1
# price=4: profit 3,  max_profit 5, min_price 1
#
# Output: 5   (buy at 1, sell at 6)
#
# Falling prices: [7, 6, 4, 3, 1]
# every profit is 0 or negative, so max_profit stays 0.
#
# Output: 0

if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))   # 5
    print(s.maxProfit([7, 6, 4, 3, 1]))      # 0
    print(s.maxProfit([2, 4, 1]))            # 2
