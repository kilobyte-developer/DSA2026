class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        
        mp = {}

        for ch in s:
            
            if ch not in mp:
                mp[ch] = 1
            else:
                mp[ch] +=1
            
        for i,ch in enumerate(s):
            if mp[ch] == 1:
                return i

        return -1