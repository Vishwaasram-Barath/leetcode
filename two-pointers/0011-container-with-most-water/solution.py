"""
11. Container With Most Water  |  Medium  |  Two Pointers
https://leetcode.com/problems/container-with-most-water/

Idea: start with pointers at both ends and keep the best area; move the shorter line inward, since it limits the water. O(n) time, O(1) space
"""
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0
        while left < right:
            temp = min(height[left], height[right]) * (right - left)
            if max_area < temp:
                max_area = temp
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1
        return max_area
                