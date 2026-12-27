rows, cols = map(int, input().split())

grid = []
for i in range(rows):
    grid.append(list(map(int, input().split())))

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

queue = []
head = 0
answer = -1

if grid[0][0] == 0:
    queue = [(0, 0, 0)]
    grid[0][0] = 1

    while head < len(queue):
        r, c, dist = queue[head]
        head += 1

        if r == rows - 1 and c == cols - 1:
            answer = dist
            break

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == 0:
                    queue.append((nr, nc, dist + 1))
                    grid[nr][nc] = 1

print(answer)