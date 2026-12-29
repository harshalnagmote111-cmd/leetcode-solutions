class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue                         # skip duplicate at this level
                if candidates[i] > remaining:
                    break                            # sorted, so everything after is too big

                path.append(candidates[i])
                backtrack(i + 1, remaining - candidates[i])   # i + 1: each number is used once
                path.pop()

        backtrack(0, target)
        return result