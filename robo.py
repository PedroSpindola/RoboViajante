# Problema de Roteamento de Robo
import random
import matplotlib.pyplot as plt

random.seed(3)
N = 30
Obs = N * 10
inicio = [0, 0]
pen = 50
objetivo = [N - 1, N - 1]
obstaculos = set()
while len(obstaculos) < Obs:
    x = random.randint(0, N - 1)
    y = random.randint(0, N - 1)
    if (x, y) != inicio and (x, y) != objetivo:
        obstaculos.add((x, y))
obstaculos = list(obstaculos)
obstaculos.sort()

movimentos = {
    1: (0, 1),  # Cima
    2: (1, 0),  # Direita
    3: (0, -1),  # Baixo
    4: (-1, 0)  # Esquerda
}


def aptidao(Sol):
    passo = inicio[:]
    tot = 0

    CUSTO_INVALIDO = 99999999.0

    for mov in Sol:
        if mov not in movimentos:
            return CUSTO_INVALIDO

        cx = movimentos[mov][0]
        cy = movimentos[mov][1]
        passo[0] += cx
        passo[1] += cy

        x, y = passo

        if not (0 <= x < N and 0 <= y < N):
            return CUSTO_INVALIDO

        if tuple(passo) in obstaculos:
            tot += 1
    if [x, y] != objetivo:
        return CUSTO_INVALIDO

    custo = len(Sol) + tot * pen
    return custo


def imprimeGrafico(Sol):
    # Imprime obstáculos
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


def custoSeguinte(posicao_n1, obstaculos_set):
    custo_n1 = 1.0
    if tuple(posicao_n1) in obstaculos_set:
        custo_n1 += pen
    custo_n2 = 0.0

    passo_n2_cima = posicao_n1[:]
    passo_n2_cima[1] += movimentos[1][1]

    passo_n2_direita = posicao_n1[:]
    passo_n2_direita[0] += movimentos[2][0]

    if passo_n2_cima[1] < N and tuple(passo_n2_cima) in obstaculos_set:
        custo_n2 += pen

    if passo_n2_direita[0] < N and tuple(passo_n2_direita) in obstaculos_set:
        custo_n2 += pen

    return custo_n1 + custo_n2


def verificarPasso(passo, caminho_recente):
    passo_teste = passo[:]
    i = 1

    obstaculos_set = set(obstaculos)
    LRC = []

    for i in range(1, 5):
        passo_teste = passo[:]
        if i % 2 == 0:
            tipo = 0
        else:
            tipo = 1

        passo_teste[tipo] += movimentos[i][tipo]
        x, y = passo_teste

        if x >= 0 and y >= 0 and x < 30 and y < 30:

            if not tuple(passo_teste) in obstaculos_set and not tuple(passo_teste) in caminho_recente:
                LRC.append((i, tipo))

        passo_teste = passo[:]
    if LRC:
        return random.choice(LRC)

    opcoes_p3 = []

    passo_cima = passo[:]
    passo_cima[1] += movimentos[1][1]
    x, y = passo_cima

    if y < objetivo[1] and 0 <= y < 30:
        custo_cima = custoSeguinte(passo_cima, obstaculos_set)
        opcoes_p3.append((custo_cima, 1, 1))

    passo_direita = passo[:]
    passo_direita[0] += movimentos[2][0]
    x, y = passo_direita

    if x < objetivo[0] and 0 <= x < 30:
        custo_direita = custoSeguinte(passo_direita, obstaculos_set)
        opcoes_p3.append((custo_direita, 2, 0))

    if opcoes_p3:
        opcoes_p3.sort(key=lambda x: x[0])

        custo_minimo = opcoes_p3[0][0]
        melhores_opcoes = [op for op in opcoes_p3 if op[0] == custo_minimo]

        escolha = random.choice(melhores_opcoes)
        return (escolha[1], escolha[2])

    return (0, 0)


def busca_local(solucao_inicial):
    melhor_solucao_local = solucao_inicial[:]
    custo_melhor_local = aptidao(melhor_solucao_local)

    limite_tentativas = 100

    tamanho = len(melhor_solucao_local)
    if tamanho < 30:
        return melhor_solucao_local, custo_melhor_local

    for _ in range(limite_tentativas):
        i = random.randint(1, tamanho - 2)
        j = random.randint(i + 1, tamanho - 1)
        nova_solucao = melhor_solucao_local[:]
        segmento = nova_solucao[i:j]
        segmento.reverse()
        nova_solucao[i:j] = segmento

        custo_novo = aptidao(nova_solucao)

        if custo_novo < custo_melhor_local:
            custo_melhor_local = custo_novo
            melhor_solucao_local = nova_solucao[:]
            return busca_local(melhor_solucao_local)

    return melhor_solucao_local, custo_melhor_local

cxi = inicio[0]
cyi = inicio[1]

cxf = objetivo[0]
cyf = objetivo[1]

Sol = []
passo = inicio[:]
caminho_recente = []

iteracao_maxima = 500
tamanho_tabu = 15
custo_grande_inicial = 999999.0

custo_melhor = custo_grande_inicial
melhor_solucao = []

for k in range(iteracao_maxima):
    solucao_atual = []
    posicao_atual = inicio[:]

    caminho_recente = []

    coord_x, coord_y = inicio

    while (coord_x != cxf or coord_y != cyf):

        movimento, tipo_coord = verificarPasso(posicao_atual, caminho_recente)

        if movimento == 0:
            break

        if len(caminho_recente) > tamanho_tabu:
            caminho_recente.pop(0)

        caminho_recente.append(tuple(posicao_atual))
        solucao_atual.append(movimento)

        posicao_atual[tipo_coord] += movimentos[movimento][tipo_coord]
        coord_x = posicao_atual[0]
        coord_y = posicao_atual[1]

    if [coord_x, coord_y] == objetivo:
        custo_inicial = aptidao(solucao_atual)
        solucao_refinada, custo_refinado = busca_local(solucao_atual)
        if custo_refinado < custo_melhor:
            custo_melhor = custo_refinado
            melhor_solucao = solucao_refinada[:]

print(f"Melhor Custo Encontrado: {custo_melhor}")

imprimeGrafico(melhor_solucao)