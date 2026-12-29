class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        mid = 0
        while l < r:
            mid = (l + r) // 2
            print(nums[mid])
            if nums[mid] > nums[r]:
                print(nums[mid], r, "l")
                l = mid + 1
            else:
                print(nums[mid], "r")
                r = mid
        
        return nums[l]