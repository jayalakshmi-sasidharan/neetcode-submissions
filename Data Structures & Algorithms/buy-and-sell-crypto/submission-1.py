class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        maxProf = 0
        while r < len(prices):
            if (prices[r] - prices[l]) <= 0:
                l = r
            else:
                profit = prices[r] - prices[l]
                maxProf = max(profit, maxProf)
            r+= 1
        
        return maxProf



            


        