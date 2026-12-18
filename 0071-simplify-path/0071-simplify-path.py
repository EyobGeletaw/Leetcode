class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """
        stack=[]
        parts=path.split("/")
        for i in parts:
            if i=="" or i==".":
                continue
            if i=='..':
                if stack:
                    stack.pop()
            else:
                stack.append(i)
        return "/" + "/".join(stack)