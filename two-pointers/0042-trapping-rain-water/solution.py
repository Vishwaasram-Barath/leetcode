"""
42. Trapping Rain Water  |  Hard  |  Two Pointers
https://leetcode.com/problems/trapping-rain-water/

Idea: water above each bar = shorter of the tallest bars on its left and right, minus its height; precompute both with two passes. O(n) time, O(n) space
"""
class Solution:
    def trap(self, height: list[int]) -> int:
        left_max = [0] * len(height)
        tallest = 0
        for i in range(len(height)):
            tallest = max(tallest, height[i])
            left_max[i] = tallest
        
        right_max = [0] * len(height)
        tallest = 0
        for i in range(len(height)-1, -1, -1):
            tallest = max(tallest, height[i])
            right_max[i] = tallest
            
        return sum([min(left_max[i], right_max[i]) - height[i] for i in range(len(height))])
