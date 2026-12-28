class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_one = {}
        freq_two = {}
        for ch in s:
            freq_one[ch] = freq_one.get(ch, 0) + 1
        
        for c in t:
            freq_two[c] = freq_two.get(c, 0) + 1
        
        return freq_one == freq_two
        