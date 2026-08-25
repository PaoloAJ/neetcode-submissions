"""
Repeat the question
- Does s2 contain permutation of s1?

Additional/Clarifying questions:
- Will s1 or s2 or both ever be empty? => No
- Permutation means s2 contains a subtring of s1 (order of letters does not matter)
    - the letters have to be next to each other
- What is the recommended time and space complexity? => O(n) and O(1) respectively
- Will s1 ever be longer than s2?

Brainstorm
- convert s1 into a set (O(1) lookup "in")
- frequency count (array of 26 (O(1) space))
    -sliding window to check the frequency of each one

"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # base case
        if len(s1) > len(s2):
            return False

        char_s1_count, char_s2_count = [0] * 26, [0] * 26
        matches = 0
        for i in range(len(s1)):
            char_s1_count[ord(s1[i]) - ord('a')] += 1
            char_s2_count [ord(s2[i]) - ord('a')] += 1
        
        for i in range(26):
            matches += (1 if char_s1_count[i] == char_s2_count[i] else 0)

        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            right_index = ord(s2[r]) - ord('a')
            char_s2_count[right_index] += 1
            if char_s2_count[right_index] == char_s1_count[right_index]:
                matches += 1
            elif char_s2_count[right_index] == char_s1_count[right_index] + 1:
                matches -= 1
            
            left_index = ord(s2[l]) - ord('a')
            char_s2_count[left_index] -= 1
            if char_s2_count[left_index] == char_s1_count[left_index]:
                matches += 1
            elif char_s2_count[left_index] == char_s1_count[left_index] - 1:
                matches -= 1

            l += 1
            
        return matches == 26