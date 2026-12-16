class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        l = 0 
        r = n - 1 
        i = 0 

        def swap(i,j):
            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp
        
        while i <= r:
            if nums[i] == 0:
                swap(l,i)
                l+=1
            elif nums[i] == 2:
                swap(i,r)
                r-=1
                continue
            i+=1
            
        