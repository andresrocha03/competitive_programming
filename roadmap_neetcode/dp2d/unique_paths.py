#Problem: Given a grid of m x n, find the number of unique paths from top left to bottom right. You can only move down or right.
#Solution: Use dfs to traverse the grid and memoization to store the number of unique paths.

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        memo = {}
        def dfs(i: int, j:int)->int:
            """
            Returns the number of unique paths from i,j to m-1,n-1
            """
            if i == m-1 and j == n-1:
                return 1

            if (i,j) in memo:
                return memo[i,j]

            num_paths = 0
            #I can go down
            if i+1 < m:
                num_paths += dfs(i+1, j)

            #i can go right
            if j+1 < n:
                num_paths += dfs(i, j+1)

            memo[i,j] = num_paths
            return num_paths


        return dfs(0,0)

        
