class Solution:

    def encode(self, strs: List[str]) -> str:
        string_out = ''

        for string in strs:
            string_out += f'{len(string)}#{string}'
        
        return string_out


    def decode(self, s: str) -> List[str]:
        list_out = []

        while s:
            length, string = s.split('#', 1)
            list_out.append(string[:int(length)])
            s = string[int(length):]

        return list_out