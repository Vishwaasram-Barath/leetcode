"""
242. Valid Anagram  |  Easy  |  Arrays & Hashing
https://leetcode.com/problems/valid-anagram/

Idea: Sort both strings; anagrams give identical sorted letters. O(n log n)
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = sorted(s)
        b = sorted(t)
        
        return a == b