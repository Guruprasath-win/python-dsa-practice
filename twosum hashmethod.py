n=int(input())
arr=list(map(int,input().split()))
k=int(input())

d={}

for i in range(n):
    a=k-arr[i]
    if a in d:      
        print(d[a],i)
        break
    d[arr[i]]=i