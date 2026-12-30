class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        mp = {}
        count = 0
        for ch in arr:
            if ch in mp:
                mp[ch] += 1
            else:
                mp[ch] = 1
        
        for ch in arr:
            if mp[ch] == 1:
                count += 1
                if count == k:
                    kth = "".join(ch)
                    break
        
        if count == k:
            return kth
        else:
            return ""