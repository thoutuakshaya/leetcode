class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        m=float('inf')
        ans=float('-inf')
        for i in range(len(prices)):
            if prices[i]<m:
                m=prices[i]
            ans=max(ans, prices[i]-m)
        return ans