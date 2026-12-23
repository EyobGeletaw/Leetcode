class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        
        def check(r):
            stack=[]
            for i in r:
                if i =='#':
                    if stack:
                         stack.pop()
                else:
                    stack.append(i)
            return ''.join(stack)
        return check(s)==check(t)
