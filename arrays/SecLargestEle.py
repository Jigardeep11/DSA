class Solution:
    def secondLargestElement(self, nums):
        nums.sort(reverse = True)
        largest = nums[0]
        to = len(nums)
        for i in range(0,to):
            if nums[i] < largest:
                return nums[i]
        return -1
