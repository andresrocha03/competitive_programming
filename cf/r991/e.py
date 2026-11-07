
def solve(a: str, b: str, c:str)->int:
    n = len(a)
    m = len(b)
    dp = [[0]*(m+1) for _ in range(n+1)]

    # i havent taken any characters
    dp[0][0] = 0

    for i in range(n+1):
        for j in range(m+1):

            if j==0 and i==0:
                continue

            cost_a = float('inf')
            cost_b = float('inf')

            if i >0:
                cost_a = dp[i-1][j]+ (a[i-1]!=c[i+j-1])
            if j>0:
                cost_b = dp[i][j-1]+ (b[j-1]!=c[i+j-1])
            dp[i][j] = min(cost_a, cost_b)

    return dp[n][m]



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):     
        a = input()
        b = input()
        c = input()
        print(solve(a, b, c))