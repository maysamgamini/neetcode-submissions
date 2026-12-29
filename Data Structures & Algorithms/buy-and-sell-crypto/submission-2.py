class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_left = prices[0]
        max_profit = 0
        n = len(prices)
        for i in range(1, n):
            max_profit = max(max_profit, prices[i] - min_left)
            min_left = min(min_left,prices[i])
            
        return max_profit


        