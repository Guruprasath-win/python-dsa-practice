
rows, cols = map(int, input().split())

grid = []

for i in range(rows):
    grid.append(list(map(int, input().split())))

dp = []

for i in range(rows):
    dp.append([0]*cols)
dp[0][0]=grid[0][0]

for i in range(1,rows):
    dp[i][0]=grid[i][0]+dp[i-1][0]
for j in range(1,cols):
    dp[0][j]=grid[0][j]+dp[0][j-1]

for i in range(1, rows):
    for j in range(1, cols):
        dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

print(dp[rows-1][cols-1])    
