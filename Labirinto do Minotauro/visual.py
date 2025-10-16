import matplotlib.pyplot as plt
import networkx as nx

def desenhar_labirinto(V, arestas, pos_prisioneiro, pos_minotauro, saida,
                                  arestas_visitadas, vertices_explorados):
    plt.clf()
    G = nx.Graph()
    for u, v, w in arestas:
        G.add_edge(u, v, weight=w)
    pos = nx.spring_layout(G, seed=42)

    todos_vertices = set(range(V))
    excluidos = {pos_prisioneiro, pos_minotauro, saida} if pos_minotauro != -1 else {pos_prisioneiro, saida}
    cinza = list(todos_vertices - vertices_explorados - excluidos)
    preto = list(vertices_explorados)

    nx.draw_networkx_nodes(G, pos, nodelist=cinza, node_color='lightgrey')
    nx.draw_networkx_nodes(G, pos, nodelist=preto, node_color='black')

    nx.draw_networkx_edges(G, pos, edgelist=G.edges(), edge_color='lightgray', width=1)
    if arestas_visitadas:
        nx.draw_networkx_edges(G, pos, edgelist=arestas_visitadas, edge_color='orange', width=4)

    
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='darkgreen')

    nx.draw_networkx_nodes(G, pos, nodelist=[pos_prisioneiro], node_color='blue', label='Prisioneiro')
    if pos_minotauro != -1:
        nx.draw_networkx_nodes(G, pos, nodelist=[pos_minotauro], node_color='red', label='Minotauro')
    nx.draw_networkx_nodes(G, pos, nodelist=[saida], node_color='green', label='Saída')

    nx.draw_networkx_labels(G, pos)
    plt.title(f"Prisioneiro: {pos_prisioneiro}" +
              (f" | Minotauro: {pos_minotauro}" if pos_minotauro != -1 else ""))
    plt.pause(0.8)
