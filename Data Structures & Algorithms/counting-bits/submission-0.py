class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0] * (n + 1)
        for i in range(1, n + 1):
            t = i
            while t != 0:
                res[i] += 1 if t & 1 else 0
                t >>= 1
        return res