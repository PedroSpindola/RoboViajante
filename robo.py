import random
import matplotlib.pyplot as plt

#Ambiente
random.seed(3)  #para gerar as mesmas instâncias a partir da mesma semente
N = 30
Obs = N*10
inicio = [0, 0]
objetivo = [N-1, N-1]
obstaculos = set()
while len(obstaculos) < Obs:
    x = random.randint(0, N-1)
    y = random.randint(0, N-1)
    if (x, y) != inicio and (x, y) != objetivo:
        obstaculos.add((x, y))
obstaculos = list(obstaculos)
obstaculos.sort()

movimentos = {
    1: (0, 1),
    2: (1, 0),
    3: (0, -1),
    4: (-1, 0)
}


def aptidao(Sol):
    passo = inicio[:]
    tot = 0
    for i in range(len(Sol)):
        mov = Sol[i]
        cx = movimentos[mov][0]
        cy = movimentos[mov][1]
        passo[0] += cx
        passo[1] += cy
        if tuple(passo) in obstaculos:
            tot += 1
    custo = len(Sol) + tot * pen
    return (custo)


def imprimeGrafico(Sol):
    x = []
    y = []
    for i in range(len(obstaculos)):
        x.append(obstaculos[i][0])
        y.append(obstaculos[i][1])
    plt.scatter(x, y, color='y')

    x = []
    y = []
    w = []
    z = []
    passo = inicio[:]
    for i in range(len(Sol)):
        mov = Sol[i]
        cx = movimentos[mov][0]
        cy = movimentos[mov][1]
        passo[0] += cx
        passo[1] += cy
        x.append(passo[0])
        y.append(passo[1])
        if tuple(passo) in obstaculos:
            w.append(passo[0])
            z.append(passo[1])
    plt.scatter(x, y, color='b')
    plt.scatter(w, z, color='r')

    plt.show()
    return ()

#Ambiente de programação

tam = 2
cont = 0
parada = 5000
cBest = 99999
while (cont < parada):
    Sol = [0]
    fora = []
    for i in range(1, len(cidades)):
        fora.append(i)
    ult = 0
    while (len(fora) > 0):
        LRC = []
        for i in range(len(fora)):
            cand = fora[i]
            dist = distancias[ult][cand]
            LRC.append([dist, cand])
        LRC.sort()
        lim = min(tam, len(LRC)) - 1
        pos = random.randint(0, lim)
        entra = LRC[pos]
        Sol.append(entra[1])
        ult = entra[1]
        fora.remove(entra[1])
    Sol.append(0)
    custo = aptidao(Sol)
    cont += 1
    if (custo < cBest):
        Best = Sol[:]
        cBest = custo
        cont = 0
    # Busca Local - Hill Climbing
    for i in range(1, len(cidades)):
        for j in range(i, len(cidades)):
            aux = Sol[i]
            Sol[i] = Sol[j]
            Sol[j] = aux
            custo = aptidao(Sol)
            if (custo < cBest):
                Best = Sol[:]
                cBest = custo
                cont = 0
            aux = Sol[i]
            Sol[i] = Sol[j]
            Sol[j] = aux

imprimeSol(Best)
print(cBest)
