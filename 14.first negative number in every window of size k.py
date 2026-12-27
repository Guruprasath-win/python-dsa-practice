
n = int(input())
arr = list(map(int, input().split()))
k = int(input())
for i in range(n-k+1):
    a=0
    for j in range(i,i+k):
        if arr[j]<0:
            a=arr[j]
            break
    print(a)