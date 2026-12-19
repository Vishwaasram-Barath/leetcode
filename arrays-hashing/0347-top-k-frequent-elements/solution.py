"""
347. Top K Frequent Elements  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/top-k-frequent-elements/

Idea: Count each number with a dict and sort them by count (desc). Return the first k
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for n in nums:
            if n not in counts:
                counts[n] = 1
            else:
                counts[n] += 1
             
        freq = sorted(counts, key=counts.get, reverse=True)
        
        return freq[:k]