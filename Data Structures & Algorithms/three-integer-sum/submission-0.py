class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        res = []

        for i in range(len(nums)-2):
            k = len(nums)-1
            j = i+1
            if i > 0:
                if nums[i] == nums[i-1]:
                    continue
            while j < k:
                currSum = nums[i] + nums[j] + nums[k]
                if currSum > 0:
                    k -= 1
                elif currSum < 0:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j = j+1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
        return res
