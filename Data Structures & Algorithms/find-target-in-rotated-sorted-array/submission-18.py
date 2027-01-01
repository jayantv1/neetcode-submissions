class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            print(mid)

            if nums[mid] != target:
                if target == nums[left]:
                    return left
                elif target == nums[right]:
                    return right

                elif abs(nums[mid] - nums[left]) < abs(nums[mid] - nums[right]):
                    left += 1
                elif abs(nums[mid] - nums[left]) == abs(nums[mid] - nums[right]):
                    if nums[mid] < target:
                        left += 1
                    else:
                        right -= 1
                else:
                    right -= 1
            
            # elif nums[mid] > target: 
            #     if abs(nums[mid] - nums[left]) < abs(nums[mid] - nums[right]):
            #         left += 1
            #     else:
            #         right -= 1

            else:
                if nums[mid] == target:
                    return mid

        return -1