class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sc = len(s)
        tc = len(t)
        if sc != tc:
            return False
        smapc = {}
        tmapc = {}
        for i in range(sc):
            smapc[s[i]] = smapc.get(s[i], 0) + 1
            tmapc[t[i]] = tmapc.get(t[i], 0) + 1
        return smapc == tmapc
        