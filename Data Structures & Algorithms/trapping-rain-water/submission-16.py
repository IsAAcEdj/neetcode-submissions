class Solution:
    def trap(self, height: List[int]) -> int:
        amount = 0
        l = 0
        r = len(height) - 1
        lM, rM = height[l], height[r]
        while l < r:
            if height[l] <= height[r]:
                l += 1
                if(height[l] > lM):
                    lM = height[l]
                else:
                    held = (min(lM, rM) - height[l])
                    if held > 0:
                        amount += held
            else:
                r -= 1
                if(height[r] > rM):
                    rM = height[r]
                else:
                    held = (min(lM, rM) - height[r])
                    if held > 0:
                        amount += held
        return amount       
        