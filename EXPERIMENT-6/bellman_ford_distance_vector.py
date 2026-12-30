# Bellman-Ford Algorithm for Distance Vector Routing

def bellman_ford(vertices, edges, source):
    distance = [float('inf')] * vertices
    previous = [None] * vertices

    distance[source] = 0

    # Relax all edges repeatedly
    for _ in range(vertices - 1):
        updated = False

        for u, v, weight in edges:
            if distance[u] != float('inf'):
                new_distance = distance[u] + weight

                if new_distance < distance[v]:
                    distance[v] = new_distance
                    previous[v] = u
                    updated = True

        if not updated:
            break

    # Check for a negative-weight cycle
    for u, v, weight in edges:
        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                return None, None, True

    return distance, previous, False


def get_path(previous, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path


# Routers are represented by numbers:
# 0 = A, 1 = B, 2 = C, 3 = D, 4 = E, 5 = F, 6 = G

nodes = ["A", "B", "C", "D", "E", "F", "G"]

# Each edge is represented as (source, destination, link cost).
# Both directions are included because the links are bidirectional.
edges = [
    (0, 1, 4), (1, 0, 4),
    (0, 2, 5), (2, 0, 5),
    (1, 2, 1), (2, 1, 1),
    (1, 3, 7), (3, 1, 7),
    (2, 3, 3), (3, 2, 3),
    (2, 4, 6), (4, 2, 6),
    (3, 4, 2), (4, 3, 2),
    (3, 5, 4), (5, 3, 4),
    (4, 5, 1), (5, 4, 1),
    (5, 6, 2), (6, 5, 2)
]

print("DISTANCE VECTOR ROUTING - BELLMAN-FORD ALGORITHM")
print("Network Nodes:", " ".join(nodes))

source_name = input("Enter source node (A-G): ").strip().upper()

if source_name not in nodes:
    print("Invalid source node. Please enter a node from A to G.")
else:
    source = nodes.index(source_name)
    distance, previous, negative_cycle = bellman_ford(
        len(nodes), edges, source
    )

    if negative_cycle:
        print("Network contains a reachable negative-weight cycle.")
    else:
        print("\nDistance Vector Routing Table for Router", source_name)
        print("-----------------------------------------------")
        print("Destination\tCost\tShortest Path")

        for destination in range(len(nodes)):
            if distance[destination] == float('inf'):
                print(nodes[destination], "\t\tINF\tNo path")
            else:
                path = get_path(previous, destination)
                path_names = [nodes[node] for node in path]
                print(nodes[destination], "\t\t", distance[destination],
                      "\t", " -> ".join(path_names))