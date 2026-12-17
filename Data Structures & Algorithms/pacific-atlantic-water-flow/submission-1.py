'''
1. find island tiles that allow us to touch L/U AND R/D edges 
grid represents heights
return 2d list of all tiles that satisfy condition

intuition
brute force; for every tile, try every edge

bfs + data struct relating tiles to eachother 
bfs should return immediately when we see edge to optimize runtime
to reduce lookup cost or recalculations
7 -> 6 -> 4 -> edge

{ (1, 0): [0,0]} #grid position : [0/1, 0/1] of connectedness to edge?
see 0,0: bfs -> mark self [1,0] -> move to 0,1 -> mark self [1,0] end
move to 0,2 -> see l is [1,0] and self val > l, mark [1,0], bfs and mark 
'''


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = deque()
        p_seen = set()

        atlantic = deque()
        a_seen = set()

        m,n = len(heights), len(heights[0])
        
        # add pacific base cases (dont duplicate corners)
        for j in range(n):
            pacific.append((0,j))
            p_seen.add((0,j))
        for i in range(1, m):
            pacific.append((i, 0))
            p_seen.add((i, 0))

        # add atlantic base cases (dont duplicate corners)
        for i in range(m):
            atlantic.append((i, n-1))
            a_seen.add((i, n-1))
        for j in range(n-1):
            atlantic.append((m-1, j))
            a_seen.add((m-1, j))
            
        def get_coords(que, seen):
            coords = set()
            while que:
                i, j = que.popleft()
                coords.add((i,j))
                for i_off, j_off in [(0, 1), (1,0), (0, -1), (-1, 0)]:
                    r, c = i + i_off, j+ j_off
                    #is our new position in bounds and bigger than us?
                    if 0<=r<m and 0<=c<n and heights[r][c] >= heights[i][j] and (r, c) not in seen:
                        seen.add((r,c))
                        que.append((r, c))

            return coords

        p_coords = get_coords(pacific, p_seen)
        a_coords = get_coords(atlantic, a_seen)

        return list(p_coords.intersection(a_coords))


        # result = set()
        # gridLookup = {} #grid position (r,c) : [pacific, atlantic] (0/1)
        # m, n = len(heights), len(heights[0])

        # def dfs(i, j):
        #     temp = [0,0]
        #     #have we visited this tile already and found base case?
        #     if gridLookup[(i,j)] == [1,1]:
        #         return [1,1]
                
        #     #are we touching pacific/atlantic?
        #     if i < 0 or j < 0:
        #         temp[0] = 1
        #     if i >= m or j >= n:
        #         temp[1] = 1

        #     #bfs possible options
        #     for dr, dc in [(i, j+1), (i+1, j), (i, j-1), (i-1, j)]:
        #         #if height is equal or lower, continue
        #         if grid[i][j] >= grid[dr, dc]:
        #             gridLookup[(i,j)] = dfs(dr, dc)