class Solution:
    def isPalindrome(self, s: str) -> bool:
        # at least 1 character
        # linear time and constant spice
        left = 0
        right = len(s) - 1

        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890"
        while left <= right:
            if s[left] not in letters:
                left += 1
                continue
            elif s[right] not in letters:
                right -= 1
                continue

            if (s[left].lower()) != (s[right].lower()):
                return False
            left += 1
            right -= 1

        return True