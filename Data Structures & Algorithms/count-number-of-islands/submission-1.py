class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0

        # dfs to explore "islands"
        def dfs(row, col):
            if row >= len(grid) or col >= len(grid[0]) or row < 0 or col < 0 or grid[row][col] == "0":
                return
            grid[row][col] = "0"
            dfs(row - 1, col)
            dfs(row, col - 1)
            dfs(row + 1, col)
            dfs(row, col + 1)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":
                    res += 1
                    dfs(row, col)


        return res