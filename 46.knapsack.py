n = int(input())
weights = list(map(int, input().split()))
values = list(map(int, input().split()))
capacity = int(input())

dp = []

for i in range(n+1):
    dp.append([0] * (capacity+1))

for i in range(1, n+1):
    for w in range(1, capacity+1):

        weight = weights[i-1]
        value = values[i-1]

        if weight <= w:
            take = value + dp[i-1][w-weight]
            skip = dp[i-1][w]

            dp[i][w] = max(take, skip)
        else:
            dp[i][w] = dp[i-1][w]

print(dp[n][capacity])