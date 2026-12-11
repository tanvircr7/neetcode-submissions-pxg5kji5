class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        memo = {}

        def f(i, holding):

            if i==len(prices):
                return 0
            
            if (i,holding) in memo:
                return memo[(i,holding)]
            
            donothing, buy, sell, res = 0, 0, 0, 0
            donothing = f(i+1, holding)
            if holding == False:
                buy = f(i+1, True) - prices[i]
            else:
                sell = f(i+1, False) + prices[i]
            
            res = max(donothing, buy, sell)
            memo[(i,holding)] = res
            return res
        
        return f(0, False)