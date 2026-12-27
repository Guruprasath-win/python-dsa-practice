
n = int(input())
arr = list(map(int, input().split()))
k = int(input())
t = int(input())

window = 0
count = 0

for i in range(k):
    window+=arr[i]
if window/k>=t:
    count+=1
for i in range(k,n):
    window=window-arr[i-k]+arr[i]  
    if window/k>=t:
        count+=1
print(count)     



