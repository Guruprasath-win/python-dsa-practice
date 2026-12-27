
n = int(input())
start = list(map(int, input().split()))
end = list(map(int, input().split()))

activities = []

for i in range(n):
    activities.append((end[i],start[i]))
activities.sort()

count = 0
last_end = float('-inf')

for e,s in activities:
    if s>=last_end:
        count+=1
        last_end=e
print(count)
