class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)

        for i in range(n):
            if nums[i] <= 0 or nums[i] > n:
                nums[i] = n + 1               # neutralize useless values

        for i in range(n):
            v = abs(nums[i])
            if v <= n and nums[v - 1] > 0:
                nums[v - 1] = -nums[v - 1]    # mark v as present

        for i in range(n):
            if nums[i] > 0:
                return i + 1

        return n + 1 