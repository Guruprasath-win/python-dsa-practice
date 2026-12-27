rows, cols = map(int, input().split())

grid = []
for i in range(rows):
    grid.append(list(map(int, input().split())))

sr, sc = map(int, input().split())
color = int(input())

original = grid[sr][sc]

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

if original != color:
    stack = [(sr, sc)]
    grid[sr][sc] = color

    while stack:
        r, c = stack.pop()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == original:
                    grid[nr][nc] = color
                    stack.append((nr, nc))

for i in grid:
    print(*i)