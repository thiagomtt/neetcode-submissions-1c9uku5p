class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        nums_sorted = self.merge_sort(nums)
        return nums_sorted
    

    def merge_sort(self, arr):
        if len(arr) == 1:
            return arr
        
        l, r = 0, len(arr)-1
        m = len(arr) // 2

        left_sorted = self.merge_sort(arr[:m])
        right_sorted = self.merge_sort(arr[m:])

        return self.merge(left_sorted, right_sorted)
    
    def merge(self, left, right):
        res = []
        l = r = 0

        while l < len(left) and r < len(right):
            if left[l] <= right[r]:
                res.append(left[l])
                l += 1
            else:
                res.append(right[r])
                r += 1
        
        res.extend(left[l:])
        res.extend(right[r:])

        return res