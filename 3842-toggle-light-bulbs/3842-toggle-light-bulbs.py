class Solution(object):
    def toggleLightBulbs(self, bulbs):
        s = set()

        for i in bulbs:
            if i in s:
                s.remove(i)
            else:
                s.add(i)

        return sorted(s)