class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        l = 0
        result = "".join(char for char in s if char.isalnum()).lower()
        r = len(result) -1

        while(l<r):
            if result[l] == result[r]:
                l+=1
                r-=1
            else:
                return False
        
        return True