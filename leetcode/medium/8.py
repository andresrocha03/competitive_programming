class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = (2**30) + (2**30- 1) 
        INT_MIN = -INT_MAX - 1

        i = 0
        s = s.strip()
        n = len(s)

        sign = 1
        if i < n and s[i] in "+-":
            if s[i] == '-':
                sign = -1
            i += 1

        num = 0
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')

            # Check overflow BEFORE doing num * 10 + digit
            if num > INT_MAX // 10:
                return INT_MAX if sign == 1 else INT_MIN

            if num == INT_MAX // 10:
                if sign == 1 and digit > (INT_MAX%10):
                    return INT_MAX

                if sign == -1 and digit > (INT_MAX%10 + 1):
                    return INT_MIN

            num = num * 10 + digit
            i += 1

        return sign * num