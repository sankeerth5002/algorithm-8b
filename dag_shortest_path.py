from collections import defaultdict

# ---------- GRAPH CONSTRUCTION ----------
graph = defaultdict(list)

graph['A'].append(('B', 9))
graph['A'].append(('C', 4))
graph['B'].append(('C', 10))
graph['B'].append(('D', 2))
graph['B'].append(('E', 3))
graph['C'].append(('D', 2))
graph['C'].append(('E', 11))
graph['E'].append(('D', 2))

vertices = ['A', 'B', 'C', 'D', 'E']


# ---------- TOPOLOGICAL SORT ----------
def topological_sort():
    visited = set()
    stack = []

    def dfs(v):
        visited.add(v)
        for neighbor, _ in sorted(graph[v]):  # alphabetical order
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(v)

    for vertex in sorted(vertices):
        if vertex not in visited:
            dfs(vertex)

    return stack[::-1]


# ---------- DAG SHORTEST PATH ----------
def dag_shortest_path(source):
    topo_order = topological_sort()
    dist = {v: float('inf') for v in vertices}
    dist[source] = 0

    for u in topo_order:
        if dist[u] != float('inf'):
            for v, weight in graph[u]:
                if dist[v] > dist[u] + weight:
                    dist[v] = dist[u] + weight

    return dist


# ---------- MAIN ----------
def main():
    source = 'A'
    distances = dag_shortest_path(source)

    output_lines = []
    output_lines.append("Vertex\tShortest Distance from A")
    output_lines.append("-----------------------------------")

    for vertex in sorted(distances):
        output_lines.append(f"{vertex}\t{distances[vertex]}")

    # Print results
    for line in output_lines:
        print(line)

    # Save to file
    with open("dag_shortest_path.txt", "w") as f:
        for line in output_lines:
            f.write(line + "\n")

    print("\nResults saved to dag_shortest_path.txt")


if __name__ == "__main__":
    main()