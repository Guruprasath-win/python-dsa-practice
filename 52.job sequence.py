
n = int(input())
deadline = list(map(int, input().split()))
profit = list(map(int, input().split()))

jobs = []

for i in range(n):
    jobs.append((profit[i],deadline[i]))
jobs.sort(reverse=True)
max_deadline = min(n, max(deadline))
slots = [False] * (max_deadline + 1)

count = 0
total = 0
for p,d in jobs:
    for t in range(min(d, max_deadline), 0, -1):
        if slots[t] == False:
            slots[t] = True
            count += 1
            total += p
            break

print(count,total)