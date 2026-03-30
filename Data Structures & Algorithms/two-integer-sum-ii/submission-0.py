class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start, end = 0, len(numbers)-1

        sum_up = numbers[start] + numbers[end]

        while sum_up != target:
            if sum_up > target:
                end -= 1
            if sum_up < target:
                start += 1
            sum_up = numbers[start] + numbers[end]
        
        return [start+1, end+1]