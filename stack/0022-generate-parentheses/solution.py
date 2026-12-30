"""
22. Generate Parentheses  |  Medium  |  Stack
https://leetcode.com/problems/generate-parentheses/

Idea: backtracking; add "(" while fewer than n are used, add ")" only while one is open. O(4^n / sqrt(n)) strings, each of length 2n
"""
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        def recursion(left, right, s):
            if len(s) == n * 2:
                res.append(s)
                return
            
            if left < n:
                recursion(left + 1, right, s + "(")
                
            if right < left: 
                recursion(left, right+1, s + ")")
            
        res = []
        recursion(0, 0, "")
        return res
                