class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        rate = max(piles)
        while l <= r:
            mid = (l + r) // 2
            hours = 0
            for i in piles:
                hours +=  math.ceil(i / mid)
            if hours > h :
                l = mid + 1
            else:
                if mid < rate:
                    rate = mid
                r = mid - 1
            
        return rate