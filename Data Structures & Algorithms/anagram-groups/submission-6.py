class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {} # mapping character count to list of anagrams
        for string in strs:
            ord_1 = sorted(string)
            ordered_string = "".join(ord_1)
            if ordered_string in hashmap:
                hashmap[ordered_string].append(string)
            else:
                hashmap[ordered_string] = [string]
        return list(hashmap.values())