import random
import matplotlib.pyplot as plt
from grafo import grafo
from personagem import Prisioneiro, Minotauro
from visual import desenhar_labirinto


def ler_entrada(nome_arquivo):
    with open(nome_arquivo, 'r') as f:
        V = int(f.readline())           #  vértices
        E = int(f.readline())           #  arestas
        arestas = []
        for _ in range(E):
            u, v, w = map(int, f.readline().split()) 
            arestas.append((u, v, w))
        entrada = int(f.readline())     
        saida = int(f.readline())       
        pos_minotauro = int(f.readline()) 
        percepcao = int(f.readline())   
        tempo_max = int(f.readline())   
    return V, E, arestas, entrada, saida, pos_minotauro, percepcao, tempo_max


def simular(arquivo_entrada):
   
    V, E, arestas, entrada, saida, pos_minotauro, percepcao, tempo_max = ler_entrada(arquivo_entrada)
    gr = grafo(V, arestas)
    prisioneiro = Prisioneiro(entrada, saida, gr)
    minotauro = Minotauro(pos_minotauro, percepcao, gr)
    eventos = []  
    tempo = 0

    plt.ion()       
    plt.figure(figsize=(8, 6))  #matplot

    while tempo < tempo_max:
        prisioneiro.mover()  # Prisioneiro faz seu movimento
        desenhar_labirinto(V, arestas, prisioneiro.posicao, minotauro.posicao,
                                      saida, prisioneiro.arestas_visitadas, prisioneiro.vertices_explorados)

        eventos.append(f"Rodada {tempo + 1}:")
        eventos.append(f"- Prisioneiro em {prisioneiro.posicao}")

        minotauro.mover(prisioneiro.posicao)  # Minotauro faz seu movimento
        desenhar_labirinto(V, arestas, prisioneiro.posicao, minotauro.posicao,
                                      saida, prisioneiro.arestas_visitadas, prisioneiro.vertices_explorados)

        eventos.append(f"- Minotauro {minotauro.movimento_tipo}: caminho usado {minotauro.caminho_rodada}")

        # se oprisioneiro chegou à saída
        if prisioneiro.posicao == saida:
            eventos.append("Prisioneiro escapou!")
            print(f"Vitória! Prisioneiro escapou em {tempo + 1} rodadas.")
            break

        # se o minotauro capturou o prisioneiro
        if minotauro.posicao == prisioneiro.posicao:
            if random.random() <= 0.01:
                eventos.append("O prisioneiro encontrou o minotauro e escapou")
                print(f"O prisioneiro escapou por sorte na rodada {tempo + 1}!")
                break
            else:
                eventos.append(f"Minotauro capturou o prisioneiro passando por: {minotauro.caminho_rodada}")
                print(f"Perdeu! Minotauro capturou o prisioneiro na rodada {tempo + 1}.")
                break

        tempo += 1

    else:
        
        eventos.append("Prisioneiro não conseguiu sair a tempo.")
        print("Perdeu! O alimento do prisioneiro acabou.")

    plt.ioff()      # Desativa modo interativo do matplotlib
    plt.show()      # Exibe a janela final

    
    with open("relatorio.txt", "w") as f:
        for evento in eventos:
            f.write(evento + "\n")


def simular_so_prisioneiro(arquivo_entrada):
    V, E, arestas, entrada, saida, _, _, tempo_max = ler_entrada(arquivo_entrada)
    gr = grafo(V, arestas)
    prisioneiro = Prisioneiro(entrada, saida, gr)
    eventos = []
    tempo = 0

    plt.ion()
    plt.figure(figsize=(8, 6))

    while tempo < tempo_max:
        prisioneiro.mover()
        desenhar_labirinto(V, arestas, prisioneiro.posicao, -1, saida,
                                      prisioneiro.arestas_visitadas, prisioneiro.vertices_explorados)
        eventos.append(f"Rodada {tempo + 1}:")
        eventos.append(f"- Prisioneiro em {prisioneiro.posicao}")

        if prisioneiro.posicao == saida:
            eventos.append("Prisioneiro escapou!")
            print(f"Vitória! Prisioneiro escapou em {tempo + 1} rodadas.")
            break

        tempo += 1

    else:
        eventos.append("Prisioneiro não conseguiu sair a tempo.")
        print("Fracasso! O alimento do prisioneiro acabou.")

    plt.ioff()
    plt.show()

    with open("relatorio.txt", "w") as f:
        for evento in eventos:
            f.write(evento + "\n")


if __name__ == "__main__":
    resp = input("Deseja jogar com Minotauro? (s/n): ").lower().strip()
    if resp == 's':
        simular("entrada.txt")
    else:
        simular_so_prisioneiro("entrada.txt")
