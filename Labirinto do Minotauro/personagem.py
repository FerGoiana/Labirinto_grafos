import random
from grafo import dijkstra, caminho_minimo

class Prisioneiro:
    def __init__(self, posicao_inicial, saida, grafo):
        self.posicao = posicao_inicial  # Vértice onde o prisioneiro começa
        self.saida = saida              # Vértice de saída do labirinto
        self.memoria = [posicao_inicial] # Guarda o caminho percorrido
        self.grafo = grafo              # Referência ao grafo do labirinto
        self.arestas_visitadas = []     # Lista de arestas já usadas
        self.vertices_explorados = set() # Vértices totalmente explorados

    def mover(self):
        vizinhos_possiveis = []
        # Para cada vizinho do vértice atual
        for viz, peso in self.grafo.vizinhos(self.posicao):
            aresta = tuple(sorted((self.posicao, viz)))
            # Só considera vizinhos ainda não explorados e arestas não visitadas
            if aresta not in self.arestas_visitadas and viz not in self.vertices_explorados:
                vizinhos_possiveis.append(viz)

        if vizinhos_possiveis:
            # Escolhe aleatoriamente um vizinho possível para avançar
            proximo = random.choice(vizinhos_possiveis)
            self.arestas_visitadas.append(tuple(sorted((self.posicao, proximo))))
            self.memoria.append(proximo)
            self.posicao = proximo
            return

        # Se não há vizinhos novos, marca o vértice como explorado
        self.vertices_explorados.add(self.posicao)

        # Se possível, volta para o vértice anterior (backtracking)
        if len(self.memoria) > 1:
            anterior = self.memoria[-2]
            self.posicao = anterior
            self.memoria.pop()

class Minotauro:
    def __init__(self, posicao_inicial, percepcao, grafo):
        self.posicao = posicao_inicial  # Vértice onde o minotauro começa
        self.percepcao = percepcao      # Alcance máximo para detectar o prisioneiro (em custo de caminho)
        self.grafo = grafo              # Referência ao grafo do labirinto
        self.movimento_tipo = ""        # Guarda o tipo de movimento da rodada
        self.caminho_rodada = []        # Guarda o caminho percorrido na rodada

    def distancia_ate(self, alvo):
        # Calcula o menor custo do minotauro até o alvo usando Dijkstra
        return dijkstra(self.grafo, self.posicao)[alvo]

    def mover(self, pos_prisioneiro):
        # Se o prisioneiro está dentro do alcance de percepção
        if self.distancia_ate(pos_prisioneiro) <= self.percepcao:
            caminho = caminho_minimo(self.grafo, self.posicao, pos_prisioneiro)
            self.movimento_tipo = "PERSEGUINDO"
            self.caminho_rodada = caminho[:min(3, len(caminho))]
            # Avança até dois vértices no caminho mais curto
            if len(caminho) > 1:
                self.posicao = caminho[min(2, len(caminho) - 1)]
            else:
                self.posicao = caminho[0]
        else:
            # Se não percebe o prisioneiro, patrulha indo para o primeiro vizinho
            vizinhos = list(self.grafo.vizinhos(self.posicao))
            self.movimento_tipo = "PATRULHANDO"
            self.caminho_rodada = [self.posicao, vizinhos[0][0]] if vizinhos else [self.posicao]
            if vizinhos:
                self.posicao = vizinhos[0][0]