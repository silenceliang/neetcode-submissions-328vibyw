class Solution:
    def minWindow(self, s: str, t: str) -> str:
        f = Counter(t)
        min_window = len(t)
        res = ""
        l = 0
        for r in range(len(s)):
            if s[r] in f:
                if f[s[r]] > 0:
                    min_window-=1
                f[s[r]]-=1

            while min_window == 0:
                if not res or r-l+1 < len(res):
                    res = s[l:r+1]
                if s[l] in f:
                    if f[s[l]] >= 0:
                        min_window += 1
                    f[s[l]]+=1
                l+=1
                
        return res

                


