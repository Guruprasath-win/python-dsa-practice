
n = int(input())
arr1 = list(map(int, input().split()))

m = int(input())
arr2 = list(map(int, input().split()))

a=set(arr1)
b=set(arr2)
s=a&b
if len(s)==0:
    print(-1)
else:
    print(*sorted(s))


