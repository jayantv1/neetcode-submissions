class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        h_map = {}

        for ind in range(len(numbers)):
            complement = target - numbers[ind]
            if complement in h_map:
                return [h_map[complement] + 1, ind + 1]
                break
            
            h_map[numbers[ind]] = ind
        return []
        