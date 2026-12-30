class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        mini = float('inf')

        for ind, val in enumerate(prices):
            mini = min(prices[ind], mini)
            diff = prices[ind] - mini
            best = max(diff, best)



        return best