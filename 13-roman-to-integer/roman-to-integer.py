class Solution:
    def romanToInt(self, s: str) -> int:
        val = {'I': 1,'V': 5,'X': 10,'L': 50,'C': 100,'D': 500,'M': 1000}
        value = 0
        for i in range(len(s)):
            if i == len(s) - 1:
                value+= val.get(s[i])
            elif val.get(s[i]) < val.get(s[i+1]):
                value -= val.get(s[i])
            else:
                value += val.get(s[i])
            

        return value
