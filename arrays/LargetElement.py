class Solution:
    def largestElement(self, nums):
        nums.sort(reverse = True)
        
        return nums[0]