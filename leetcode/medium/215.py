#trivial solution is to sort the array and return arr[len(nums) - k] - O(nlogn)
#we can use a minheap of size k. We insert element x if x >= heap.top() or if heap.size() < k
#each insertion costs logK and we may insert all n elements in worst case -> O(nlogk) time complexity which is already better than sorting
#we could use buckets, but then we depend on magnitude of entry values
#we could use quickselect:
#select a pivot, put everything lower than it before it and everything greater than it after it.
#keep doing this until we manage to find a pivot that keeps k elements in the greater partition.


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        left, right = 0, len(nums)-1
        target = len(nums)-k

        while (left < right):
            lb, ub = left, right
            i = lb
            pivot = nums[random.randint(left, right)]

            while i <= ub:
                if nums[i] < pivot:
                    nums[lb], nums[i] = nums[i], nums[lb]
                    lb += 1
                    i+= 1
                elif nums[i] > pivot: 
                    nums[ub], nums[i] = nums[i], nums[ub]
                    ub -= 1
                else:
                    i+= 1
    
            if target < lb:
                right = lb - 1
            elif target > ub:
                left = ub + 1
            elif  lb <= target <= ub:
                return pivot

        return nums[left]
