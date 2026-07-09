class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        new_s = set()
        left = 0
        length = 0
        for right in range(len(s)): # right will be at the start of the loop and iterate over the entire string
            while s[right] in new_s:
                new_s.remove(s[left])
                left += 1
            new_s.add(s[right]) # can add duplicates
            length = max(length, right - left + 1)
        return length


        # if not s:
        #     return 0
        # freq = {}
        # left = 0
        # best_length = 0
        # for right in range(len(s)):
        #     ch = s[right]
        #     if ch in freq and freq[ch] >= left:
        #         left = freq[ch] + 1
        #     freq[ch] = right
        #     current_length = right - left + 1
        #     if current_length > best_length:
        #         best_length = current_length

        # return best_length
