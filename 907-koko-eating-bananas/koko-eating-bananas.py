import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l,r = 1, max(piles)
        result = r
        while l <= r:
            k = (l + r) // 2
            count = 0
            for i in range(len(piles)):
                count += math.ceil(piles[i] / k)
            if count <= h:
                result = min(result, k) 
                r = k - 1
            else:
                l = k + 1
            
        return result