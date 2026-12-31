class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lSum,rSum = 0, sum(nums)
        for i in range(len(nums)):
            lSum += nums[i]
            if lSum == rSum:
                return i
            rSum -= nums[i]
        return -1 