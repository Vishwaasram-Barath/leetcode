"""
1. Two Sum  |  Easy  |  Arrays & Hashing
https://leetcode.com/problems/two-sum/

Idea: 1. check every pair but time complexity will be O(n^2)
      
      2. use dictionary as a hash map 
"""
# 1. 
# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         indices = []
#         for i in range(len(nums)):
#             for j in range(i+1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     indices.append(i)
#                     indices.append(j)
#                     break
#         return indices
             
# 2.
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        values = {}
        complement = 0
        for i, n in enumerate(nums):
            complement = target - n
            if complement in values:
                return [values[complement], i]
            values[n] = i