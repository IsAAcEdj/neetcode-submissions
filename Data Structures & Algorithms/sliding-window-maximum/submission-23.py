class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        r = k
        pq = []
        res = []
        for i in range(k):
            heapq.heappush(pq, [-nums[i], i])
        res.append(-pq[0][0])
        while (r < len(nums)):
            print(nums[r])
            heapq.heappush(pq, [-nums[r], r])
            print(pq[0][0])
            while(pq[0][1] <= l):
                heapq.heappop(pq)
                print("A")
            res.append(-pq[0][0])
            l += 1
            r += 1
        return res