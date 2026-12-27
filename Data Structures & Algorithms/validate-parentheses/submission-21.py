class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        string = s
        push = ["{", "[", "("]
        pair = {"}":"{", "]":"[", ")":"("}
        for i in s:
            if i not in pair:
                stack.append(i)
            elif not stack or stack[-1] != pair[i]:
                return False
            else:
                stack.pop()
        if stack:
            return False
        return True