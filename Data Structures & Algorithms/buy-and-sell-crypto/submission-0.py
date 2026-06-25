class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0
        cur_profit = 0

        buy = 0
        sell = 1

        while sell < len(prices):
            if prices[sell] - prices[buy] < 0:
                cur_profit = 0
                buy = sell
            else:
                cur_profit = prices[sell] - prices[buy]
                max_profit = max(cur_profit, max_profit)
            sell += 1

        return max_profit
        