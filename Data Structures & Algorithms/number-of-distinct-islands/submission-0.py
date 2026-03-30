class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        self.ROWS, self.COLS = len(grid), len(grid[0])
        num_islands = 0
        self.visit = set()
        unique_shapes = set()

        for row in range(self.ROWS):
            for col in range(self.COLS):
                if not (row, col) in self.visit and grid[row][col] == 1:
                    shape = []
                    self.dfs(grid, row, col, row, col, shape)
                    if shape:
                        unique_shapes.add(tuple(shape))
        
        return len(unique_shapes)
    

    def dfs(self, grid, row, col, base_row, base_col, shape):
        if min(row, col) < 0 or \
            row >= self.ROWS or \
            col >= self.COLS or \
            (row, col) in self.visit or \
            grid[row][col] == 0:
            return
        
        self.visit.add((row, col))

        shape.append((row - base_row, col - base_col))

        self.dfs(grid, row+1, col, base_row, base_col, shape)
        self.dfs(grid, row-1, col, base_row, base_col, shape)
        self.dfs(grid, row, col+1, base_row, base_col, shape)
        self.dfs(grid, row, col-1, base_row, base_col, shape)
