class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        stack=[]
        result=[0]*len(temperatures)
        for i in range(len(temperatures)):
            while stack and temperatures[i]> temperatures[stack[-1]]:
                previous=stack.pop()
                result[previous]=i-previous
            stack.append(i)
        return result
