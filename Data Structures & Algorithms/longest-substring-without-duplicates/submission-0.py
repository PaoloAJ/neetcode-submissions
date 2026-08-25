class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longestSubstring = {}
        stringSize = 0
        if not s:
            return 0
        left = 0 # first pointer
        for index, right in enumerate(s):
            if right in longestSubstring:
                while s[left] != right:
                    if s[left] in longestSubstring:
                        del longestSubstring[s[left]]
                    left += 1
                left += 1
            else:
                longestSubstring[right] = index

            if len(longestSubstring) > stringSize:
                stringSize = len(longestSubstring)
        
        return stringSize
        

        
        


'''
-sliding window technique
-have two pointers start on the first index
-create a hashmap that stores the char of longest substring and index
'''