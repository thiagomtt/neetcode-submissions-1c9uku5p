class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_sequence = 0

        for num in nums:
            curr_sequence = 0
            if num-1 in nums_set:
                continue
            
            curr_sequence += 1

            while num+1 in nums:
                curr_sequence += 1
                num += 1
            
            max_sequence = max(max_sequence, curr_sequence)
        
        return max_sequence