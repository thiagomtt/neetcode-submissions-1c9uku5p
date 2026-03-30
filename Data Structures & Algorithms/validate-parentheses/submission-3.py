class Solution:
    def isValid(self, s: str) -> bool:
        map_chars = {
            '(': ')',
            '{': '}',
            '[': ']',
        }
        stack = []
        for char in s:
            # open
            if char in map_chars.keys():
                stack.append(char)
                continue
            # close
            if stack:
                if map_chars[stack.pop(-1)] != char:
                    return False
            else:
                return False
        return not stack