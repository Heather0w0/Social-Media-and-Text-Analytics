import networkx as nx
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#adj list
adj_list = {
    "Aryan": ["Mishika", "Mona"],
    "Heather": ["Aryan", "Mona", "Mishika"],
    "Mishika": ["Aryan", "Heather", "Mona"],
    "Mona": ["Heather", "Aryan"],
    "Bob": ["Heather", "Aryan"],
    "Carol": ["Bob", "Mona"],
    "Dick": ["Carol", "Heather", "Bob"],
    "Ann": ["Dick", "Carol", "Heather", "Mishika"],
}


nodes = sorted(adj_list.keys())
index = {name: i for i, name in enumerate(nodes)}

adj_matrix = np.zeros((len(nodes), len(nodes)), dtype=int)
for src, targets in adj_list.items():
    for tgt in targets:
        adj_matrix[index[src]][index[tgt]] = 1

print("=== Adjacency Matrix ===")
adj_df = pd.DataFrame(adj_matrix, index=nodes, columns=nodes)
print(adj_df)

edge_list = [(src, tgt) for src, targets in adj_list.items() for tgt in targets]
print("\n=== Edge List ===")
for edge in edge_list:
    print(edge)

G = nx.DiGraph(edge_list)
plt.figure(figsize=(6, 6))
nx.draw(G, with_labels=True, node_color="skyblue", edge_color="gray", node_size=800, font_size=10, arrows=True)
plt.title("MGP4b: Group Know Network")
plt.show()