class Solution:
    def isPalindrome(self, x: int) -> bool:
        x_str = str(x)
        l = 0
        r = len(x_str) - 1
        res = True
        while l < r:
            if x_str[l] != x_str[r]:
                res = False
                break
            l += 1
            r -= 1
        return res