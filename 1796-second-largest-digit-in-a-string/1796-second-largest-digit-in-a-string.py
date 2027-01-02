class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        high, secondHigh = -1, -1
        
        for ch in s:
            if ch.isdigit():
                val = int(ch)
                if val > high:
                    secondHigh = high
                    high = val
                elif secondHigh < val < high:
                    secondHigh = val
                    
        return secondHigh
