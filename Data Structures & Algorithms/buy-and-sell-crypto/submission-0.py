class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        min_value_so_far = prices[0]

        for i in range(1, len(prices)):
            profit = prices[i] - min_value_so_far
            if profit > max_profit:
                max_profit = profit
            if prices[i] < min_value_so_far:
                min_value_so_far = prices[i]
        
        return max_profit
            