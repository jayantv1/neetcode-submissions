class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openToClose = {"(": ")", "[": "]", "{": "}"}
        for ch in s:
            if ch in openToClose:
                stack.append(openToClose[ch])
            else:
                if not stack or stack.pop() != ch:
                    return False
        return not stack
        