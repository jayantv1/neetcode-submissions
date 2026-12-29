class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:

            while left <= right and (not s[left].isalnum() or s[left] == ' '):
                left += 1
            while left <= right and (not s[right].isalnum() or s[right] == ' '):
                right -= 1
            if left <= right and (s[left].casefold() != s[right].casefold()):
                return False
            
            left += 1
            right -= 1

        return True