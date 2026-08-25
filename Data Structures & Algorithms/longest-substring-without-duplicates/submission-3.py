class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longestSubstring = {}
        res = 0
        if not s:
            return 0
        left = 0
        for right in range(len(s)):
            if s[right] in longestSubstring and longestSubstring[s[right]] >= left:
                left = longestSubstring[s[right]] + 1
            
            longestSubstring[s[right]] = right

            res = max(res, right - left + 1)
        
        return res

'''
Process Draft
- dictionary to track characters and their last seen index
- return length of right - left + 1
'''