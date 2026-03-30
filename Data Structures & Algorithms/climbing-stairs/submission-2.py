class Solution:
    seen_results = {1: 1, 2: 2}
    
    def climbStairs(self, n: int) -> int:
        if n in self.seen_results:
            return self.seen_results[n]
        else:
            left = self.climbStairs(n-1)
            right = self.climbStairs(n-2)

            self.seen_results[n-1] = left
            self.seen_results[n-2] = right
            return left + right
        