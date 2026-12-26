class Solution:
    def twoSum(self, target:int, nums: list[int], index: int) -> list[list[int]]:
        l = index
        r = len(nums)-1

        res = []
        while (l<r):
            current_sum = nums[l] + nums[r]
            if (current_sum == target):
                res.append([-target, nums[l], nums[r]])
                l += 1
                r -= 1
                while (nums[l]==nums[l-1] and l<r):
                    l += 1
                while (nums[r]==nums[r+1] and l<r):
                    r -= 1

            elif (current_sum > target):
                r -= 1
            else:
                l += 1

        return res

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        res = []
        for i,num in enumerate(nums):
            if (i>0 and num == nums[i-1]): #skip duplicated triplets
                continue
            num_triplets = self.twoSum(-num, nums, i+1)
            res.extend(num_triplets)
        
        return res