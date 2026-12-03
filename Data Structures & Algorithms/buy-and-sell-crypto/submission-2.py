class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #dynamic
        maxP = 0
        minBuy = prices[0]

        for p in prices:
            maxP = max(maxP, p - minBuy)
            minBuy = min(minBuy, p)
        
        return maxP



        