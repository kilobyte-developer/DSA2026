class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        mp = {}

        for i in arr:
            if i in mp:
                mp[i] += 1
            else:
                mp[i] = 1
        
        if len(mp.values()) != len(set(mp.values())):
            return False

        return True