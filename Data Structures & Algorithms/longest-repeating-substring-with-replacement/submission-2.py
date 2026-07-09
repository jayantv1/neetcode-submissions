class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        empty_dict = {}
        res = 0
        maxFreq = 0
        for right in range(len(s)):
            ch = s[right]
            empty_dict[ch] = empty_dict.get(ch, 0) + 1
            # A -> {A: 1}
            # AA -> {A: 2}
            maxFreq = max(maxFreq, empty_dict[ch])
            replace_ch = (right - left + 1) - maxFreq

            if replace_ch > k:
                empty_dict[s[left]] -= 1
                left += 1

            res = max(res, right - left + 1)

        return res