class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        visited = set()


        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    visited.add((row, col))
                    area = 1
                    area += self.dfs(grid, row+1, col, visited)
                    area += self.dfs(grid, row-1, col, visited)
                    area += self.dfs(grid, row, col+1, visited)
                    area += self.dfs(grid, row, col-1, visited)

                    max_area = max(max_area, area)
        
        return max_area
    
    def dfs(self, grid, row, col, visited):
        ROWS, COLS = len(grid), len(grid[0])
        if min(row, col) < 0 or row == ROWS or col == COLS \
            or (row, col) in visited or grid[row][col] == 0:
            return 0
        visited.add((row, col))
        area = 1
        area += self.dfs(grid, row+1, col, visited)
        area += self.dfs(grid, row-1, col, visited)
        area += self.dfs(grid, row, col+1, visited)
        area += self.dfs(grid, row, col-1, visited)
        return area
