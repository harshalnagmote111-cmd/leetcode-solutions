class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n                      # first row: only one way to reach each cell

        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]        # from above (old dp[j]) + from the left (dp[j-1])

        return dp[-1] 