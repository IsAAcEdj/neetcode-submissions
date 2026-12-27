from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        res = 0
        sub = defaultdict(int)
        cur = 0
        gap = k
        while(r < len(s)):
            sub[s[r]] += 1
            while(sum(sub.values()) - max(sub.values()) > gap):
                cur -= 1
                sub[s[l]] -= 1
                l += 1
                if(l > r):
                    r = l
                continue
            r += 1
            cur += 1
            if cur > res:
                res = cur
        return res
