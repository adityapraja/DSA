class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        sum = 0
        for n in nums:
            sum+=n
        minIndex = 0
        localSum = 0
        mindiff = float('inf')
        for i in range(len(nums)):
            n = nums[i]
            localSum+=n
            leftSum = (localSum//(i+1))
            rightSum = 0
            if i < len(nums) - 1:
                rightSum = ((sum - localSum)//(len(nums)-i-1))
            dist = abs( leftSum - rightSum )
            if dist < mindiff:
                mindiff = dist
                minIndex = i
                if dist == 0:
                    break

        return minIndex