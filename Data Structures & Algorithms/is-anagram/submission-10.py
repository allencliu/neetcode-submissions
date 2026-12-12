class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        outS, outT = {}, {}

        for i in range(len(s)):
            outS[s[i]] = 1 + outS.get(s[i], 0)
            outT[t[i]] = 1 + outT.get(t[i], 0)
        
        return outS == outT