class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        total = len(nums1) + len(nums2)
        left = self.kth(nums1, nums2, (total + 1) // 2)
        right = self.kth(nums1, nums2, (total + 2) // 2)
        return (left + right) / 2

    def kth(self, a, b, k):
        i = 0
        j = 0
        while True:
            if i == len(a):
                return b[j + k - 1]
            if j == len(b):
                return a[i + k - 1]
            if k == 1:
                return min(a[i], b[j])

            ni = min(i + k // 2, len(a))
            nj = min(j + k // 2, len(b))

            if a[ni - 1] <= b[nj - 1]:
                k -= ni - i
                i = ni
            else:
                k -= nj - j
                j = nj     