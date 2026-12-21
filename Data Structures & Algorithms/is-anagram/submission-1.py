class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cs = Counter(s)
        ct = Counter(t)
        for k in cs:
            if k not in ct:
                return False
            if cs[k] != ct[k]:
                return False
        
        for k in ct:
            if k not in cs:
                return False
            if cs[k] != ct[k]:
                return False
        return True