class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        freq = {}
        left = 0
        best_length = 0
        for right in range(len(s)):
            ch = s[right]
            if ch in freq and freq[ch] >= left:
                left = freq[ch] + 1
            freq[ch] = right
            current_length = right - left + 1
            if current_length > best_length:
                best_length = current_length

        return best_length