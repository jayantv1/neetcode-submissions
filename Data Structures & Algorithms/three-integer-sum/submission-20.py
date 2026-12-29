class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        visited = set()
        nums = sorted(nums)

        for pointer in range(len(nums) - 2):
            path = []

            left = pointer + 1
            right = len(nums) - 1

            
            while left < right:

                if nums[pointer] + nums[left] + nums[right] == 0:
                    path.append(nums[pointer])
                    path.append(nums[left])
                    path.append(nums[right])



                    if tuple(path) not in visited:
                        res.append(path)
                        visited.add(tuple(path))
                        path = []
                    else:
                        path = []
                    
                    left += 1
                    right -= 1

                    
                
                elif nums[pointer] + nums[left] + nums[right] > 0:
                    right -= 1

                else:
                    left += 1

            while left < right and nums[left] == nums[left + 1]:
                    left += 1
                    
            while left < right and nums[right] == nums[right - 1]:
                    right -= 1

        return res


