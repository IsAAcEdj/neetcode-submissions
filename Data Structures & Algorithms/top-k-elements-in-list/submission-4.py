class Solution:
    from collections import defaultdict
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = defaultdict(int)
        res = []
        for i in (nums):
            dic[i] += 1
        for i in range(k):
            res.append(max(dic, key=dic.get))
            dic[max(dic, key=dic.get)] = 0
        return res