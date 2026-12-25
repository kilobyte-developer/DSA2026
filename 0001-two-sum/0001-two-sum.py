class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        mp = {}
        for i, num in enumerate(nums):
            diff = target - num
            
            if diff in mp:
                return [mp[diff],i]  
            else:
                mp[num] = i
