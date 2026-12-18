class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        '''
        ex:
        [1, 2, 3]
        

        approach:
        brute force:

        backtracking (dfs)
                            []
                        [1] [2] [3]
                [1, 2]  [1]

            [1, 2, 3]


        '''
        res = []
        numsLength = len(nums)
        def dfs(currentCombination):
            if len(currentCombination) == numsLength:
                res.append(currentCombination.copy())
                return

            for num in nums:
                if num not in currentCombination:
                    currentCombination.append(num)
                    dfs(currentCombination)
                    currentCombination.pop()
        
        dfs([])
        return res
