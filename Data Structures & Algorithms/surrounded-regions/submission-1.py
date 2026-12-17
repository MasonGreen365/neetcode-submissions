class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        stk = []

        #loading edge 'O' onto stack for first, last row
        for j in range(n):
            if board[0][j] == "O":
                stk.append((0,j)) #first row edges
            if m > 1 and board[m-1][j] == "O":
                stk.append((m-1,j))

        #loading edge 'O' onto stack for first last col
        for i in range(1, m-1):
            if board[i][0] == "O":
                stk.append((i,0)) #first row edges
            if n > 1 and board[i][n-1] == "O":
                stk.append((i, n-1))

        while stk:
            #grab safe tile
            i, j = stk.pop()
            board[i][j] = "S"

            #check for connected tiles and mark S
            for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
                r, c = i + dr, j + dc
                if 0<=r<m and 0<=c<n and board[r][c] == "O":
                    stk.append((r, c))

        for i in range(m):
            for j in range(n):
                if board[i][j] == "S":
                    board[i][j] = "O"
                elif board[i][j] == "O":
                    board[i][j] = "X"


            

        


        
        