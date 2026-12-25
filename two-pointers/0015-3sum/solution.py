"""
15. 3Sum  |  Medium  |  Two Pointers
https://leetcode.com/problems/3sum/

Idea: sort the list, fix one number, and run Two Sum II on the rest with target = its negative. Move both pointers after a match; a set removes duplicate groups. O(n^2) time, O(n) space (plus output)
"""
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)
        groups = set()
        for i in range(len(nums)):
            left = i+1
            right = len(nums) - 1
            while left < right:
                target = -nums[i]
                sum = nums[left] + nums[right]
                if sum == target:
                    groups.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
                elif sum < target: 
                    left += 1
                else: 
                    right -= 1
        return list(groups)
            