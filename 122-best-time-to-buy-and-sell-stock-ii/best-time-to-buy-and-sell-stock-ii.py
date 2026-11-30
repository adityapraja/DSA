class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = prices[0]
        profit = 0

        for i in range(len(prices)):
            if buy < prices[i]:
                profit += prices[i] - buy
                buy = prices[i]
            else:
                buy = prices[i]
            

        return profit