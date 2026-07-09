class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ordered_s = sorted(s)
        ordered_t = sorted(t)
        if(ordered_s == ordered_t):
            return True
        else:
            return False