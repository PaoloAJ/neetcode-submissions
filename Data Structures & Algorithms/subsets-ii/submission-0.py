class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        """
        approach
        - backtracking w/dfs
            - first sort the input array to avoid any duplicate subsets
            

        ex:
        [1, 2, 1] -> [1, 1, 2]

        res = [[], [1], [1, 1], [1, 1, 2], [1, 2], [2]]

        [1, 1, 2, 2]
        res = [[], [1], [1, 1], [1, 1, 2], [1, 1, 2, 2], [1, 2, 2], [2]]
        """

        nums.sort()
        res = []
        def dfs(i, currentSubset):
            if i >= len(nums):
                res.append(currentSubset.copy())
                return


            #include current i
            currentSubset.append(nums[i])
            dfs(i + 1, currentSubset)
            currentSubset.pop()

            #exclude [i] and skip every copy of it
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(i + 1, currentSubset)

        
        dfs(0, [])


        return res