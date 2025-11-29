class Solution:
    def rotateArrayByOne(self, nums):
        new_arr=[]
        for i in range(1, len(nums)):
            new_arr.append(nums[i])
        
        new_arr.append(nums[0])

        nums[:] = new_arr

        # nums[:] = nums[1:] + nums[0:1]