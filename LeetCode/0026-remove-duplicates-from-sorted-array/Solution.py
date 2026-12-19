class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        last = nums[0]

        for x in nums:
            if x != last:
                nums[k] = x
                last = x
                k += 1

        return k
