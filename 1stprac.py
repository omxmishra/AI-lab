
graph = {}

def add_edge(u, v):
    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []
    graph[u].append(v)
    graph[v].append(u)


def dfs(node, visited):
    visited.append(node)
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)


def bfs(start):
    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    while len(queue) > 0:
        node = queue[0]
        queue = queue[1:]

        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)


def dfs_full():
    visited = []
    for node in graph:
        if node not in visited:
            dfs(node, visited)

edges = int(input("Enter number of edges: "))

for i in range(edges):
    u, v = input("Enter edge (u v): ").split()
    add_edge(u, v)

print("\nAdjacency List:")
for node in graph:
    print(node, "->", graph[node])

start = input("\nEnter starting node: ")

if start not in graph:
    print("Error: Starting node not present in graph.")
else:
    print("\nDFS Traversal (from start node):")
    dfs(start, [])

    print("\nBFS Traversal (from start node):")
    bfs(start)

print("\n\nDFS Traversal (Full Graph):")
dfs_full()