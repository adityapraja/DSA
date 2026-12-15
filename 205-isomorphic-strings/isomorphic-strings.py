class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        chars = {}     
        chart = {}
        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if s[i] not in chars:
                chars[s[i]] = i
            if t[i] not in chart:
                chart[t[i]] = i
            if chars[s[i]] != chart[t[i]]:
                return False
        return True
