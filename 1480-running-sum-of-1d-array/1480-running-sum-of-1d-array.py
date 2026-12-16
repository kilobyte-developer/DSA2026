class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # result = [nums[0]]
        # x = len(nums)
        # for num in range(1,x):
        #     result.append(nums[num]+result[num-1])

        # return result

        for i in range(1,len(nums)):
            nums[i] += nums[i-1]

        return nums