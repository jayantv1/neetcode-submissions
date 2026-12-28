class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for ind in range(len(nums)):
            complement = target - nums[ind]
            if complement in hash_map:
                return [hash_map[complement], ind]
            else:
                hash_map[nums[ind]] = ind
            
        return []

        