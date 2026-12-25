class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        last = 1
        nums.sort()
        for i in nums:
            if (i & 1) == (last & 1):
                return i - 1 if i != 0 else 0 
            last = (i & 1)
        return nums[-1] + 1