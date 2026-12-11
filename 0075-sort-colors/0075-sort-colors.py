class Solution(object):
    def sortColors(self, nums):
        left = 0          # next position for 0
        current = 0       # current element
        right = len(nums) - 1   # next position for 2
        
        while current <= right:
            if nums[current] == 0:
                nums[left], nums[current] = nums[current], nums[left]
                left += 1
                current += 1
                
            elif nums[current] == 2:
                nums[current], nums[right] = nums[right], nums[current]
                right -= 1
                
            else:  # nums[current] == 1
                current += 1