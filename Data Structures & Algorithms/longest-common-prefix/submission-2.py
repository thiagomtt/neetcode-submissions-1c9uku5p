class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        lcp = ''
        ix = 0
        for char in strs[0]:
            for word in strs[1:]:
                if ix >= len(word) or word[ix] != char:
                    return lcp
            lcp += char
            ix += 1
        
        return lcp