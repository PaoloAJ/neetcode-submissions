"""
Understanding
input: 2d matrix of 1's and 0's in the form of strings
output: integer (the amount of islands)
constraints
 - should we expect an empty grid? -> No
 - will we encounter only 1's and 0's on the grind? -> Yes
 - target time and space complexity? -> O(m * n) time and space
 - what's considered adjacent? Can diagonal count as an island, or does it have to be only up, down,  left , right

Match
- DFS *
    - Adjacency list?
- BFS 
- DP 

Plan
- iterate through the matrix using dfs
- how do we count the islands (adjacent/neighboring cells distinction)
    - if they're all within 1 sqaure (r +- 1, c +- 1) (no diagonals?)


Review


Evaluate

"""

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        rows, cols = len(grid), len(grid[0])
        
        visited = set()
        islandCount = 0
        def dfs(r, c):

            if (min(r, c) < 0 or r == rows or c == cols or grid[r][c] == "0"):
                return

            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)


        for r in range(rows):
            for c in range(cols):
                 if grid[r][c] == "1":
                    dfs(r, c)
                    islandCount += 1


        return islandCount

        