from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = len(s1) - 1
        perm = [0] * 26
        window = [0] * 26
        if len(s1) > len(s2):
            return False
        for i in range(l, len(s1)):
            print(i)
            perm[ord(s1[i]) - ord("a")] += 1
            window[ord(s2[i]) - ord("a")] += 1
        while r < len(s2) - 1:
            
            if(window == perm):
                print(window)
                print(perm)
                print("--")
                return True
            r += 1
            window[ord(s2[r]) - ord("a")] += 1
            window[ord(s2[l]) - ord("a")] -= 1
            l += 1
        
        return window == perm
            
            