class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        mp = {}
        if len(s)!= len(t):
            return False

        for ch in s:
            mp[ch] = mp.get(ch,0)+1
        
        for ch in t:
            if ch not in mp or mp[ch] == 0:
                return False
            mp[ch] -= 1
        
        return True
