class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        h = [0]*26
        for i in range(len(s1)):
            idx = ord(s1[i]) - ord('a')
            h[idx] += 1
        
        window = len(s1)
        l = 0
        for r in range(len(s2)):
            idx = ord(s2[r]) - ord('a')
            if h[idx] > 0:
                window -= 1
            h[idx] -= 1

            if r-l+1 > len(s1):
                idx = ord(s2[l])-ord('a') 
                if h[idx] >= 0:
                    window += 1
                h[idx] += 1
                l += 1
            
            if window == 0:
                return True
        
        return False