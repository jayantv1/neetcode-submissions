class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = len(temperatures) * [0]
        stack = []
        
        for ind in range(len(temperatures)):
            while stack and stack[-1][1] < temperatures[ind]:
                item = stack.pop()
                res[item[0]] = ind - item[0]

            stack.append((ind, temperatures[ind]))


        return res
            