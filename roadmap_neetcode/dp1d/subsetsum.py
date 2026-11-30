#Ṕroblem: given an integer array, find if it can be partitioned into two subsets such that the sum of elements in both subsets is equal.
#Solution: Check if we can find a subset with sum equal to half of the total sum of the array.

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)

        if total_sum%2 != 0:
            return False

        target = total_sum // 2
        dp = [False]*(target+1)
        dp[0] = True

        for x in nums:
           for s in range(target, x - 1, -1):
                dp[s] = dp[s] or dp[s - x]
            
        if (dp[target]):
            return True

        return False