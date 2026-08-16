class Solution:
    def isValid(self, s: str) -> bool:
        reference_map = {"}": "{", ")": "(", "]": "["}
        stack = []
        for ch in s:
            if ch not in reference_map:
                stack.append(ch)
            else:
                if reference_map[ch] in stack:
                    if reference_map[ch] == stack[-1]:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        if len(stack) != 0:
            return False
        return True
