class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        list_length = len(nums)
        my_list = [] 
        if len(nums) == 0:
            return 
        for i in range(list_length):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            first = i + 1
            last = list_length - 1

            while first < last:
                sum_value = nums[first] + nums[last] + nums[i]
                if sum_value < 0:
                    first = first + 1
                elif sum_value > 0:
                    last = last - 1
                else:               
                    my_list.append([nums[i], nums[first], nums[last]])
                
                    while first < last and nums[first] == nums[first + 1]:
                        first = first + 1
                    while first < last and nums[last] == nums[last - 1]:
                        last = last - 1
                    first = first + 1
                    last = last - 1
        return my_list