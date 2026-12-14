class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights) , len(heights[0]) 

        pacific, atlantic = [], [] 

        def dfs(r, c, req, o): 

            if r < 0 or r >= rows or c < 0 or c >= cols or req > heights[r][c] or [r,c] in o:
                return

 
            o.append([r, c])
            dfs(r-1, c, heights[r][c], o)
            dfs(r+1, c, heights[r][c], o)
            dfs(r, c-1, heights[r][c], o)
            dfs(r, c+1, heights[r][c], o)
            
        for r in range(rows):
            dfs(r, 0, heights[r][0], pacific)
            dfs(r, cols-1, heights[r][cols-1], atlantic) 
        
        for c in range(cols) :
            dfs(0, c, heights[0][c], pacific) 
            dfs(rows-1, c, heights[rows-1][c], atlantic)

        ret = [] 
        for e in pacific :
             if e in atlantic :
                ret.append(e)

        return ret 
  