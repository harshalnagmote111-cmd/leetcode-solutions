class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)                 # how many characters are still needed
        best_start, best_len = 0, float("inf")
        left = 0

        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1             # this character fills a real need
            need[ch] -= 1                # can go negative for extra copies

            if missing == 0:             # window is valid, so shrink it
                while need[s[left]] < 0:
                    need[s[left]] += 1   # this character was extra, so drop it
                    left += 1

                if right - left + 1 < best_len:
                    best_start, best_len = left, right - left + 1

                need[s[left]] += 1       # drop the last needed character
                missing += 1
                left += 1

        return "" if best_len == float("inf") else s[best_start:best_start + best_len]