class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)

        new_array = [None] * (length*2)

        for i in range(len(nums)):
            new_array[i] = nums[i]
            new_array[i+length] = nums[i]
        
        return new_array