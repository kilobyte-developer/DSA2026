class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        l = 0
        r = l+1
        # n = len(nums)
        while r<len(nums) :

            if nums[r] == nums[l]:
                r+=1
            else:
                nums[l+1] = nums[r]
                l+=1
        
        return l+1