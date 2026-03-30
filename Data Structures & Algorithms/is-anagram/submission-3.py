from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letters_s = defaultdict(int)
        letters_t = defaultdict(int)

        for i in range(len(s)):
            letters_s[s[i]] += 1
            letters_t[t[i]] += 1
        
        for k, v in letters_s.items():
            if letters_t.get(k, -1) != v:
                return False
        return True 