class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        result = nums.copy()
        n = len(result)
        for i in range(n-1):
            if result[i] == result[i+1]:
                result[i] = result[i] * 2
                result[i+1] = 0

            
        left ,right = 0, 0
         
        while right < n:
            if result[right] != 0:
                result[left] , result[right] = result[right] ,result[left]
                right+=1
                left+=1
            else:
                right+=1

        return result
                

