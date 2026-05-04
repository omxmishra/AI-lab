def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])

    open_list = [start]
    closed_list = []

    g = {start: 0}
    parent = {start: None}

    while len(open_list) > 0:

        current = open_list[0]
        for node in open_list:
            if g[node] + heuristic(node, goal) < g[current] + heuristic(current, goal):
                current = node

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path

        open_list.remove(current)
        closed_list.append(current)

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr = current[0] + dr
            nc = current[1] + dc
            neighbor = (nr, nc)

            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                continue

            if grid[nr][nc] == 1:
                continue

            if neighbor in closed_list:
                continue

            new_g = g[current] + 1

            if neighbor not in open_list:
                open_list.append(neighbor)
            elif new_g >= g.get(neighbor, 999999):
                continue

            g[neighbor] = new_g
            parent[neighbor] = current

    return None


def print_grid(grid, path, start, goal):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if (r, c) == start:
                print(" S ", end="")
            elif (r, c) == goal:
                print(" G ", end="")
            elif grid[r][c] == 1:
                print(" # ", end="")
            elif path and (r, c) in path:
                print(" * ", end="")
            else:
                print(" . ", end="")
        print()


rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

print("Enter grid row by row (0=open, 1=wall):")
grid = []
for i in range(rows):
    row = list(map(int, input().split()))
    grid.append(row)

sr, sc = map(int, input("Enter start (row col): ").split())
gr, gc = map(int, input("Enter goal  (row col): ").split())

start = (sr, sc)
goal = (gr, gc)

if grid[sr][sc] == 1 or grid[gr][gc] == 1:
    print("Invalid start or goal")
else:
    path = astar(grid, start, goal)

    if path is None:
        print("No path found")
    else:
        print("Path:", path)
        print_grid(grid, path, start, goal)