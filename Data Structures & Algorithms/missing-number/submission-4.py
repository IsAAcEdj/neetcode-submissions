class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        l = len(nums)
        exsum = int((l * (l + 1)) / 2)
        rsum = 0
        for i in nums:
            rsum += i
        return exsum - rsum