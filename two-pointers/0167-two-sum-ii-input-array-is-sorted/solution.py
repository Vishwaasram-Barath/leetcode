"""
167. Two Sum II - Input Array Is Sorted  |  Medium  |  Two Pointers
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Idea: Put left and right pointers at both ends of the sorted array; move left up to make the sum bigger, or right down to make it smaller. When it equals target, return both positions + 1. O(n) time, O(1) space
"""
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = (len(numbers)) - 1
        while left < right:
            n = numbers[left] + numbers[right]
            if n == target:
                return [left+1, right+1]
            elif n > target:
                right -= 1
            else:
                left += 1
