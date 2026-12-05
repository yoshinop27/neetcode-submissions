class Solution:
    def solve(self, board: List[List[str]]) -> None:
        bottom = len(board) - 1
        right = len(board[0]) - 1
        seen = set()

        o = []
        # find all o's
        for i in range(bottom):
            for j in range(right):
                if board[i][j] == 'O':
                    o.append((i,j))
        # bfs on each o check if the region it belongs to is surrounded
        for cur in o:
            if cur in seen:
                continue
            # bfs boilerplate
            path = []
            qu = []
            qu.append(cur)
            # perform bfs
            region = False
            while qu:
                row, col = qu.pop(0)
                path.append((row,col))
                # check if a region
                if row == 0 or row == bottom or col == 0 or col == right:
                    region = True
                # add all neighbors
                for dy, dx in [[1,0],[-1,0],[0,1],[0,-1]]:
                    nr, nc = row + dy, col + dx
                    # is next valid
                    if (nr,nc) in seen:
                        continue
                    if nr < 0 or nr > bottom or nc < 0 or nc > right:
                        continue
                    if board[nr][nc] != 'O':
                        continue
                    seen.add((nr,nc))
                    qu.append((nr,nc))
            # replace all surrounded regions
            if not region:
                for row, col in path:
                    board[row][col] = 'X'
        
