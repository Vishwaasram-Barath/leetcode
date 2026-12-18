"""
49. Group Anagrams  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/group-anagrams/

Idea: Sorted letters of a word are used as a dict key and anagrams share a key. Words are grouped in lists using the keys
"""
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in groups:
                groups[key] = [s]
            else:
                groups[key].append(s)      
        return list(groups.values())