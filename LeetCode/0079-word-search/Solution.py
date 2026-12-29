class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def dfs(r, c, k):
            if k == len(word):
                return True
            if r < 0 or c < 0 or r >= m or c >= n or board[r][c] != word[k]:
                return False

            tmp = board[r][c]
            board[r][c] = "#"                     # mark as used on this path

            found = (dfs(r + 1, c, k + 1) or dfs(r - 1, c, k + 1) or
                     dfs(r, c + 1, k + 1) or dfs(r, c - 1, k + 1))

            board[r][c] = tmp                     # restore for other paths
            return found

        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        return False