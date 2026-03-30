class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_start, res_end = 0, 0
        for i in range(len(s)):
            # odd palindrome
            start, end = self.helper(s, i, i)
            if end - start > res_end - res_start:
                res_start, res_end = start, end

            # even palindrome
            start, end = self.helper(s, i, i+1)
            if end - start > res_end - res_start:
                res_start, res_end = start, end

        return s[res_start:res_end+1]
    
    def helper(self, s, l, r):
        max_length = -1
        start = end = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r - l + 1) > max_length:
                max_length = (r - l + 1)
                start = l
                end = r
            l -= 1
            r += 1
        return start, end