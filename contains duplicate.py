
n = int(input())
arr = list(map(int, input().split()))

s = set(arr)


if len(arr)==len(s):
    print(False)
else:
    print(True)