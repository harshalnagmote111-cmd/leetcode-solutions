class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        strs = list(map(str, nums))

        def compare(a, b):
            if a + b > b + a:
                return -1      # a comes first
            if a + b < b + a:
                return 1       # b comes first
            return 0

        strs.sort(key=cmp_to_key(compare))

        if strs[0] == "0":
            return "0"         # all zeros, so avoid "000"

        return "".join(strs)