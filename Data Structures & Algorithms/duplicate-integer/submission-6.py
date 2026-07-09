class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        num = 0
        while num <= len(nums) - 2:
            if nums[num] == nums[num + 1]:
                return True
            num += 1
        return False
        