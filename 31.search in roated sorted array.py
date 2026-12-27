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

    if arr[left] <= arr[mid]:
        if arr[left] <= k < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if arr[mid] < k <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

print(answer)