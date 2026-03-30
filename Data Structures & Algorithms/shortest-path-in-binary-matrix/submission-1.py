class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        self.ROWS = self.COLS = len(grid)
        self.visit = set()
        queue = deque()

        if grid[0][0] == 1:
            return -1
        
        queue.append((0, 0))
        self.visit.add((0, 0))
        length = 1

        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()
                if row == self.ROWS-1 and col == self.COLS-1:
                    return length
                
                neighbours = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
                for dr, dc in neighbours:
                    new_row = row + dr
                    new_col = col + dc
                    if self.cannot_be_visited(grid, new_row, new_col):
                        continue
                    queue.append((new_row, new_col))
                    self.visit.add((new_row, new_col))
            length += 1
        return -1
    
    def cannot_be_visited(self, grid, row, col):
        return min(row, col) < 0 or \
            max(row, col) >= self.ROWS or \
            (row, col) in self.visit or \
            grid[row][col] == 1