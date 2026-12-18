"""
217. Contains Duplicate  |  Easy  |  Arrays & Hashing
https://leetcode.com/problems/contains-duplicate/

Idea: 1. keep a list of seen numbers and if the current one is already in it then return true; this method timed out for the last 10 testcases

      2. Using a set instead and this method passes all the tests
"""
#1. 
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = []
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.append(nums[i])
        return False
    
#2.
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
        return False