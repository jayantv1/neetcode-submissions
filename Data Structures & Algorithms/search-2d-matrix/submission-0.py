class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        for r in range(rows):
            for c in range(cols):
                left = 0
                right = cols - 1
                while left <= right:
                    mid = int((left + right) / 2)
                    if matrix[r][mid] < target:
                        left += 1
                    elif matrix[r][mid] > target:
                        right -= 1
                    else:
                        return True
                left += 1
                right -= 1

                

        return False