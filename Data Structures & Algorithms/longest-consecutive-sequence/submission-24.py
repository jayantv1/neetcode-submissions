class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        longest_length = 0

        unique_set = set(nums)
        for num in unique_set:
            if num - 1 not in unique_set:
                current_length = 0
                start = num
                while start in unique_set:
                    current_length += 1
                    start += 1
                longest_length = max(longest_length, current_length)
        longest_length = max(longest_length, current_length)
        return longest_length