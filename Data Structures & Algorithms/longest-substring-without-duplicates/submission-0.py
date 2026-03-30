class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_substring = 0
        for ix, c in enumerate(s):
            curr_substring = 1
            chars = set()
            chars.add(c)

            for i in range(ix+1, len(s)):
                if s[i] in chars:
                    break
                chars.add(s[i])
                curr_substring += 1
            
            max_substring = max(max_substring, curr_substring)
        
        return max_substring
