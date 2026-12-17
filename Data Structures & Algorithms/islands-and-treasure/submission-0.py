'''
1. given grid, traverse to nearest 0 (frontier), must walk around -1 (water) on INF (land)

intuition:
bfs from 0 and continuously mark further away? each bfs step increases value of cell by 1.
why bfs? we want to park all closest possible options FIRST

land cells should describe closest frontier; how do we handle that?
if grid[i][j] != "INF" (and not 0, or 1), set val to min(val, distance to new frontier)

getting confused on how to stop recursing and hadnle ties between frontier chests 
i guess on a land tile between two it would be the same value for either

dfs does two things; validates path, sets value

how do we validate path: 
 - return True if direction is valid (in bounds and not -1)
 - increase value of own grid by 1? (we are propigating outwards by 1)
'''

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m,n = len(grid), len(grid[0])
        visited = set() # (i, j) ? 
        frontier = deque() #deque for frontiers, want to bfs from these

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    frontier.append((i, j, 0))

        while frontier:
            #grab current frontier (we never visit this again)
            r, c, d = frontier.popleft()

            #skip invalid paths, or if we have already seen this coordinate
            if r < 0 or r >= m or c < 0 or c >= n or tuple((r, c)) in visited or grid[r][c] == -1:
                continue
            
            #update hashSet and grid
            visited.add((r, c))
            grid[r][c] = d

            for dr, dc in [(1,0), (0,1), (-1, 0), (0, -1)]:
                frontier.append((r+dr, c+dc, d+1))

        




        

        