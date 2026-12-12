class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            seen[nums[i]] = i
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen and seen[need] != i:
                return [i,seen[need]]
        

