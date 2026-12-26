#maximum subarray sum using divide and conquer
class Solution:
    def maxCrossingPartitions(self, nums: list[int], mid: int)->int:
        #maximum prefix of the right half 
        
        curr_sum = nums[mid]
        best_right_sum = nums[mid]
        for i in range(mid+1,len(nums)):
            curr_sum += nums[i]
            best_right_sum = max(best_right_sum, curr_sum)
        
        #maximum prefix
        curr_sum = nums[mid-1]
        best_left_sum = nums[mid-1]        
        for i in range(mid-2, -1, -1):
            curr_sum += nums[i]
            best_left_sum = max(curr_sum, best_left_sum)
           
        return best_left_sum + best_right_sum

    def maxSubArray(self, nums: list[int]) -> int:
        #divide and conquer
        if len(nums) == 1:
            return nums[0] 
        
        mid = len(nums)//2
        return max(self.maxSubArray(nums[:mid]), self.maxSubArray(nums[mid:]),self.maxCrossingPartitions(nums, mid))