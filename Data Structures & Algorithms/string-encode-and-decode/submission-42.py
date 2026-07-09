class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for val in strs:
            encoded = encoded + str(len(val)) + "#" + val
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            ptr = i
            while s[ptr] != '#':    
                ptr += 1
            n = int(s[i:ptr])
            decoded.append(s[ptr + 1:ptr + 1 + n])
            i = ptr + 1 + n

        return decoded