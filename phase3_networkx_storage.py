import json
import networkx as nx
import matplotlib.pyplot as plt

def main():
    # 1. Load extracted data from Phase 2
    with open("knowledge_graph_data.json", "r", encoding="utf-8") as f:
        kg_list = json.load(f)

    # 2. Initialize Directed Graph
    G = nx.DiGraph()

    # 3. Ingest Entities and Relationships
    for chunk in kg_list:
        for node in chunk.get("nodes", []):
            G.add_node(node["id"], type=node["type"], **node.get("properties", {}))
        for rel in chunk.get("relationships", []):
            G.add_edge(rel["source"], rel["target"], type=rel["type"])

    print("==============================================")
    print("SUCCESS: NetworkX Local Storage Populated!")
    print(f"Total Scheme Nodes: {G.number_of_nodes()}")
    print(f"Total Mapped Relationships: {G.number_of_edges()}")
    print("==============================================")

    # 4. Draw a quick local layout map
    plt.figure(figsize=(12, 10))
    pos = nx.spring_layout(G, k=0.3, seed=42)
    
    # Draw nodes based on their connectivity
    nx.draw(
        G, pos, 
        with_labels=True, 
        node_color='lightgreen', 
        edge_color='gray', 
        node_size=1200, 
        font_size=7,
        arrowsize=10
    )
    plt.title("TN Agricultural Schemes - NetworkX Ontological Graph")
    
    print("Displaying graph visualization window...")
    plt.show()

if __name__ == "__main__":
    main()