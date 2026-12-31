class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]

        for x in nums:
            result += [subset + [x] for subset in result]

        return result