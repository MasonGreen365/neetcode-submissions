'''
1. given grid of 1/0, return number of islands 
- edges are either 0, or boundary of graph
- if 1 is touching another 1, aka in up/down/left/right, that is a connected group
- diagonal doesn't count as connected

intuition:
whenever we see 1, we check every next location for another 1. we mark tiles as prev. visited to avoid double checking (or use set) of tuples
dfs(u/d/l/r) on seen 1 to find rest of island group?

mxn (rowxcolumn), our position is [i, j]

'''



class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        res = 0

        #given a position, traverse all possible 1 (island positions) and 
        #mark as 0 (water)
        def dfs(i, j):
            #are we out of bounds?
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
                return
            else:
                grid[i][j] = "0"
                dfs(i, j+1) #r
                dfs(i+1, j) #d
                dfs(i, j-1) #l
                dfs(i-1, j) #u

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i,j)

        return res

        