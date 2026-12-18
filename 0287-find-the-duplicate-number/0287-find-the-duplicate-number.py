class Solution(object):
    def findDuplicate(self, nums):
        slow=nums[0]
        fast=nums[0]
        while True:
            slow=nums[slow]
            fast=nums[nums[fast]]
            if fast==slow:
                break
        slow=nums[0]
        while fast!=slow:
            slow=nums[slow]
            fast=nums[fast]
            
        return fast