class Solution:
    def romanToInt(self, s: str) -> int:
        c = s.count
        return (1000 * c("M") + 500 * c("D") + 100 * c("C")
                + 50 * c("L") + 10 * c("X") + 5 * c("V") + c("I")
                - 2 * (c("IV") + c("IX"))
                - 20 * (c("XL") + c("XC"))
                - 200 * (c("CD") + c("CM"))) 