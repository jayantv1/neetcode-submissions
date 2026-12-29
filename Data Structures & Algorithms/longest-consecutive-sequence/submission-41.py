class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        print(nums)
        best = 0
        for num in nums:
            count = 1
            if num - 1 not in nums:
                current = num
                count = 1
                while current + 1 in nums:
                    current += 1
                    count += 1
                best = max(best, count) 

        return best