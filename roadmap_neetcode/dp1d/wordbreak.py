#Problem: Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.
#Solution: use backtracking optimized with memoization

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        
        def dfs(i: int)->bool:
            if i == len(s):
                return True
            if i in memo:
                return memo[i]

            for word in wordDict:
                if s.startswith(word, i):
                    if dfs(i+len(word)):
                        memo[i] = True
                        return True
         
            memo[i] = False
            return False
        
        return dfs(0)
