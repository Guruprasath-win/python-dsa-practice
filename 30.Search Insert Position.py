n = int(input())
arr = list(map(int, input().split()))
k = int(input())

left = 0
right = n - 1
answer = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == k:
        answer = mid
        break
    elif arr[mid] > k:
        right = mid - 1
    else:
        left = mid + 1

if answer == -1:
    answer = left

print(answer)