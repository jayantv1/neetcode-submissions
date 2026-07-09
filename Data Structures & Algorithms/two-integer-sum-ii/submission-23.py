class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # left = 0
        # right = len(numbers) - 1
        # while left < right:
        #     if numbers[left] + numbers[right] > target:
        #         right -= 1
        #     elif numbers[left] + numbers[right] < target:
        #         left += 1
        #     else:
        #         return [left + 1, right + 1]

        # return []
        h_map = {}
        for idx in range(len(numbers)):
            difference = target - numbers[idx]
            if difference in h_map:
                return [h_map[difference] + 1, idx + 1]
            else:
                h_map[numbers[idx]] = idx

        return []
