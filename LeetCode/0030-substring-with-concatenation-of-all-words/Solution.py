class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        w = len(words[0])
        total = len(words)
        need = Counter(words)
        result = []

        for offset in range(w):
            left = offset
            count = 0
            seen = Counter()

            for right in range(offset, len(s) - w + 1, w):
                word = s[right:right + w]

                if word in need:
                    seen[word] += 1
                    count += 1

                    # too many copies of this word: shrink from the left
                    while seen[word] > need[word]:
                        seen[s[left:left + w]] -= 1
                        left += w
                        count -= 1

                    if count == total:
                        result.append(left)
                        # drop the leftmost word so the window can keep sliding
                        seen[s[left:left + w]] -= 1
                        left += w
                        count -= 1
                else:
                    seen.clear()                 # invalid word: restart after it
                    count = 0
                    left = right + w

        return result 