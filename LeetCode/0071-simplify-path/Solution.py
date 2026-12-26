class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        for part in path.split("/"):
            if part == "..":
                if stack:
                    stack.pop()          # go up one level (does nothing at the root)
            elif part and part != ".":
                stack.append(part)       # a real directory or file name

        return "/" + "/".join(stack) 