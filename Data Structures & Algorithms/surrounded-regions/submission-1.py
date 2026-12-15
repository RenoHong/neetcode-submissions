class Solution:
    def solve(self, board: List[List[str]]) -> None:

        edges = set()
        rows, cols = len(board) , len(board[0]) 

        def dfs(r, c) :
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != 'O':
                return 
            board[r][c] = 'T' 
            dfs(r-1, c) 
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r, c+1)

        
        for r in range(rows) : 
            if board[r][0] == 'O' :
                edges.add((r, 0)) 
                dfs(r, 0)
            if board[r][cols -1] == 'O' :
                edges.add((r, cols-1)) 
                dfs(r, cols-1)
        for c in range(cols) :
            if board[0][c] == 'O' :
                edges.add((0,c)) 
                dfs(0,c)
            if board[rows -1][c] == 'O' :
                edges.add((rows-1, c))
                dfs(rows-1, c)

        for r in range(rows) :
            for c in range(cols) :
                if board[r][c] == 'O' : 
                    board[r][c] = 'X'
        
        for r in range(rows) :
            for c in range(cols) :
                if board[r][c] == 'T' :
                    board[r][c] = 'O'
        