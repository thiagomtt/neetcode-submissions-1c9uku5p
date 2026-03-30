class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        ROWS, COLS = len(matrix), len(matrix[0])
        self.prefix_sum_row = [[0] * COLS for _ in range(ROWS)]
        self.prefix_sum_col = [[0] * COLS for _ in range(ROWS)]
        
        for row in range(ROWS):
            total = 0
            for col in range(COLS):
                total += self.matrix[row][col]
                self.prefix_sum_row[row][col] = total

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res = 0
        num_rows = (row2 - row1) + 1
        for row in range(row1, row2+1):
            col = self.prefix_sum_row[row][col1-1] if col1 > 0 else 0
            res += self.prefix_sum_row[row][col2] - col
        return res




# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)