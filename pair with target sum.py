
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

s = set()
b=False
for i in range(n):
    a=k-arr[i]
    if a in s:
        b=True
        break
    s.add(arr[i])   
print(b)    
