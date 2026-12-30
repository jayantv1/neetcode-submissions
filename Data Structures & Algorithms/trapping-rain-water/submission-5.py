class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0] * len(height)
        right = [0] * len(height)


        left[0] = height[0]
        for i in range(1, len(height)):
            left[i] = max(left[i - 1], height[i])

        right[len(height) - 1] = height[len(height) - 1]
        for i in range(len(height) - 2, -1, -1):
            right[i] = max(right[i + 1], height[i])

        left_max = 0
        right_max = 0
        res = 0

        x = 0
        while x < len(height):
            left_max = left[x]
            right_max = right[x]

            res += min(left[x], right[x]) - height[x]

            x += 1

        return res
