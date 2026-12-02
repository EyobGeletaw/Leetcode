from collections import Counter
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        counts=Counter(magazine)
        for ch in ransomNote:
            if counts[ch] == 0:
                return False
            counts[ch] -= 1

        return True