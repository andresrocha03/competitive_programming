#Problem: Find maximum subarray sum in an array of integers.
#Solution: Use a sliding window to keep track of the current sum and the best sum. You take new element or start a new window.


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # initialize a window and slide it through the array
        # when analyzing a potential new element x for the array,
            # I either take the element into subarray or start a new subarray
            # that depends on what would result in the greatest sum
        
        i = 1
        curr_sum = nums[0]
        best_sum = nums[0]
        while i < len(nums):
            curr_sum = max(nums[i], curr_sum+nums[i])
            best_sum = max(best_sum, curr_sum)
            i += 1

        return best_sum
        