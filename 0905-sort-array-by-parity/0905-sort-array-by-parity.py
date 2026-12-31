class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l,r = 0, len(nums)-1
        n = len(nums)
        res = [0]*n
        for i in range(len(nums)):
            if nums[i]%2 == 0:
                res[l] = nums[i]
                l+=1
            else:
                res[r] = nums[i]
                r-=1
        return res