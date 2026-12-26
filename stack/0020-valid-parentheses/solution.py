"""
20. Valid Parentheses  |  Easy  |  Stack
https://leetcode.com/problems/valid-parentheses/

Idea: push opening brackets on a stack; each closing bracket must match the top one, and the stack must end empty. O(n) time, O(n) space
"""
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '[' : ']', '{': '}'}
        stack = []
        for c in s:
            if c in pairs.keys():
                stack.append(c)
            elif len(stack) == 0 or c != pairs[stack[-1]]:
                return False
            else:
                stack.pop()
                
        return len(stack) == 0
        