class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()
        k = 0
        for index in range(len(nums)):
            if nums[index] not in seen:
                seen.add(nums[index])
                nums[k] = nums[index]
                k += 1
        
        return k