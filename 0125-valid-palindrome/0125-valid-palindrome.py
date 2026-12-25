class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        isPalindrome = "".join(char for char in s if char.isalnum()).lower()

        l = 0
        r = len(isPalindrome)-1

        while l<r:
            if isPalindrome[l] != isPalindrome[r]:
                return False
            l+=1
            r-=1
        return True