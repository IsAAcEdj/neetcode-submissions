import heapq
class Solution:
    def putMarbles(self, weights: List[int], k: int) -> int:
        pqmax = []
        pqmin = []
        minimum = maximum = 0
        if k <= 1:
            return 0
        for i in range (len(weights) - 1):
            heapq.heappush(pqmax, weights[i] + weights[i + 1])
            heapq.heappush(pqmin, -(weights[i] + weights[i + 1]))
        for i in range (k - 1):
            maximum += heapq.heappop(pqmax)
            minimum += -heapq.heappop(pqmin)
        return -(maximum - minimum)