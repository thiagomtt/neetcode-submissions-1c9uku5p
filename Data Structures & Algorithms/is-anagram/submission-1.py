class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sl = Counter(s)
        for char in t:
            sl[char] -= 1
        for k in sl:
            if sl[k] != 0:
                return False
        return True