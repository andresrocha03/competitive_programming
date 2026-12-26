#Problem: GIven two strings, compute minimum number of operations to turn word1 into word2. You can insert, remove or replace a character at any position.
#Solution: Use dp to evaluate best operation based on previous processed characters.

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n,m = len(word1), len(word2)

        dp = [[0]*(m+1) for _ in range(n+1)]


        for i in range(n + 1):
            dp[i][0] = i

        for j in range(m + 1):
            dp[0][j] = j
       
        for i in range(1,n+1):
            for j in range(1,m+1):
                insert = dp[i][j-1] + 1
                remove = dp[i-1][j] + 1
                change = dp[i-1][j-1] + (word1[i-1] != word2[j-1])
                dp[i][j] = min(insert, remove, change)
        
        return dp[n][m]