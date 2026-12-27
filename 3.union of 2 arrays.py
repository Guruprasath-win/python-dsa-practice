
n = int(input())
arr1 = list(map(int, input().split()))

m = int(input())
arr2 = list(map(int, input().split()))

a=set(arr1)
b=set(arr2)
c=a|b
print(*sorted(c))