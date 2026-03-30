class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        for i in range(len(s)):
            # odd palindromes
            res += self.helper(s, i, i)
            # even palindromes
            res += self.helper(s, i, i+1)
        
        return res
    
    def helper(self, s, l, r):
        total_palindromes = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
                total_palindromes += 1
                l -= 1
                r += 1
        return total_palindromes