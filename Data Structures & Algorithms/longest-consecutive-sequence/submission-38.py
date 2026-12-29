class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        counter = 1
        best = 0

        if not nums:
            return best
            
        for ind in range(len(nums) - 1):
            print(counter)
            if abs(nums[ind + 1] - nums[ind]) == 1:
                counter += 1
            elif nums[ind] == nums[ind + 1]:
                continue
            else:
                best = max(counter, best)
                counter = 1

        best = max(best, counter)
        return best