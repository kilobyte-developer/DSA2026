class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        result = "".join(char for char in s if char.isalnum()).lower()
        l,r = 0,len(result)-1
        while(l<r):
            if result[l]!=result[r]:
                return False
            l+=1
            r-=1
        return True