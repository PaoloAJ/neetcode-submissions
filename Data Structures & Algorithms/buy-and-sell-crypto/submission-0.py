class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = 1
        maxProfit = 0
        lowestPrice = prices[0]

        while sell < len(prices):
            profit = prices[sell] - prices[buy]
            if profit > 0 and profit > maxProfit:
                maxProfit = profit
            
            if prices[sell] < lowestPrice and sell != len(prices) - 1:
                buy = sell
                lowestPrice = prices[sell]
            sell += 1

        return maxProfit