import heapq

class grafo:

    def __init__(self, V, arestas):
        self.V = V         # Cria um dicionário de adjacencias
        self.adj = {v: {} for v in range(V)}
        for u, v, w in arestas:                          # Adiciona cada aresta (u, v, w) ao grafo 
            self.adj[u][v] = w
            self.adj[v][u] = w

    def vizinhos(self, v):
        return self.adj[v].items()       # retorna os itens do dicionario com os vertices vizinho e pesos
              


def dijkstra(grafo, origem):
    
    # Inicializa todas as distâncias como infinito
    dist = {v: float('inf') for v in grafo.adj}
    dist[origem] = 0  # A distância até a origem é zero
    heap = [(0, origem)]  # Fila de prioridade (min-heap) com (distância, vértice)

    while heap:
        d, u = heapq.heappop(heap)  # pega o vertice mais proximo   
        if d > dist[u]:
            continue  #já achamos um caminho melhor, ignora

        # Para cada vizinho do vértice u
        for v, w in grafo.adj[u].items():
            # se achou um caminho mais curto, atualiza
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))  # adiciona o vizinho na fila

    return dist  

def caminho_minimo(grafo, origem, destino):
    """
    Retorna o caminho mais curto (menor custo) de origem até destino como uma lista de vértices.
    Se não houver caminho, retorna apenas [destino].
    """
    # Inicializa o dicionário de distâncias: começa com infinito para todos
    dist = {v: float('inf') for v in grafo.adj}
    # Inicializa o dicionário de predecessores: serve para reconstruir o caminho depois
    prev = {v: None for v in grafo.adj}
    dist[origem] = 0  # A distância até a origem é zero
    heap = [(0, origem)]  # Fila de prioridade: começa só com a origem

    # Enquanto houver vértices para processar na fila
    while heap:
        d, u = heapq.heappop(heap)  # Pega o vértice mais próximo (menor custo)
        if d > dist[u]:
            continue  # Se já achamos um caminho melhor para u, ignora

        # Para cada vizinho v de u
        for v, w in grafo.adj[u].items():
            # Se o caminho passando por u até v é melhor, atualiza
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                prev[v] = u  # Marca que para chegar em v, veio de u
                heapq.heappush(heap, (dist[v], v))  # Adiciona v na fila

    # Agora, reconstruímos o caminho do destino até a origem usando prev
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = prev[atual]  # Anda para trás no caminho
    caminho.reverse()  # O caminho foi construído de trás pra frente, então inverte

    return caminho
