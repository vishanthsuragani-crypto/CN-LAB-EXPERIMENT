# Dijkstra's Algorithm for Link State Routing

def dijkstra(graph, source):
    n = len(graph)
    distance = [float('inf')] * n
    previous = [None] * n
    visited = [False] * n

    distance[source] = 0

    for _ in range(n):
        current = -1

        # Select the unvisited node with minimum distance
        for node in range(n):
            if not visited[node]:
                if current == -1 or distance[node] < distance[current]:
                    current = node

        # Stop if remaining nodes are unreachable
        if current == -1 or distance[current] == float('inf'):
            break

        visited[current] = True

        # Update distances of neighboring nodes
        for neighbor in range(n):
            weight = graph[current][neighbor]

            if weight > 0 and not visited[neighbor]:
                new_distance = distance[current] + weight

                if new_distance < distance[neighbor]:
                    distance[neighbor] = new_distance
                    previous[neighbor] = current

    return distance, previous


def get_path(previous, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path


# Network topology represented by an adjacency matrix.
# 0 means there is no direct link between two different nodes.
graph = [
    [0, 4, 0, 0, 0, 0, 0],
    [4, 0, 8, 0, 0, 0, 0],
    [0, 8, 0, 7, 0, 4, 0],
    [0, 0, 7, 0, 9, 14, 0],
    [0, 0, 0, 9, 0, 10, 0],
    [0, 0, 4, 14, 10, 0, 2],
    [0, 0, 0, 0, 0, 2, 0]
]

nodes = ["A", "B", "C", "D", "E", "F", "G"]

print("LINK STATE ROUTING - DIJKSTRA'S ALGORITHM")
print("Network Nodes:", " ".join(nodes))

source_name = input("Enter source node (A-G): ").strip().upper()

if source_name not in nodes:
    print("Invalid source node. Please enter a node from A to G.")
else:
    source = nodes.index(source_name)
    distance, previous = dijkstra(graph, source)

    print("\nShortest paths from router", source_name)
    print("----------------------------------------")
    print("Destination\tCost\tShortest Path")

    for destination in range(len(nodes)):
        if distance[destination] == float('inf'):
            print(nodes[destination], "\t\tINF\tNo path")
        else:
            path = get_path(previous, destination)
            path_names = [nodes[node] for node in path]
            print(nodes[destination], "\t\t", distance[destination],
                  "\t", " -> ".join(path_names))