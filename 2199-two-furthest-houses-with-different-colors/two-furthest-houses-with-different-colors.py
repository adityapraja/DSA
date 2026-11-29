class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        maxDist = 0
        for i in range(len(colors)):
            for j in range(i+1,len(colors)):
                if colors[i] != colors[j]:
                    maxDist = max(maxDist,abs(i-j))
                
            
        
        return maxDist
