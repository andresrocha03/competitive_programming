#Problem: given three strings s1, s2, and s3, find whether s3 is formed by an interleaving of s1 and s2.
#Solution: Use dp to store if at state (i,j) we can form a string matching s3 up to the i+j-1 index.

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)

        if m + n != len(s3):
            return False
            
        dp = {(0, 0): True}

        for i in range(m + 1):
            for j in range(n + 1):
                if i == 0 and j == 0:
                    continue

                dp[i, j] = (
                    (i > 0 and dp[i-1, j] and s1[i-1] == s3[i+j-1])
                    or
                    (j > 0 and dp[i, j-1] and s2[j-1] == s3[i+j-1])
                )

        return dp[m, n]