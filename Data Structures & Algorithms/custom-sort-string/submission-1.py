class Solution:
    def customSortString(self, order: str, s: str) -> str:
        output = ''
        
        char_count = collections.defaultdict(int)

        for c in s:
            char_count[c] += 1
        
        for c in order:
            if c in char_count:
                output += c * char_count[c]
                del char_count[c]
        
        for k, v in char_count.items():
            output += k * v
        
        return output

