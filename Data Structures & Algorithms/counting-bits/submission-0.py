class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0] * (n+1)

        for i in range(n+1):
            start = i
            count = 0
            while start > 0:
                if start & 1 == 1:
                    count += 1
                start = start >> 1
            output[i] = count

        return output