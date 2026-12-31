class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        res = [0]*(len(gain)+1)
        maxAltitude = 0
        for i in range(len(gain)):
            res[i+1] = gain[i]+res[i]
        
        for i in res:
            maxAltitude = max(maxAltitude,i)
        return maxAltitude