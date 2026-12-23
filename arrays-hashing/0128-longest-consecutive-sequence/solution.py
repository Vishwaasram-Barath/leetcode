"""
128. Longest Consecutive Sequence  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/longest-consecutive-sequence/

Idea: Put nums in a set; count upward only from the start of each run. O(n)
"""

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        lengths = []
        seen = set(nums)
        
        for n in seen:
            count = 0
            if n-1 in seen:
                continue
            while n+count in seen:
                count+=1
            lengths.append(count)
        
        return max(lengths, default=0)
        