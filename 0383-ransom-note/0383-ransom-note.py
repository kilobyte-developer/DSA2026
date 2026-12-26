class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        mp = {}

        if len(ransomNote) > len(magazine):
            return False

        for ch in magazine:
            mp[ch] = mp.get(ch,0)+1
        
        for ch in ransomNote:
            if ch not in mp or mp[ch] == 0:
                return False
            mp[ch] -= 1
        
        return True