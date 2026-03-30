class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        visited = set()

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if not (row, col) in visited:
                    visited.add((row, col))
                    if grid[row][col] == '1':
                        num_islands += 1
                        self.dfs(grid, row+1, col, visited)
                        self.dfs(grid, row-1, col, visited)
                        self.dfs(grid, row, col+1, visited)
                        self.dfs(grid, row, col-1, visited)
        
        return num_islands
    
    def dfs(self, grid, row, col, visited):
        ROWS, COLS = len(grid), len(grid[0])
        if min(row, col) < 0 or (row, col) in visited or \
            row == ROWS or col == COLS:
            return
        if grid[row][col] == '1':
            visited.add((row, col))
            self.dfs(grid, row+1, col, visited)
            self.dfs(grid, row-1, col, visited)
            self.dfs(grid, row, col+1, visited)
            self.dfs(grid, row, col-1, visited)
        return
