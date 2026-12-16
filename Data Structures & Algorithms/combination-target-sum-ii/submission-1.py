class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i, path, currentTotal):
            if currentTotal == target:
                res.append(path.copy())
                return

            if i >= len(candidates) or currentTotal > target:
                return
            
            path.append(candidates[i])
            dfs(i + 1, path, currentTotal + candidates[i])
            path.pop()

            # if i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, path, currentTotal)


        dfs(0, [], 0)
        return res