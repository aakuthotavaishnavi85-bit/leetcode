class Solution:
    def maxProfit(self,prices: List[int]) -> int:
        mini=prices[0]
        max_profit=0
        for i in range(1,len(prices)):
            profit=prices[i]-mini
            max_profit=max(profit,max_profit)
            mini=min(prices[i],mini)
        return max_profit
            