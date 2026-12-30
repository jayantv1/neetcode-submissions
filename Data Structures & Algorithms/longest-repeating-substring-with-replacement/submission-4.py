class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        visited = set()
        total = 0
        max_freq = 0
        count = {}

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            max_freq = max(count[s[right]], max_freq)

            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1
            
            total = max(right - left + 1, total)

        return total


                