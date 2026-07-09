class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res = ""
        sizes = []
        for s in strs:
            count = len(s)
            sizes.append(count)
        for num in sizes:
            res += str(num)
            res += ","
        res += "#"

        for s in strs:
            res += s

        return res

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        res = []
        sizes = []
        i = 0
        while s[i] != "#":
            newList = ""
            while s[i] != ',':
                newList += s[i]
                i += 1
            sizes.append(int(newList))
            i += 1
        i += 1

        for num in sizes:
            res.append(s[i: i + num])
            i += num
        return res


