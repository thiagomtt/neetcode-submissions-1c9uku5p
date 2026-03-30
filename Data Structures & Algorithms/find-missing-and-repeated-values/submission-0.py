class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        count = [0] * (len(grid) ** 2)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                value = grid[row][col]
                count[value-1] += 1

        twice = missing = 0
        for ix, num in enumerate(count):
            if num == 2:
                twice = ix + 1
            if num == 0:
                missing = ix + 1
        
        return [twice, missing]