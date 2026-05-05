from collections import deque
import heapq

# Graph
graph = {
    'A': ['C', 'B', 'D'],
    'B': ['A', 'C', 'E', 'G'],
    'C': ['A', 'B', 'D'],
    'D': ['C', 'A'],
    'E': ['G', 'F', 'B'],
    'F': ['G', 'E'],
    'G': ['F', 'B']
}

# ---------- TASK 1: DFS ----------
def dfs(start):
    visited = set()
    result = []

    def visit(node, level=0):
        visited.add(node)
        result.append(node)
        print("  " * level + f"[DFS] visiting: {node}")

        for nei in graph[node]:
            if nei not in visited:
                visit(nei, level + 1)
            else:
                print("  " * level + f"skip {nei}")

    print("\n--- DFS START ---")
    visit(start)
    print("DFS Order:", " → ".join(result))
    return result


# ---------- TASK 2: BFS ----------
def bfs(start):
    visited = set([start])
    queue = deque([start])
    result = []

    print("\n--- BFS START ---")

    while queue:
        current = queue.popleft()
        result.append(current)
        print(f"[BFS] visiting: {current}")

        for nei in graph[current]:
            if nei not in visited:
                visited.add(nei)
                queue.append(nei)
                print(f"  add {nei} to queue")

    print("BFS Order:", " → ".join(result))
    return result


# ---------- TASK 3: Compare ----------
def check(dfs_res, bfs_res):
    print("\n--- CHECK RESULTS ---")
    print("DFS:", dfs_res)
    print("BFS:", bfs_res)

    expected_dfs = ['A','C','B','E','G','F','D']
    expected_bfs = ['A','C','B','D','E','G','F']

    print("DFS correct?", dfs_res == expected_dfs)
    print("BFS correct?", bfs_res == expected_bfs)


# ---------- TASK 4: Dijkstra ----------
def shortest_path(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    parent = {node: None for node in graph}

    pq = [(0, start)]

    print("\n--- DIJKSTRA START ---")

    while pq:
        dist, node = heapq.heappop(pq)

        if node == end:
            break

        for neighbor, weight in graph[node]:
            new_dist = dist + weight

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor))
                print(f"update {neighbor} → {new_dist}")

    # build path
    path = []
    cur = end
    while cur:
        path.append(cur)
        cur = parent[cur]

    path.reverse()

    print("Shortest path:", " → ".join(path))
    print("Distance:", distances[end])
    return path


# Weighted graph
roads = {
    'Edinburgh': [('Stirling', 50), ('Dundee', 100), ('Glasgow', 70)],
    'Stirling':  [('Edinburgh', 50), ('Perth', 40), ('Glasgow', 50)],
    'Glasgow':   [('Stirling', 50), ('Edinburgh', 70)],
    'Perth':     [('Stirling', 40), ('Dundee', 60)],
    'Dundee':    [('Perth', 60), ('Edinburgh', 100)]
}


# RUN ALL
dfs_res = dfs('A')
bfs_res = bfs('A')
check(dfs_res, bfs_res)
shortest_path(roads, 'Edinburgh', 'Dundee')