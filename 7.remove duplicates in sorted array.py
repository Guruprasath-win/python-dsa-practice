n = int(input())
arr = list(map(int, input().split()))

left = 0

for i in range(1, n):
    if arr[i] != arr[left]:
        left += 1
        arr[left] = arr[i]

print(left + 1)

for i in range(left + 1):
    print(arr[i], end=" ")