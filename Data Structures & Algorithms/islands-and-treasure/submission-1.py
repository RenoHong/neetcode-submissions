from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # rows, cols = len(grid) , len(grid[0])
        
        # def expand(r, c, s):

        #     if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == -1:
        #         return
            
            
        #     if s > 0 and grid[r][c] <= s:
        #          return

        #     grid[r][c] = s
        #     expand(r-1, c, s + 1) 
        #     expand(r+1, c, s + 1) 
        #     expand(r, c-1, s + 1) 
        #     expand(r, c+1, s + 1)


        # for r in range(rows) :
        #     for c in range(cols) :
        #         if (grid[r][c] == 0 ):
        #             expand(r, c, 0)


        rows, cols = len(grid), len(grid[0])

        queue = deque() 

        for r in range(rows) :
            for c in range(cols) :
                if grid[r][c] == 0 :
                    queue.append((r, c))

        while queue:
            r, c = queue.popleft()

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr , c+ dc

                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 2147483647 :
                    continue 

                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))

             

        
        