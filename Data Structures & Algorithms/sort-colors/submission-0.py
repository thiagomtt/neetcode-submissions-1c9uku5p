from collections import defaultdict

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        memo = [0] * 3

        for color in nums:
            memo[color] += 1
        
        i = 0
        for color, appearances in enumerate(memo):
            for _ in range(appearances):
                nums[i] = color
                i += 1
