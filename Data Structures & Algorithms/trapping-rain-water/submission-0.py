class Solution:
    def trap(self, height: List[int]) -> int:
        left = 1
        right = len(height) - 1
        area = 0
        if not height:
            return 0
        for i in range(1, len(height) - 1):
            max_left = max(height[:i])
            max_right = max(height[i + 1:])
            water = min(max_left, max_right) - height[i]

            if water > 0:
                area += min(max_left, max_right) - height[i]
        return area
                
                