class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        frequencyMap = {}
        for num in nums:
            if num in frequencyMap:
                return True
            frequencyMap[num] = 1
        
        return False