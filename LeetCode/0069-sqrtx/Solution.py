class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x
        answer = 0

        while low <= high:
            mid = (low + high) // 2

            if mid * mid <= x:
                answer = mid              # mid works, so try something bigger
                low = mid + 1
            else:
                high = mid - 1

        return answer  