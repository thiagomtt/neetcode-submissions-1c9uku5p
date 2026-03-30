class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = sub_sum = L = 0

        for R in range(len(arr)):
            if R - L + 1 > k:
                sub_sum -= arr[L]
                L += 1
                
            sub_sum += arr[R]

            if (R - L + 1 == k) and (sub_sum / k >= threshold):
                res += 1

        return res