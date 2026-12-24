"""
125. Valid Palindrome  |  Easy  |  Two Pointers
https://leetcode.com/problems/valid-palindrome/

Idea: keep only letters and numbers, lowercase them, and compare with the reversed string. O(n)
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = ""
        for c in s:
            if c.isalnum():
                temp += c
        temp = temp.lower()
        s_R = temp[::-1]

        return temp == s_R
