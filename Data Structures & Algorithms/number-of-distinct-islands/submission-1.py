class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        self.ROWS, self.COLS = len(grid), len(grid[0])
        self.visit = set()
        self.shapes = set()



        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row, col) not in self.visit:
                    shape = []
                    self.dfs(grid, row, col, row, col, shape)
                    self.shapes.add(tuple(shape))
        
        return len(self.shapes)

    def dfs(self, grid, row, col, base_row, base_col, shape):
        if (min(row, col) < 0 or 
            row >= self.ROWS or 
            col >= self.COLS or
            (row, col) in self.visit or
            grid[row][col] == 0):
            return
        
        self.visit.add((row, col))
        shape.append((row - base_row, col - base_col))

        self.dfs(grid, row-1, col, base_row, base_col, shape)
        self.dfs(grid, row+1, col, base_row, base_col, shape)
        self.dfs(grid, row, col-1, base_row, base_col, shape)
        self.dfs(grid, row, col+1, base_row, base_col, shape)
        return