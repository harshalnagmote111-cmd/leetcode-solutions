class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i, n = 0, len(nums)

        while i < n:
            if nums[i] == val:
                nums[i] = nums[n - 1]   # replace with the last element
                n -= 1                  # don't advance i, re-check the swapped value
            else:
                i += 1

        return n