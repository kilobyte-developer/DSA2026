class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # if len(s) == 0:
        #     return True
        # if len(t) == 0:
        #     return False
        l,r = 0,0

        while(r<len(t) and l<len(s)):
            if s[l] == t[r]:
                l+=1
                r+=1
            else:
                r+=1
        if l != len(s):
            return False
        else:
            return True