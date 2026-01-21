class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_price = prices[0]
        current_profit = 0
        for i in range(1,len(prices)):
            if prices[i] - prices[i-1] < 0:
                min_price = prices[i]
                profit += current_profit
                current_profit = 0
            if i == len(prices) - 1:
                current_profit = prices[i] - min_price
                profit += current_profit
            else:
                current_profit = prices[i] - min_price
        return profit
