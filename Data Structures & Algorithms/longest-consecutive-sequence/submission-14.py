class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        numSet = set(nums)

        for num in numSet:
            n = 1
            while (num + n) in numSet: 
                n += 1

            res = max(res, n)

        return res
                
