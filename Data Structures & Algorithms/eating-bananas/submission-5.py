from math import ceil
class Solution:
    def check(self, piles, k, h):
        hours = 0
        for i in range(len(piles)):
            hours += math.ceil(float(piles[i]) / k)
        
        # print(hours)
        return hours <= h
        

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = pow(10, 9)
        ans = 0

        while left <= right:
            k = (left + right) // 2

            if self.check(piles, k, h):
                ans = k
                right = k - 1
            else:
                left = k + 1

        return ans

