class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = {}
        map2 = {}
        for c in s:
            map1[c] = map1.get(c, 0)+1
        for element in t:
            map2[element] = map2.get(element, 0) + 1
        if map1 == map2:
            return True
        else:
            return False
