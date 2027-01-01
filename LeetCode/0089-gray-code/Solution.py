class Solution:
    def grayCode(self, n: int) -> list[int]:
        result = [0]

        for i in range(n):
            bit = 1 << i
            result += [x | bit for x in reversed(result)]

        return result