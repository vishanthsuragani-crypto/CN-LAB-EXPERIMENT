# Experiment 6: Simulation of Link State and Distance Vector Routing Protocols

## Files
- `dijkstra_link_state.py` — Link State Routing using Dijkstra's Shortest Path Algorithm
- `bellman_ford_distance_vector.py` — Distance Vector Routing using the Bellman-Ford Algorithm
- `dijkstra_output.png` — Output for Dijkstra's Algorithm (Source node: `A`)
- `bellman_ford_output.png` — Output for Bellman-Ford Algorithm (Source node: `A`)

## Outputs (Source Node: `A`)

### 1. Dijkstra's Algorithm (Link State Routing)

```text
LINK STATE ROUTING - DIJKSTRA'S ALGORITHM
Network Nodes: A B C D E F G
Enter source node (A-G): A

Shortest paths from router A
----------------------------------------
Destination	Cost	Shortest Path
A 		 0 	 A
B 		 4 	 A -> B
C 		 12 	 A -> B -> C
D 		 19 	 A -> B -> C -> D
E 		 26 	 A -> B -> C -> F -> E
F 		 16 	 A -> B -> C -> F
G 		 18 	 A -> B -> C -> F -> G
```

![Dijkstra Output](dijkstra_output.png)

### 2. Bellman-Ford Algorithm (Distance Vector Routing)

```text
DISTANCE VECTOR ROUTING - BELLMAN-FORD ALGORITHM
Network Nodes: A B C D E F G
Enter source node (A-G): A

Distance Vector Routing Table for Router A
-----------------------------------------------
Destination	Cost	Shortest Path
A 		 0 	 A
B 		 4 	 A -> B
C 		 5 	 A -> C
D 		 8 	 A -> C -> D
E 		 10 	 A -> C -> D -> E
F 		 11 	 A -> C -> D -> E -> F
G 		 13 	 A -> C -> D -> E -> F -> G
```

![Bellman-Ford Output](bellman_ford_output.png)
