class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        cycle = 2 * (numRows - 1)
        result = [s[0::cycle]]                    # first row

        for r in range(1, numRows - 1):           # middle rows
            down = s[r::cycle]
            up = s[cycle - r::cycle]
            mixed = [""] * (len(down) + len(up))
            mixed[::2] = down
            mixed[1::2] = up
            result.append("".join(mixed))

        result.append(s[numRows - 1::cycle])      # last row
        return "".join(result)