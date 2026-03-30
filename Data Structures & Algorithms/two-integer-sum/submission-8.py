class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexed_nums = []
        for idx, val in enumerate(nums):
            indexed_nums.append((val, idx))

        indexed_nums.sort()
        
        i = 0
        j = len(indexed_nums) - 1
        while i < j:
            _sum = indexed_nums[i][0] + indexed_nums[j][0]
            if _sum == target:
                return sorted([indexed_nums[i][1], indexed_nums[j][1]])
            elif _sum > target:
                j -= 1
            else:
                i += 1