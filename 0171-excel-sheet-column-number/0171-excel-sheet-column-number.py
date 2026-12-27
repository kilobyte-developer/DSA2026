class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        total = 0
        for i in columnTitle:
            number = alphabet.index(i) + 1
            total = total*26+number
        return total