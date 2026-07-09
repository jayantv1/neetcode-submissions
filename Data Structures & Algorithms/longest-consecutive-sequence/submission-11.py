class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        current_num = 0
        current_streak = 0
        longest_streak = 0

        for num in nums:
            if num - 1 not in nums:
                current_num = num
                current_streak = 1
            
            while current_num + 1 in nums:
                current_num = current_num + 1
                current_streak = current_streak + 1
                if current_streak > longest_streak:
                    longest_streak = current_streak
        return max(longest_streak, current_streak)