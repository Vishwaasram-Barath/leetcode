"""
155. Min Stack  |  Medium  |  Stack
https://leetcode.com/problems/min-stack/

Idea: keep a second stack holding the minimum at each level, so pop restores the previous minimum. O(1) per operation, O(n) space
"""
class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.min:
            self.min.append(value)
        else:
            self.min.append(min(self.min[-1], value))   

    def pop(self) -> None:
        self.min.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]