class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsMap = {}

        for index, num in enumerate(nums):
            diff = target - num
            if diff in numsMap:
                return [numsMap[diff], index]
            numsMap[num] = index
        return 