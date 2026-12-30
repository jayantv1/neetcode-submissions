class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count = 0
        visited = set()
        left = 0
        best = 0
        ind = 0

        for right in range(len(s)):
            while s[right] in visited:
                visited.remove(s[left])
                left += 1

            best = max(right - left + 1, best)
            visited.add(s[right])

        return best

