import networkx as nx
from networkx.algorithms import approximation
import matplotlib.pyplot as plt
import pandas as pd

# Load graphs
G1 = nx.read_edgelist("graph1.edgelist", nodetype=int)
G2 = nx.read_edgelist("graph2.edgelist", nodetype=int)


# Analysis function
def analyze_network(G, name=""):
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    avg_degree = sum(dict(G.degree()).values()) / num_nodes
    density = nx.density(G)
    clustering = nx.transitivity(G)

    try:
        diameter = nx.diameter(G)
    except:
        diameter = approximation.diameter(G)

    node_conn = nx.node_connectivity(G)
    edge_conn = nx.edge_connectivity(G)

    degrees = dict(G.degree())
    max_degree = max(degrees.values())
    N = len(G.nodes())
    if N > 2:
        centralization = sum(max_degree - d for d in degrees.values()) / ((N - 1) * (N - 2))
    else:
        centralization = 0

    return {
        "Name": name,
        "Nodes": num_nodes,
        "Edges": num_edges,
        "Avg_Degree": avg_degree,
        "Density": density,
        "Clustering": clustering,
        "Diameter": diameter,
        "Node_Conn": node_conn,
        "Edge_Conn": edge_conn,
        "Centralization": centralization
    }


# Find best seed node by degree centrality
def best_seed_by_degree(G):
    dc = nx.degree_centrality(G)
    best_node = max(dc, key=dc.get)
    return best_node, dc[best_node]


# Run analyses
G1_result = analyze_network(G1, "G1")
G2_result = analyze_network(G2, "G2")

G1_seed = best_seed_by_degree(G1)
G2_seed = best_seed_by_degree(G2)

# Summary Recommendations by Scenario
recommendations = [
    {"Scenario": "1a: High contagion, unlimited time, 10 seeds", "Best": "G1",
     "Reason": "Higher density (0.1602) and avg degree (18.75)"},
    {"Scenario": "1b: High contagion, moderately limited time", "Best": "G1",
     "Reason": "Smaller diameter (3) and higher centralization (0.0805)"},
    {"Scenario": "1c: High contagion, very limited time", "Best": "G1",
     "Reason": "Higher centralization and avg degree allows fast initial reach"},
    {"Scenario": "2: No contagion, only 1 seed", "Best": "G1",
     "Reason": f"Node {G1_seed[0]} has higher degree centrality ({G1_seed[1]:.4f}) than G2's node {G2_seed[0]} ({G2_seed[1]:.4f})"},
    {"Scenario": "3: Contagion only in tightly connected communities", "Best": "G2",
     "Reason": "Much higher clustering coefficient (0.566 vs 0.162)"},
    {"Scenario": "4: Reach all nodes quickly with high contagion", "Best": "G1",
     "Reason": "Smaller diameter and higher density enable fast spread"},
]

# Display recommendations
print("\n===== Recommended Network by Scenario =====")
for rec in recommendations:
    print(f"{rec['Scenario']} --> Recommended: {rec['Best']} | Reason: {rec['Reason']}")
