
n = int(input())
arr = list(map(int, input().split()))

farthest = 0
possible = False

for i in  range(n):

    if i > farthest:
        break
    farthest = max(farthest, i + arr[i])
    if farthest >= n-1:
        possible = True
        break
print(possible)