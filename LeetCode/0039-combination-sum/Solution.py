class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                num = candidates[i]
                if num > remaining:
                    break                      # sorted, so all later numbers are too big
                path.append(num)
                backtrack(i, remaining - num)  # i, not i + 1: reuse is allowed
                path.pop()

        backtrack(0, target)
        return result