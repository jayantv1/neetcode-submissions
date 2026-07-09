class Solution:
    def maxArea(self, heights: List[int]) -> int:
        first = 0
        last = len(heights) - 1
        largest_area = 0

        while first < last:
            width = last - first
            height = min(heights[first], heights[last])
            init_area = width * height
            if init_area > largest_area:
                largest_area = max(init_area, largest_area)
            if heights[first] < heights[last]:
                first = first + 1
            else:
                last = last - 1
        return largest_area

