import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()

red_line = ["Академмістечко", "Святошин" , "Берестейська" , "Шулявська" , "Вокзальна" , "Університет" , "Театральна"]
blue_line = ["Героїв Дніпра" , "Оболонь" , "Почайна" , "Контрактова площа" , "Поштова площа" , "Майдан Незалежності" , "Площа Українських Героїв"]
green_line = ["Сирець" , "Дорогожичі" , "Лук'янівська" , "Золоті ворота" , "Палац спорту" , 'Кловська']

def creating_edges(line):
    for i in range(len(line)-1):
        G.add_edge(line[i], line[i+1])

creating_edges(red_line)
creating_edges(blue_line)
creating_edges(green_line)

G.add_edge("Театральна" , "Золоті ворота")
G.add_edge("Університет" , "Майдан Незалежності")
G.add_edge("Палац спорту" , "Площа Українських Героїв")

print("Вершин:", G.number_of_nodes())
print("Ребер:", G.number_of_edges())
for station, deg in G.degree():
    print(station, deg)

nx.draw(G, with_labels=True, node_size=1500, font_size=9)
plt.show()
