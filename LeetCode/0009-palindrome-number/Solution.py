class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        div = 1
        while x // div >= 10:
            div *= 10                  # div = 10^(digits - 1)

        while x:
            if x // div != x % 10:     # first digit vs last digit
                return False
            x = (x % div) // 10        # remove both digits
            div //= 100                # two digits fewer
        return True 