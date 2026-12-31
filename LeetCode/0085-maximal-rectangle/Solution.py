class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        cols = len(matrix[0])
        heights = [0] * cols
        best = 0

        for row in matrix:
            for j in range(cols):
                heights[j] = heights[j] + 1 if row[j] == "1" else 0
            best = max(best, self.largest_in_histogram(heights))

        return best

    def largest_in_histogram(self, heights: list[int]) -> int:
        stack = []                                   # indices with increasing heights
        best = 0

        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0    # 0 at the end flushes the stack
            while stack and h < heights[stack[-1]]:
                height = heights[stack.pop()]
                left = stack[-1] if stack else -1
                best = max(best, height * (i - left - 1))
            stack.append(i)

        return best