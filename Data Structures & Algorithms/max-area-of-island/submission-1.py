class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        maxSize = 0

        #dfs in this case will return size of island when we see one
        def dfs(i, j) -> int:
            #invalid position or marked water (dont count)
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != 1:
                return 0
            else: #found valid position and land
                grid[i][j] = 0
                return (1 + dfs(i, j + 1) + dfs(i + 1, j) + 
                       dfs(i, j - 1) + dfs(i - 1, j))
        
        #iterate through grid, call dfs on island and check against maxSize
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    maxSize = max(maxSize, dfs(i, j))

        #return
        return maxSize
        