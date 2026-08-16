import ast
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0
        for element in range(len(tokens)):
            if tokens[element] == "+":
                first = stack.pop()
                second = stack.pop()
                res = int(first) + int(second)
                stack.append(res)

            elif tokens[element] == "-":
                l = stack.pop()
                r = stack.pop()
                res = int(r) - int(l)
                stack.append(res)

            elif tokens[element] == "*":
                fst = stack.pop()
                snd = stack.pop()
                res = int(fst) * int(snd)
                stack.append(res)

            elif tokens[element] == "/":
                ft = stack.pop()
                sd = stack.pop()
                res = int(sd) / int(ft)
                stack.append(res)
            else:
                stack.append(int(tokens[element]))
            
        return int(stack[0])