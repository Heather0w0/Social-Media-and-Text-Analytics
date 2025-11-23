import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

# === 1. Load the network ===
G = nx.read_edgelist("graph1.edgelist", nodetype=int)

# === 2. Compute centrality measures ===
centralities = {
    'degree': nx.degree_centrality(G),
    'closeness': nx.closeness_centrality(G),
    'betweenness': nx.betweenness_centrality(G),
    'eigenvector': nx.eigenvector_centrality(G),
}

# === 3. Define helper to get top 5
def get_top_k(dictionary, k=5):
    return sorted(dictionary.items(), key=lambda x: x[1], reverse=True)[:k]

# === 4. Scenario → Centrality mapping
scenario_to_centrality = {
    "Scenario 1: Fastest spread (highly contagious)": "closeness",
    "Scenario 2: Maximize direct reach (not contagious)": "degree",
    "Scenario 3: Reach influential users (contagious)": "eigenvector",
    "Scenario 4: Penetrate communities (contagious)": "betweenness",
    "Scenario 5: Counter false posts (not contagious)": "betweenness",
}

# === 5. Output results & collect for CSV
print("\n--- Top 5 Recommended Seed Nodes by Scenario (MGP5a) ---\n")
csv_rows = []

highlight_nodes = {}  # For visualization (node → color)

colors = {
    "Scenario 1": "red",
    "Scenario 2": "blue",
    "Scenario 3": "green",
    "Scenario 4": "orange",
    "Scenario 5": "purple"
}

for i, (scenario, cent_type) in enumerate(scenario_to_centrality.items(), 1):
    print(f"📌 {scenario}")
    print(f"→ Centrality Used: {cent_type.capitalize()} Centrality")

    top_nodes = get_top_k(centralities[cent_type])
    for rank, (node, score) in enumerate(top_nodes, 1):
        print(f"   {rank}. Node {node} - Score: {score:.4f}")
        csv_rows.append({
            "Scenario": scenario,
            "Centrality": cent_type,
            "Rank": rank,
            "Node": node,
            "Score": round(score, 4)
        })
        # Only assign color for top-1 (to avoid overlap)
        if rank == 1:
            highlight_nodes[int(node)] = list(colors.values())[i-1]
    print()

# === 6. Save to CSV
df = pd.DataFrame(csv_rows)
df.to_csv("mgp5a_top_nodes.csv", index=False)
print("✅ Results saved to 'mgp5a_top_nodes.csv'.")

# === 7. Visualize network, highlight top-1 nodes
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(12, 9))

# Draw all nodes first
nx.draw_networkx_nodes(G, pos, node_color='lightgray', node_size=200)
nx.draw_networkx_edges(G, pos, alpha=0.5)

# Highlight top-1 nodes from each scenario
for node, color in highlight_nodes.items():
    if node in G:
        nx.draw_networkx_nodes(G, pos, nodelist=[node], node_size=600, node_color=color, label=f"Node {node} ({color})")

# Draw labels
nx.draw_networkx_labels(G, pos, font_size=10)
plt.title("Top Scenario Seed Nodes Highlighted")
plt.legend(scatterpoints=1)
plt.axis('off')
plt.tight_layout()
plt.show()
