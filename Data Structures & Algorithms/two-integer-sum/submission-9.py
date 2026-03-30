class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        cache = {}

        for ix, n in enumerate(nums):
            remaining = target - n
            if remaining in cache:
                return [min(ix, cache[remaining]), max(ix, cache[remaining])]
            cache[n] = ix