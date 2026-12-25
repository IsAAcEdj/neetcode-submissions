class Solution:
    def reverseBits(self, n: int) -> int:
        t = 0
        count = 0
        for i in range(32):
            t |= (n & 1)
            n >>= 1
            t <<= 1
        return t // 2
        