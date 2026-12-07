
class Solution:

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

 
        root = {}
        for word in words:  
            temp = root 
            for c in word:
                temp = temp.setdefault(c, {})
            temp['#'] = word

        ret = [] 
        rows = len(board) 
        cols = len(board[0]) 

        def dfs(r, c, parent):
            letter = board[r][c] 
            node = parent[letter] 

            whole_word = node.pop('#', False) 
            if whole_word:
                ret.append(whole_word) 

            board[r][c] = '*'
            for dr, dc in [(-1, 0), (1, 0), (0, -1),(0, 1)]:
                nr, nc = r + dr, c+ dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node :
                    dfs(nr, nc , node)

            board[r][c] = letter

            if not node:
                parent.pop(letter)
            
             

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root:
                    dfs(r, c, root) 

        return ret 