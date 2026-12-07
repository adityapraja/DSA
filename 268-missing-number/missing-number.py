class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        final = n*(n+1)//2
        sum = 0
        for n in nums:
            sum+=n
        
        return final-sum