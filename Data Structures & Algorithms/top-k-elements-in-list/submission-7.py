class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        stack = []
        freq = {}
        res = []
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        for ind, val in freq.items():
            stack.append((ind, val))
        

        stack = sorted(stack, key=lambda x: x[1], reverse=True)

        for key, val in stack:
            k -= 1
            if k >= 0:
                res.append(key)


        
        return res
