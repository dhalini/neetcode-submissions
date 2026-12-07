class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i in range(0,len(prices)):
            j = i+1
            while (j<len(prices)):
                if(prices[i] < prices[j]):
                    profit = prices[j] - prices[i]
                    max_profit = max(profit, max_profit)
                    j=j+1
                else:
                    break
            
            i = j
        return max_profit
            