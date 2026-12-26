class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = seen_dot = seen_exp = False

        for i, ch in enumerate(s):
            if "0" <= ch <= "9":
                seen_digit = True

            elif ch in "+-":
                if i > 0 and s[i - 1] not in "eE":
                    return False                  # sign only at the start or right after e/E

            elif ch == ".":
                if seen_dot or seen_exp:
                    return False                  # one dot only, and none after the exponent
                seen_dot = True

            elif ch in "eE":
                if seen_exp or not seen_digit:
                    return False                  # one exponent only, and digits must come before it
                seen_exp = True
                seen_digit = False                # digits are required after the exponent

            else:
                return False                      # letters or any other symbol

        return seen_digit