class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        mp = {}
        res = []
        for i in nums:
            if i in mp:
                mp[i] += 1
            else:
                mp[i] = 1

        for k,v in mp.items():
            if v > (len(nums)/3):
                res.append(k)
        return res