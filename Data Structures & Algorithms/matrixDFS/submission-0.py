class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        return self.dfs(grid, 0, 0, set())


    def dfs(self, grid, row, col, visited):
        ROWS, COLS = len(grid), len(grid[0])

        if min(row, col) < 0 or row == ROWS or col == COLS \
            or (row, col) in visited or grid[row][col] == 1:
            return 0
        if row == ROWS - 1 and col == COLS -1:
            return 1
        
        visited.add((row, col))

        paths = 0
        paths += self.dfs(grid, row-1, col, visited)
        paths += self.dfs(grid, row+1, col, visited)
        paths += self.dfs(grid, row, col-1, visited)
        paths += self.dfs(grid, row, col+1, visited)

        visited.remove((row, col))
        return paths