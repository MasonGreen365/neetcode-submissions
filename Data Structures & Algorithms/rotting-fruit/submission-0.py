'''
1. corrupt connected tiles (2 turns other 1 into 2) and track how long it takes to 
fully corrupt grid
if any left standing return -1, else return time it took

intuition
create seen set, add banana when we touch it and time we touched it at
if we have any remaining 1s at end
or create set of all bananas
at end return -1 if size, or maybe val of last one?
'''
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        rotten = deque()

        #go through grid, sum fresh oranges, append rotten to 'deque'
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    rotten.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        #begin bfs
        minutes = -1
        while rotten:
            qSize = len(rotten)
            minutes += 1
            for _ in range(qSize):
                i, j = rotten.popleft()
                for r, c in [(i, j+1), (i+1, j), (i-1, j), (i, j-1)]:
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        rotten.append((r, c))
        
        if fresh == 0:
            return minutes
        else: 
            return -1


        
        

        
        