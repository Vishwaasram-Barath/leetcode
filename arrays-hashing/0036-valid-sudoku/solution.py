"""
36. Valid Sudoku  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/valid-sudoku/

Idea: Keep seen-digit sets per row, column and 3x3 box (box = (i//3, j//3)). One pass and a repeat in any set means invalid. O(1) for fixed 9x9
"""
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows  = [set() for _ in range(9)]
        cols  = [set() for _ in range(9)]
        boxes = {(r, c) : set() for r in range(3) for c in range(3)}
        
        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == ".":
                                    continue
                if v in rows[i] or v in cols[j] or v in boxes[(i//3, j//3)]:
                    return False
                else:
                    rows[i].add(v)
                    cols[j].add(v)
                    boxes[(i//3, j//3)].add(v)
        return True
                    
        