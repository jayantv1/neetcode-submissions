class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {']': '[', '}': '{', ')': '('}

        for ind in range(len(s)):
            if s[ind] not in mapping:
                stack.append(s[ind])
            else:
                if stack:
                    if stack[-1] == mapping[s[ind]]:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        
        if len(stack) == 0:
            return True
        else:
            return False