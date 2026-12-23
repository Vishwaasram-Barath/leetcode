"""
271. Encode and Decode Strings  |  Medium  |  Arrays & Hashing
https://leetcode.com/problems/encode-and-decode-strings/ PREMIUM ONLY!
https://neetcode.io/problems/string-encode-and-decode/question?list=neetcode150

Idea: prefix each word with its length and "#" so decode knows exactly how many characters to read. O(n)
"""
class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result
            

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            result.append(s[j+1:length+j+1])
            i = j+length+1                
        return result
                