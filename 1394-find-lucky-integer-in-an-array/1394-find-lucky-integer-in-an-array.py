class Solution(object):
    def findLucky(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        mp = {}
        count, lucky = 0,-1
        for i in arr:
            if i in mp:
                mp[i] += 1
                # if mp[i] == i:
                #     count = i
                #     lucky = max(lucky,count)
            else:
                mp[i] = 1
                # if mp[i] == i:
                #     count = i
                #     lucky = max(lucky,count)

        for i,j in mp.items():
            if i == j:
                count = i
                lucky = max(lucky,count)      
        return lucky