class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def dfs(i,j,path):
            if len(path) == len(word):
                return True
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return
            if board[i][j] != word[len(path)]:
                return
            if (i,j) in path:
                return
            # add to path
            path.add((i,j))
            # call on all neighbors
            for nr,nc in [[i+1,j], [i-1,j],[i,j+1],[i,j-1]]:
                if dfs(nr,nc,path):
                    return True
            path.remove((i,j))
            return False
        for i in range(rows):
            for j in range(cols):
                if dfs(i,j,set()):
                    return True
        return False
