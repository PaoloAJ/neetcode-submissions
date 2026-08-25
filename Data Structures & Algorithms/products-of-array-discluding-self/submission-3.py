'''
- prefix/postfix solution
'''
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, postfix = 1, 1
        result = []

        for i in range(len(nums)):
            result.append(prefix)
            prefix *= nums[i]
        
        for j in range(len(nums) - 1, -1, -1):
            result[j] *= postfix
            postfix *= nums[j]

            
        return result