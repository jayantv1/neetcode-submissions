from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window_length = len(s1)
        if window_length > len(s2):
            return False
        freq = defaultdict(int)
        freq_two = defaultdict(int)


        for ch in s1:
            freq[ch] = freq.get(ch, 0) + 1

        for ch in range(window_length):
            freq_two[s2[ch]] = freq_two.get(s2[ch], 0) + 1

        if freq == freq_two:
            return True
        

        for right in range(window_length, len(s2)):
            freq_two[s2[right]] = freq_two.get(s2[right], 0) + 1
            freq_two[s2[right - window_length]] -= 1

            if freq_two[s2[right - window_length]] == 0:
                del freq_two[s2[right - window_length]]
            
            if freq == freq_two:
                return True

        return False




        # left = 0
        # best = 0
        # new_string = ""

        # for right in range(len(s2)):

        #     new_string += s2[right]

        #     if right - left + 1 > window_length:
        #         new_string = new_string[left:]
        #         left += 1


        #     if right - left + 1 == window_length:
        #         for ch in new_string:
        #             freq_two[ch] = freq_two.get(ch, 0) + 1

        #         if freq == freq_two:
        #             return True
        #         else:
        #             freq_two = {}
            
            

        # return False

