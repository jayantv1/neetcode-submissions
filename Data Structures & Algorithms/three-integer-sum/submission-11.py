class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sliding window problem
        my_list = []
        nums = sorted(nums)
        for element in range(len(nums) - 1):
            if nums[element] > 0 and nums[element] == nums[element - 1]:
                continue
            left = element + 1
            right = len(nums) - 1
            while left < right:
                sum = nums[element] + nums[left] + nums[right]
                if sum > 0:
                    right -= 1
                elif sum < 0:
                    left += 1
                else:
                    if [nums[element], nums[left], nums[right]] not in my_list:
                        my_list.append([nums[element], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return my_list
                    
