from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        res = []

        for word in strs:
            comb = [0] * 26

            for ch in word:
                comb[ord(ch) - ord('a')] += 1
            
            group[tuple(comb)].append(word)

        
        return list(group.values())