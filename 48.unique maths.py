
rows, cols = map(int, input().split())

dp = []

for i in range(rows):
    dp.append([0]*cols)
for i in range(rows):
    dp[i][0]=1
for j in range(cols):
    dp[0][j]=1
for i in range(1,rows):
        for j in range(1,cols):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]

print(dp[rows-1][cols-1])
