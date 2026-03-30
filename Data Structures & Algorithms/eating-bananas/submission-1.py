class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_speed = r

        while l <= r:
            mid = (l + r) // 2

            total_hours_need = sum(math.ceil(p / mid) for p in piles)

            if total_hours_need <= h:
                min_speed = min(min_speed, mid)
                r = mid - 1
            else:
                l = mid + 1
        
        return min_speed
