class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        if not heights:
            return 0
        max_area = 0
        while left < right:
            area = min(heights)
            if heights[left] < heights[right]:
                area = heights[left] * (right - left)
                max_area = max(area, max_area)
                left += 1
            else:
                area = heights[right] * (right - left)
                max_area = max(area, max_area)
                right -= 1
        return max_area