
n = int(input())
arr = list(map(int, input().split()))

total = 0
maximum = 0
d = {0: -1}
k=0
for i in range(n):
    total+=arr[i]
    a=total-k
    if a in d:
        length=i-d[a]
        if length>maximum:
            maximum=length
    if a not in d:
        d[total]=i    
print(maximum)            
# Write your logic here
