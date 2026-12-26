# we could use backtracking to simulate all possible jumps from a position and check if
# there is a path from that position given an allowed jump that reaches the last index
# Time complexity - O(J^n), where J is maximum jump length allowed

# Start backwards - not very useful
# I have a variable to identify my current reach
# FOr each reachable position I increment my reach
# If I do not have reachable positions and have not reached last index, I return false
# If my reach ever reaches last index, I return true

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        
        reach = 0
        for i,jump_length in enumerate(nums):
            if reach < i:
                return False
            reach = max(reach, i+jump_length)
            if (reach >= len(nums)-1):
                return True

        return False

# time complexity O(n)
# space complexity O(1)

