class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.ROWS, self.COLS = len(board), len(board[0])
        visited = set()

        for r in range(self.ROWS):
            for c in range(self.COLS):
                if board[r][c] == word[0] and (r, c) not in visited:
                    wip_word = ''
                    # DFS
                    if self.dfs(r, c, visited, 0, word, wip_word, board):
                        return True
        return False
    
    def dfs(self, row, col, visited, index, word, wip_word, board):
        if (min(row, col) < 0 or row >= self.ROWS or col >= self.COLS or
            (row, col) in visited or board[row][col] != word[index]):
            return False

        visited.add((row, col))
        wip_word += word[index]

        if wip_word == word:
            return True

        pos = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for px, py in pos:
            if self.dfs(row+px, col+py, visited, index+1, word, wip_word, board):
                return True

        wip_word = wip_word[:-1]
        visited.remove((row, col))
        return False