class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        res = 0
        anchor = prices[n - 1]

        for i in range(n - 2, -1, -1):
            if prices[i] > anchor:
                anchor = prices[i]
            else:
                res = max(res, anchor - prices[i])
        
        return res