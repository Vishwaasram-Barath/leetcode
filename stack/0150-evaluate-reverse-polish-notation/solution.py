"""
150. Evaluate Reverse Polish Notation  |  Medium  |  Stack
https://leetcode.com/problems/evaluate-reverse-polish-notation/

Idea: push numbers on a stack; on an operator, pop two, apply it and push the result back. O(n) time, O(n) space
"""
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for c in tokens:
            if c in ["+", "-", "*", "/"]:
                a = stack.pop()
                b = stack.pop()
                if c == "+":
                    stack.append(a+b)
                elif c == "*":
                    stack.append(a*b)
                elif c == "-":
                    stack.append(b-a)
                else:
                    stack.append(int(b/a))
            else:
                stack.append(int(c))              
        return stack[0]
