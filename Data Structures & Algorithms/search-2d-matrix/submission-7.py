class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        target_row = self.searchRow(matrix, target)
        if target_row >= 0:
            return self.searchTarget(matrix, target_row, target)
        return False

    def searchTarget(self, matrix, row, target):
        l, r = 0, len(matrix[row]) - 1

        while l <= r:
            mid = (l + r) // 2

            if matrix[row][mid] > target:
                r = mid - 1
            elif matrix[row][mid] < target:
                l = mid + 1
            else:
                return True
        return False

    def searchRow(self, matrix, target) -> int:
        for i in range(len(matrix)-1, -1, -1):
            if matrix[i][0] <= target:
                return i
        return -1
