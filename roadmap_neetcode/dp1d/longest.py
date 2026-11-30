#Problem: Given an integer array nums, return the length of the longest strictly increasing subsequence.
#SOLUTION: Use a dp array to store the smallest tail for all increasing subsequences with different lengths. For each number, use binary search to find the first element in tails that is greater than or equal to num. If such an element is found, replace it with num. Otherwise, append num to tails. The length of tails will be the length of the longest increasing subsequence.

from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails = [] # tails[k] stores the smallest element of a subseq of length k+1

        for num in nums:
            idx = bisect_left(tails, num)

            if idx == len(tails):
                tails.append(num)
            else:
                tails[idx] = num

        return len(tails)