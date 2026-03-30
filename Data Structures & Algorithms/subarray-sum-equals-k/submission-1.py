class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        N = len(nums)
        res = 0
        prev_sum = {0: 1}

        curr_sum = 0
        for n in nums:
            curr_sum += n
            if (curr_sum - k) in prev_sum:
                res += prev_sum[(curr_sum - k)]
            if curr_sum in prev_sum:
                prev_sum[curr_sum] += 1
            else:
                prev_sum[curr_sum] = 1

        return res