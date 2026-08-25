class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequency = {}
        res = 0
        left = 0
        for right in range(len(s)):
            frequency[s[right]] = 1 + frequency.get(s[right], 0)
            while (right - left + 1 - max(frequency.values()) > k):
                frequency[s[left]] -= 1
                left += 1

            res = max(res, right - left + 1)
        return res

'''
- we're asked to replace up to k characters of the string 
to make the longest substring containing only on distinct character
PROCESS DRAFT
- sliding window to find gaps in between characters
- left pointer = the character to search
- right pointer = replacements (up to k)
- find most frequent character?
'''
