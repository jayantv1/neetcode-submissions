class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = len(s)
        best = 0
        for i in range(length):
            seen = set()
            for j in range(i, length):
                if s[j] in seen:
                    break
                seen.add(s[j])
                best = max(best, j - i + 1)
        return best

        