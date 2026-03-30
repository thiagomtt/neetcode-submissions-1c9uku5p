class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        appear = set()
        for n in nums:
            if n in appear:
                return True
            appear.add(n)
        return False