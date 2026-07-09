class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freq = [0] * 26
        maxFreq = 0
        best = 0
        for right, ch in enumerate(s):
            i = ord(ch) - ord('A')
            freq[i] = freq[i] + 1
            if freq[i] > maxFreq:
                maxFreq = freq[i]

            while (right - left + 1) - maxFreq > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left = left + 1
        
            window_len = right - left + 1
            if(window_len > best):
                best = window_len
        return best