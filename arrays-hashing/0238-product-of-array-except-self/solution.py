"""
238. Product of Array Except Self  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/product-of-array-except-self/

Idea: answer[i] = product of everything left of i x product of everything right of i. Pass 1 stores left products, pass 2 multiplies in a running right product. O(n), no division
"""
# 1.
# class Solution:
#     def productExceptSelf(self, nums: list[int]) -> list[int]:
#         answer = []
#         for i, n in enumerate(nums):
#             temp = 1
#             for j, o in enumerate(nums):
#                 if i == j:
#                     continue
#                 else:
#                     temp *= o
#             answer.append(temp)
#         return answer

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = [1] * len(nums)
        left = 1
        for i in range(len(nums)):
            answer[i] = left      
            left *= nums[i]
            
        right = 1
        for i in range (len(nums) -1 , -1, -1):
            answer[i] *= right
            right *= nums[i]
        return answer