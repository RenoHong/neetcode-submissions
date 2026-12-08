class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid) , len(grid[0])
        max_area = 0 

        def dfs(r, c, area) :
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0: 
                return area

            a = area + 1
            grid[r][c] = 0 

            return (a + dfs(r+1, c, 0)  +
                   dfs(r-1, c, 0)  + 
                   dfs(r, c+1, 0)  +
                   dfs(r, c-1, 0)
            )

        for r in range(rows) :
            for c in range(cols):
                if grid[r][c] == 1 :
                    max_area = max(max_area, dfs(r, c, 0))

        return max_area
        