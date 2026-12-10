class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        numIndex = {num:i for i,num in enumerate(nums)}    

        for oldVal,newVal in operations:
            index = numIndex[oldVal]
            nums[index] = newVal
            numIndex.pop(oldVal)
            numIndex[newVal] = index 
        
        return nums