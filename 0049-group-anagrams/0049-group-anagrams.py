class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        mp = {}

        for word in strs:
            key = "".join(sorted(word))
        
            if key not in mp:
                mp[key] = []
            
            mp[key].append(word)

        return list(mp.values())