
rows, cols = map(int, input().split())

grid = []
for i in range(rows):
    grid.append(list(map(int, input().split())))

maximum = 0
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

for i in range(rows):
    for j in range(cols):
        if grid[i][j]==1:
            area=0
            stack=[(i,j)]
            grid[i][j]=0
            while stack:
                r,c=stack.pop()
                area+=1
                for dr , dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if 0<=nr<rows and 0<=nc<cols:
                        if grid[nr][nc]==1:
                            stack.append((nr,nc))
                            grid[nr][nc]=0
            if area>maximum:
                maximum=area            

print(maximum)
