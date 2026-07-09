class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        for x in range(len(nums) - 2): 
            if x > 0 and nums[x] == nums[x - 1]:
                continue

            left = x + 1
            right = len(nums) - 1
            while left < right:
                if nums[left] + nums[right] + nums[x] < 0:
                    left += 1
                elif nums[left] + nums[right] + nums[x] > 0:
                    right -= 1
                else:
                    res.append([nums[x], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
        return res