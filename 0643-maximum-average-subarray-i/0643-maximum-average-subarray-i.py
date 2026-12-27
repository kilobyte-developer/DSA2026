
class Solution(object):
    def findMaxAverage(self, nums, k):
        
        l = 0
        r = k - 1
        currSum = 0

        for i in range(k):
            currSum += nums[i]

        maxSum = currSum

        while r < len(nums) - 1:
            
            currSum -= nums[l]
            l += 1

            r += 1
            currSum += nums[r]

            maxSum = max(currSum, maxSum)

        return maxSum / float(k)
