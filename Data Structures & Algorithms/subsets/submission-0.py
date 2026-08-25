"""
Understanding
input: array of unique ints
output: 2d array (all unique subsets of original lists)
constraints:
* always a non-empty list
* numbers can be negative and positive
* array is not sorted

Match
- dfs
- decision tree
- two pointers

Plan
Brute force
- nested for loop to append all unique subsets
- check if subset already exists


- start both pointers on first index

"""

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return


            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res