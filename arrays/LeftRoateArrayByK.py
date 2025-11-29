class Solution:
    def reverseArray(self,nums,start,end):
        while start < end:
            temp = nums[start]
            nums[start] = nums[end]
            nums[end] = temp
            start +=1
            end -=1


    def rotateArray(self, nums, k: int) -> None:
         k = k % len(nums)
         n = len(nums)
         #nums[:] = nums[k : ] + nums[0:k] - 1 line answer

         self.reverseArray(nums,0, k-1)
         self.reverseArray(nums,k,n-1)
         self.reverseArray(nums,0,n-1)

          


# nums[:] = nums[1:] + nums[0:1]
