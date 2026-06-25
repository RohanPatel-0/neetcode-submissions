class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit = 0
        max_profit = 0
        left, right = 0, 0
    

        while right < len(prices):
            if prices[left] <= prices[right]:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            elif prices[right] < prices[left]:
                left = right
            right += 1

        return max_profit 

        