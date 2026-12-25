class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        for b in range(32):
            if (1 << b) & n:
                res += 1
        return res