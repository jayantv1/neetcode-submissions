class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        prefix = len(nums) * [0]
        postfix = len(nums) * [0]
        res = len(nums) * [0]

        for num in range(len(nums)):
            product *= nums[num]
            prefix[num] = product


        product = 1
        for num in range(len(nums) - 1, - 1, -1):
            product *= nums[num]
            postfix[num] = product
        

        for num in range(len(res)):
            if num == 0:
                res[num] = postfix[num + 1]
            elif num == len(res) - 1:
                res[num] = prefix[num - 1]
            else:
                res[num] = prefix[num - 1] * postfix[num + 1]
        
        


        

        return res

