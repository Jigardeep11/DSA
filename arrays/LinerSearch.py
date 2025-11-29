class Solution:
    def linearSearch(self, nums, target):
        kength = len(nums)
        for i in range(0,kength):
            if target == nums[i]:
                return i
    
        return -1
