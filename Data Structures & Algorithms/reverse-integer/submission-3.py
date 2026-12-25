class Solution:
    def reverse(self, x: int) -> int:
        s = f"{x}"
        s = s[::-1]
        if(s[-1] == "-"):
            return -int(s[:-1]) if abs(int(s[:-1])) < (2**31) else 0
        return int(s) if abs(int(s)) < (2**31) else 0