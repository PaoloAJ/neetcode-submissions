class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(index, currentCount, path): # (2), 0, []
            # base cases
            if currentCount == target:
                res.append(path[:])
                return
        
            if index >= len(nums) or currentCount > target:
                return

            # case 1 (keep the same)
            path.append(nums[index])
            backtrack(index, currentCount + nums[index], path)
            path.pop()

            # case 2 (skip current index)
            backtrack(index + 1, currentCount, path)

            
        backtrack(0, 0, [])
        return res