
n = int(input())
arr = list(map(int, input().split()))

d = {}

for i in arr:
    if i in d:
        d[i]+=1
    else:
        d[i]=1   
a=0   
b=None      
for i in d :
    if d[i]>a:
        a=d[i]
        b=i
print(b)                

