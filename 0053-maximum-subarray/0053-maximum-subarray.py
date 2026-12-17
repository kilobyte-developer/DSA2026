class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxSum = nums[0]
        curSum = 0

        for i in range(len(nums)):
            curSum += nums[i]

            maxSum = max(curSum, maxSum)

            if curSum<0:
                curSum = 0
        
        return maxSum

