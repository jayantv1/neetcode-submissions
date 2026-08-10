class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # zxyzz
        # xyz
        h_map = {}
        left = 0
        res = 0
        for right in range(len(s)):
            h_map[s[right]] = h_map.get(s[right], 0) + 1
            while h_map[s[right]] > 1:
                    h_map[s[left]] -= 1
                    left += 1
            res = max(res, right - left + 1)
        return res