class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        freq_two = {}
        left = 0
        for element in s1:
            freq[element] = freq.get(element, 0) + 1
        print("freq", freq)

        for right in range(len(s2)):
            freq_two[s2[right]] = freq_two.get(s2[right], 0) + 1
            if right - left + 1 > len(s1):
                freq_two[s2[left]] -= 1
                if freq_two[s2[left]] == 0:
                    del freq_two[s2[left]]
                left += 1
            print("freq_two", freq_two)
            
            if right - left + 1 == len(s1):
                if freq == freq_two:
                    return True


        return freq == freq_two
