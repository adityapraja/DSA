class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        numIndex = dict()
        for i in range(len(nums)):
            numIndex[nums[i]] = i       

        for [oldVal,newVal] in operations:
            index = numIndex[oldVal]
            nums[index] = newVal
            numIndex[newVal] = index
            numIndex.pop(oldVal)
             
        
        return nums