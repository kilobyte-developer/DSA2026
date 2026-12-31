class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mp = {}
        sum = 0
        for i in nums:
            if i in mp:
                mp[i] += 1
            else:
                mp[i] = 1
        
        for k,v in mp.items():
            if v == 1:
                sum += k
        return sum