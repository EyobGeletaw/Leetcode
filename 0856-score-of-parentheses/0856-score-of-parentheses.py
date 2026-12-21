class Solution(object):
    def scoreOfParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack=[0]
        for i in s:
            if i=="(":
                stack.append(0)
            else:
                v=stack.pop()
                if v==0:
                    score=1
                else:
                    score=2*v
                stack[-1]+=score
        return stack.pop()

                    

