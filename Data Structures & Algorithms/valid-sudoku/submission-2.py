class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n_traversal = len(board) // 3
        rows = len(board)
        cols = len(board[0])

        visited_rows = [set() for _ in range(9)]
        visited_cols = [set() for _ in range(9)]

        for row in range(rows):
            for ind, val in enumerate(board[row]):
                if val in visited_rows[row]:
                    return False
                if val == ".":
                    continue
                else:
                    visited_rows[row].add(val)

        for col in range(cols):
            for row in range(rows):
                val = board[row][col]
                if val == ".":
                    continue
                if val in visited_cols[col]:
                    return False
                else:
                    visited_cols[col].add(val)
        
        for box_r in range(rows // 3):
            for box_c in range(cols // 3): 
                box = set()
                for r in range(box_r * 3, box_r * 3 + 3):
                    for c in range(box_c * 3, box_c * 3 + 3):
                        val = board[r][c]
                        if val == ".":
                            continue
                        if val in box:
                            return False
                        else:
                            box.add(board[r][c])

        return True

        


        

        
            

        return True

        