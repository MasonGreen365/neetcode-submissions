class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        maxSize = 0

        #dfs in this case will return size of island when we see one
        def dfs(i, j) -> int:
            #invalid position or marked water (dont count)
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != 1:
                return 0
            else: #valid position and "1" (land)
                size = 1
                grid[i][j] = 0 #mark seen
                size += dfs(i, j+1) #r
                size += dfs(i+1, j) #d
                size += dfs(i, j-1) #l
                size += dfs(i-1, j) #u
            return size


        
        #iterate through grid, call dfs on island and check against maxSize
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    maxSize = max(maxSize, dfs(i, j))

        #return
        return maxSize
        