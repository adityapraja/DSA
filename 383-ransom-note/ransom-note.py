class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
        count = dict()
        for ch in magazine: 
            count[ch] = count.get(ch,0) + 1

        for ch  in ransomNote:
            if count.get(ch,0) == 0:
                return False
            else:
                count[ch] -=1

        return True 