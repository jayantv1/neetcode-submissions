class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map1 = {} # val: index, value mapped to index
        for i, value in enumerate(nums): # traverses array, which creates variables for both index and the value
            difference = target - value # calculates the complement value needed in map
            if difference in map1:
                return [map1[difference], i]
            map1[value] = i
        return []