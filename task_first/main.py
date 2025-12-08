import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

G = nx.Graph()

red_line = ["Академмістечко", "Святошин" , "Берестейська" , "Шулявська" , "Вокзальна" , "Університет" , "Театральна"]
blue_line = ["Героїв Дніпра" , "Оболонь" , "Почайна" , "Контрактова площа" , "Поштова площа" , "Майдан Незалежності" , "Площа Українських Героїв"]
green_line = ["Сирець" , "Дорогожичі" , "Лук'янівська" , "Золоті ворота" , "Палац спорту" , 'Кловська']
red_weights = [3, 4, 3, 2, 3, 2]
blue_weights = [4, 3, 2, 3, 2, 3]
green_weights = [3, 4, 2, 3, 3]
transfer_weight = 1 

def creating_edges(line, weights):
    for i in range(len(line)-1):
        G.add_edge(line[i], line[i+1], weight=weights[i])

creating_edges(red_line, red_weights)
creating_edges(blue_line, blue_weights)
creating_edges(green_line, green_weights)


transfers = [("Театральна", "Золоті ворота"),
            ("Університет", "Майдан Незалежності"),
            ("Палац спорту", "Площа Українських Героїв")]

for a, b in transfers:
    G.add_edge(a, b, weight=transfer_weight)


pos = nx.spring_layout(G, seed=7) 
nx.draw(G, pos, with_labels=True, node_size=1500, font_size=9)
plt.show()

def dfs_path(graph, start, goal, visited=None, path = None):
    if visited is None:
        visited = set()
    if path is None:
        path = []

    visited.add(start)
    path.append(start)

    if start == goal:
        return path   
    for neighbor in graph[start]:
        if neighbor not in visited:
            result = dfs_path(graph, neighbor, goal, visited, path)
            if result:  
                return result
    path.pop()
    return None


def bfs_path(graph, start, goal):   
    queue = deque([[start]])  
    visited = set()  
    while queue:  
        path = queue.popleft()  
        vertex = path[-1]

        if vertex in visited:  
            continue  
        visited.add(vertex)  
        if vertex == goal:  
            return path  
        for neighbor in graph[vertex]:  
            new_path = list(path) 
            new_path.append(neighbor)  
            queue.append(new_path)  
    return None  


def dijkstra_path(graph, start, goal):
    distance = {node: float('inf') for node in graph.nodes()}
    distance[start] = 0
    parent = {start: None}
    unvisited = set(graph.nodes())

    while unvisited:
        current = min(unvisited, key=lambda v: distance[v])
        if distance[current] == float('inf'):
            break  
        unvisited.remove(current)

        if current == goal:
            break

        for neighbor in graph[current]:
            if neighbor in unvisited:
                weight = graph[current][neighbor]["weight"]
                alt = distance[current] + weight
                if alt < distance[neighbor]:
                    distance[neighbor] = alt
                    parent[neighbor] = current
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()

    if path[0] != start:
        return None
    
    return path

d = dfs_path(G, "Сирець", "Шулявська")
print(d)

b = bfs_path(G, "Сирець", "Шулявська")
print(b)

d = dijkstra_path(G, "Сирець", "Шулявська")
print(d)

print("Вершин:", G.number_of_nodes())
print("Ребер:", G.number_of_edges())
for station, deg in G.degree():
    print(station, deg)