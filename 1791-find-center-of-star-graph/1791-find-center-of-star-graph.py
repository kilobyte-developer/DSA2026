class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        mp = {}
        k = len(edges)
        for i in edges:
            for j in i:
                if j in mp:
                    mp[j] += 1
                else:
                    mp[j] = 1

                if mp[j] == k:
                    return j
        