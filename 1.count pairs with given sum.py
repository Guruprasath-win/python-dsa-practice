
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

d = {}
count = 0

for i in range(n):
    a=k-arr[i]
    if a in d:
        count+=d[a]
    if arr[i] in d:
        d[arr[i]]+=1
    else:
        d[arr[i]]=1
print(count)            
