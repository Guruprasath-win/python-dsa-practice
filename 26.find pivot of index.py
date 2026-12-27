
n = int(input())
arr = list(map(int, input().split()))

total = 0
left = 0
answer = -1

for i in arr:
    total+=i
for i in range(n):
    right = total - left - arr[i]
    if left == right:
        answer = i
        break
    left += arr[i]
print(answer)        