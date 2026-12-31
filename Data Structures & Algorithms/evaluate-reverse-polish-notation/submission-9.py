class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = int(tokens[0])
        for ind in range(len(tokens)):
            if tokens[ind] == '+' or tokens[ind] == '-' or tokens[ind] == '*' or tokens[ind] == '/':
                if stack:
                    val_one = stack.pop()
                    val_two = stack.pop()
                    if tokens[ind] == '+':
                        res = int(val_one) + int(val_two)
                    elif tokens[ind] == '-':
                        res = (int(val_two) - int(val_one))
                    elif tokens[ind] == '*':
                        res = (int(val_one) * int(val_two))
                    elif tokens[ind] == '/':
                        res = (int(val_two) / int(val_one))

                    stack.append(res)

            else:
                stack.append(tokens[ind])

        return int(res)