

from collections import deque
from math import inf


# ---------------------------------------------------------------------
# 1. DADOS DA INFRAESTRUTURA
# ---------------------------------------------------------------------

MODULOS = {
    "Armazenamento": {
        "consumo": 20,
        "prioridade": "Critica",
        "nivel_prioridade": 1,
        "capacidade": 500,
        "necessidade_comunicacao": "Alta",
        "status": "Ativo",
    },
    "Centro de Controle": {
        "consumo": 50,
        "prioridade": "Alta",
        "nivel_prioridade": 2,
        "capacidade": 100,
        "necessidade_comunicacao": "Alta",
        "status": "Ativo",
    },
    "Habitacao": {
        "consumo": 80,
        "prioridade": "Alta",
        "nivel_prioridade": 2,
        "capacidade": 120,
        "necessidade_comunicacao": "Media",
        "status": "Ativo",
    },
    "Centro Medico": {
        "consumo": 60,
        "prioridade": "Critica",
        "nivel_prioridade": 1,
        "capacidade": 80,
        "necessidade_comunicacao": "Alta",
        "status": "Ativo",
    },
    "Producao de Oxigenio": {
        "consumo": 90,
        "prioridade": "Critica",
        "nivel_prioridade": 1,
        "capacidade": 150,
        "necessidade_comunicacao": "Alta",
        "status": "Ativo",
    },
    "Agricultura": {
        "consumo": 100,
        "prioridade": "Media",
        "nivel_prioridade": 3,
        "capacidade": 100,
        "necessidade_comunicacao": "Media",
        "status": "Ativo",
    },
    "Laboratorio": {
        "consumo": 70,
        "prioridade": "Baixa",
        "nivel_prioridade": 4,
        "capacidade": 60,
        "necessidade_comunicacao": "Baixa",
        "status": "Ativo",
    },
    "Comunicacao": {
        "consumo": 40,
        "prioridade": "Alta",
        "nivel_prioridade": 2,
        "capacidade": 70,
        "necessidade_comunicacao": "Alta",
        "status": "Ativo",
    },
}

# Cada tupla representa: (modulo_origem, modulo_destino, distancia_em_metros)
# As conexoes sao bidirecionais e os pesos devem ser positivos.
CONEXOES = [
    ("Armazenamento", "Centro de Controle", 10),
    ("Armazenamento", "Habitacao", 18),
    ("Armazenamento", "Centro Medico", 25),
    ("Centro de Controle", "Habitacao", 15),
    ("Centro de Controle", "Comunicacao", 8),
    ("Centro de Controle", "Laboratorio", 22),
    ("Habitacao", "Agricultura", 12),
    ("Habitacao", "Centro Medico", 14),
    ("Agricultura", "Producao de Oxigenio", 8),
    ("Centro Medico", "Producao de Oxigenio", 15),
    ("Comunicacao", "Laboratorio", 10),
    ("Producao de Oxigenio", "Armazenamento", 20),
]

# Copia mutavel usada para simular falhas sem alterar a rede original.
conexoes_ativas = list(CONEXOES)

# Hipotese academica: perda de 0,2% da energia transmitida por metro.
TAXA_PERDA_POR_METRO = 0.002


# ---------------------------------------------------------------------
# 2. REPRESENTACAO DO GRAFO
# ---------------------------------------------------------------------

def construir_lista_adjacencia(conexoes):
    """Cria um dicionario em que cada modulo possui seus vizinhos e pesos."""
    grafo = {nome: [] for nome in MODULOS}

    for origem, destino, distancia in conexoes:
        if origem in grafo and destino in grafo and distancia > 0:
            grafo[origem].append((destino, distancia))
            grafo[destino].append((origem, distancia))

    return grafo


def construir_matriz_adjacencia(conexoes):
    """Cria uma matriz de distancias; zero significa ausencia de conexao."""
    nomes = list(MODULOS.keys())
    matriz = [[0 for _ in nomes] for _ in nomes]
    indices = {nome: i for i, nome in enumerate(nomes)}

    for origem, destino, distancia in conexoes:
        i = indices[origem]
        j = indices[destino]
        matriz[i][j] = distancia
        matriz[j][i] = distancia

    return nomes, matriz


def visualizar_rede(grafo):
    print("\n========== REDE DA AURORA SIGER ==========")
    for modulo, vizinhos in grafo.items():
        if vizinhos:
            ligacoes = ", ".join(
                f"{destino} ({peso} m)" for destino, peso in vizinhos
            )
        else:
            ligacoes = "Sem conexoes"
        print(f"{modulo}: {ligacoes}")
    print("==========================================\n")


def visualizar_matriz():
    nomes, matriz = construir_matriz_adjacencia(conexoes_ativas)
    largura = 13

    print("\nMATRIZ DE ADJACENCIA (distancias em metros)")
    print("".ljust(largura), end="")
    for nome in nomes:
        print(nome[:11].ljust(largura), end="")
    print()

    for i, linha in enumerate(matriz):
        print(nomes[i][:11].ljust(largura), end="")
        for valor in linha:
            exibicao = "-" if valor == 0 else str(valor)
            print(exibicao.ljust(largura), end="")
        print()
    print()


# ---------------------------------------------------------------------
# 3. ALGORITMOS DE GRAFOS
# ---------------------------------------------------------------------

def bfs(grafo, inicio):
    """Busca em largura: visita os vertices por niveis de proximidade."""
    if inicio not in grafo:
        return []

    visitados = {inicio}
    fila = deque([inicio])
    ordem = []

    while fila:
        atual = fila.popleft()
        ordem.append(atual)

        for vizinho, _ in grafo[atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(vizinho)

    return ordem


def dfs(grafo, inicio):
    """Busca em profundidade: explora um caminho antes de retroceder."""
    if inicio not in grafo:
        return []

    visitados = set()
    pilha = [inicio]
    ordem = []

    while pilha:
        atual = pilha.pop()

        if atual not in visitados:
            visitados.add(atual)
            ordem.append(atual)

            # Reversao para manter uma ordem de visita mais previsivel.
            vizinhos = sorted(grafo[atual], key=lambda item: item[0], reverse=True)
            for vizinho, _ in vizinhos:
                if vizinho not in visitados:
                    pilha.append(vizinho)

    return ordem


def dijkstra(grafo, origem, destino):
    """
    Calcula a rota de menor distancia.
    Retorna (distancia_total, caminho).
    """
    if origem not in grafo or destino not in grafo:
        return inf, []

    distancias = {no: inf for no in grafo}
    anteriores = {}
    nao_visitados = set(grafo)
    distancias[origem] = 0

    while nao_visitados:
        atual = min(nao_visitados, key=lambda no: distancias[no])

        if distancias[atual] == inf:
            break

        nao_visitados.remove(atual)

        if atual == destino:
            break

        for vizinho, peso in grafo[atual]:
            if vizinho in nao_visitados:
                nova_distancia = distancias[atual] + peso
                if nova_distancia < distancias[vizinho]:
                    distancias[vizinho] = nova_distancia
                    anteriores[vizinho] = atual

    if distancias[destino] == inf:
        return inf, []

    caminho = []
    atual = destino
    while atual != origem:
        caminho.append(atual)
        atual = anteriores[atual]
    caminho.append(origem)
    caminho.reverse()

    return distancias[destino], caminho


# ---------------------------------------------------------------------
# 4. CONSULTA E ANALISE DOS MODULOS
# ---------------------------------------------------------------------

def consultar_modulos():
    print("\n========== MODULOS DA COLONIA ==========")
    for nome, dados in MODULOS.items():
        print(f"\nModulo: {nome}")
        print(f"  Consumo energetico: {dados['consumo']} kWh")
        print(f"  Prioridade: {dados['prioridade']}")
        print(f"  Capacidade: {dados['capacidade']}")
        print(f"  Comunicacao: {dados['necessidade_comunicacao']}")
        print(f"  Status: {dados['status']}")
    print("\n========================================\n")


def obter_modulo(mensagem):
    """Solicita um nome de modulo e valida a entrada."""
    print("\nModulos disponiveis:")
    for nome in MODULOS:
        print(f"- {nome}")

    nome = input(mensagem).strip()
    if nome not in MODULOS:
        print("Modulo nao encontrado. Verifique a grafia.")
        return None
    return nome


def calcular_consumo_total():
    return sum(dados["consumo"] for dados in MODULOS.values()
               if dados["status"] == "Ativo")


# ---------------------------------------------------------------------
# 5. MODELAGEM MATEMATICA E OTIMIZACAO
# ---------------------------------------------------------------------

def energia_apos_transmissao(energia_inicial, distancia):
    """
    Modelo simplificado:
        E(d) = E0 * (1 - k*d)
    k = 0,002 por metro.
    O resultado e limitado a zero para evitar energia negativa.
    """
    energia = energia_inicial * (1 - TAXA_PERDA_POR_METRO * distancia)
    return max(0, energia)


def derivada_perda(energia_inicial):
    """Derivada de E(d): dE/dd = -k * E0."""
    return -TAXA_PERDA_POR_METRO * energia_inicial


def simular_perda_energetica():
    print("\n========== SIMULACAO DE PERDA ENERGETICA ==========")
    try:
        energia = float(input("Energia inicial transmitida (kWh): "))
        distancia = float(input("Distancia percorrida (metros): "))

        if energia < 0 or distancia < 0:
            print("Os valores nao podem ser negativos.")
            return

        energia_final = energia_apos_transmissao(energia, distancia)
        perda = energia - energia_final

        print(f"\nEnergia inicial: {energia:.2f} kWh")
        print(f"Distancia: {distancia:.2f} m")
        print(f"Energia estimada recebida: {energia_final:.2f} kWh")
        print(f"Perda estimada: {perda:.2f} kWh")
        print(f"Taxa de variacao (derivada): {derivada_perda(energia):.4f} kWh/m")
        print("\nInterpretacao: quanto maior a distancia, maior a perda estimada.")
        print("A derivada negativa indica que a energia recebida diminui com a distancia.")
    except ValueError:
        print("Entrada invalida. Digite valores numericos.")
    print("===================================================\n")


def comparar_rotas_por_perda():
    """Compara caminhos disponiveis usando a distancia calculada por Dijkstra."""
    origem = obter_modulo("Modulo de origem: ")
    if origem is None:
        return
    destino = obter_modulo("Modulo de destino: ")
    if destino is None:
        return

    grafo = construir_lista_adjacencia(conexoes_ativas)
    distancia, caminho = dijkstra(grafo, origem, destino)

    if not caminho:
        print("Nao existe rota disponivel entre esses modulos.")
        return

    energia = 100.0
    recebida = energia_apos_transmissao(energia, distancia)
    print("\n========== ANALISE DA ROTA ==========")
    print("Rota: " + " -> ".join(caminho))
    print(f"Distancia total: {distancia} m")
    print(f"Energia de referencia enviada: {energia:.2f} kWh")
    print(f"Energia estimada recebida: {recebida:.2f} kWh")
    print(f"Perda estimada: {energia - recebida:.2f} kWh")
    print("A rota escolhida minimiza a distancia total, conforme os pesos cadastrados.")
    print("=====================================\n")


# ---------------------------------------------------------------------
# 6. SIMULACOES OPERACIONAIS
# ---------------------------------------------------------------------

def simular_prioridade_energetica():
    """
    Simula uma situacao de energia limitada.
    A energia e distribuida por ordem de prioridade operacional.
    """
    print("\n========== PRIORIZACAO DE ENERGIA ==========")
    try:
        disponivel = float(input("Energia disponivel para o periodo (kWh): "))
        if disponivel < 0:
            print("A energia disponivel nao pode ser negativa.")
            return
    except ValueError:
        print("Digite um valor numerico.")
        return

    ordem = sorted(
        MODULOS.items(),
        key=lambda item: (item[1]["nivel_prioridade"], item[0])
    )

    restante = disponivel
    print("\nPlano de distribuicao:")
    for nome, dados in ordem:
        consumo = dados["consumo"] if dados["status"] == "Ativo" else 0

        if restante >= consumo:
            fornecida = consumo
            situacao = "Consumo integral atendido"
        else:
            fornecida = restante
            situacao = "Atendimento parcial" if restante > 0 else "Sem energia"
        restante -= fornecida

        print(
            f"- {nome}: {fornecida:.2f}/{consumo:.2f} kWh "
            f"| {situacao} | Prioridade: {dados['prioridade']}"
        )

    print(f"\nEnergia restante: {restante:.2f} kWh")
    print("Criterio: modulos criticos recebem energia antes dos menos prioritarios.")
    print("Atencao: esta e uma regra de simulacao; uma operacao real exigiria")
    print("validacao tecnica e limites minimos de seguranca para cada modulo.")
    print("============================================\n")


def simular_falha_conexao():
    """Remove temporariamente uma conexao e verifica uma rota alternativa."""
    global conexoes_ativas

    print("\n========== SIMULACAO DE FALHA ==========")
    print("Conexoes atualmente disponiveis:")
    for i, (origem, destino, distancia) in enumerate(conexoes_ativas, start=1):
        print(f"{i}. {origem} <-> {destino} ({distancia} m)")

    try:
        indice = int(input("Numero da conexao que deseja simular como falha: "))
        if indice < 1 or indice > len(conexoes_ativas):
            print("Numero de conexao invalido.")
            return
    except ValueError:
        print("Digite um numero valido.")
        return

    origem_falha, destino_falha, _ = conexoes_ativas.pop(indice - 1)
    print(f"\nFalha simulada: {origem_falha} <-> {destino_falha}")

    origem = obter_modulo("Modulo de origem para testar: ")
    destino = obter_modulo("Modulo de destino para testar: ")

    if origem and destino:
        grafo = construir_lista_adjacencia(conexoes_ativas)
        distancia, caminho = dijkstra(grafo, origem, destino)

        if caminho:
            print("Rota alternativa encontrada: " + " -> ".join(caminho))
            print(f"Distancia alternativa: {distancia} m")
        else:
            print("Nao existe rota alternativa. Os modulos ficaram desconectados.")

    conexoes_ativas.append((origem_falha, destino_falha,
                            next(p for a, b, p in CONEXOES
                                 if {a, b} == {origem_falha, destino_falha})))
    print("A conexao original foi restaurada ao final da simulacao.")
    print("========================================\n")


def analisar_conectividade():
    """Usa BFS para verificar quantos modulos sao alcancaveis a partir de cada modulo."""
    grafo = construir_lista_adjacencia(conexoes_ativas)
    print("\n========== ANALISE DE CONECTIVIDADE ==========")
    total = len(MODULOS)

    for modulo in MODULOS:
        alcançados = bfs(grafo, modulo)
        print(f"{modulo}: alcanca {len(alcançados)} de {total} modulos.")

    print("\nUma quantidade menor de modulos alcancaveis pode indicar isolamento.")
    print("==============================================\n")


def visualizar_indicadores():
    ativos = sum(1 for dados in MODULOS.values() if dados["status"] == "Ativo")
    total = len(MODULOS)
    consumo = calcular_consumo_total()
    percentual = (ativos / total) * 100 if total else 0

    grafo = construir_lista_adjacencia(conexoes_ativas)
    conexoes = sum(len(vizinhos) for vizinhos in grafo.values()) // 2

    print("\n========== INDICADORES OPERACIONAIS ==========")
    print(f"Modulos operacionais: {ativos}/{total} ({percentual:.1f}%)")
    print(f"Consumo total cadastrado: {consumo} kWh")
    print(f"Conexoes ativas: {conexoes}")
    print(f"Perda estimada por metro: {TAXA_PERDA_POR_METRO * 100:.2f}%")
    print("Prioridade critica: Centro Medico, Producao de Oxigenio e Armazenamento.")
    print("==============================================\n")


# ---------------------------------------------------------------------
# 7. MENU PRINCIPAL
# ---------------------------------------------------------------------

def menu():
    while True:
        print("""
========================================================
        SIGIC - AURORA SIGER
 Sistema Inteligente de Gerenciamento da Infraestrutura
========================================================
1 - Visualizar rede da colonia
2 - Consultar modulos
3 - Executar BFS (busca em largura)
4 - Executar DFS (busca em profundidade)
5 - Calcular caminho minimo (Dijkstra)
6 - Visualizar matriz de adjacencia
7 - Simular falha de conexao
8 - Simular distribuicao/prioridade de energia
9 - Simular perda energetica (modelo matematico)
10 - Comparar rota e perda energetica
11 - Analisar conectividade da rede
12 - Visualizar indicadores operacionais
0 - Sair
========================================================
""")
        opcao = input("Escolha uma opcao: ").strip()
        grafo = construir_lista_adjacencia(conexoes_ativas)

        if opcao == "1":
            visualizar_rede(grafo)

        elif opcao == "2":
            consultar_modulos()

        elif opcao == "3":
            inicio = obter_modulo("Modulo inicial para BFS: ")
            if inicio:
                print("\nOrdem de visita (BFS):")
                print(" -> ".join(bfs(grafo, inicio)))
                print()

        elif opcao == "4":
            inicio = obter_modulo("Modulo inicial para DFS: ")
            if inicio:
                print("\nOrdem de visita (DFS):")
                print(" -> ".join(dfs(grafo, inicio)))
                print()

        elif opcao == "5":
            origem = obter_modulo("Modulo de origem: ")
            if origem is None:
                continue
            destino = obter_modulo("Modulo de destino: ")
            if destino is None:
                continue

            distancia, caminho = dijkstra(grafo, origem, destino)
            if caminho:
                print("\nMenor caminho: " + " -> ".join(caminho))
                print(f"Distancia total: {distancia} metros\n")
            else:
                print("Nao existe caminho entre os modulos informados.\n")

        elif opcao == "6":
            visualizar_matriz()

        elif opcao == "7":
            simular_falha_conexao()

        elif opcao == "8":
            simular_prioridade_energetica()

        elif opcao == "9":
            simular_perda_energetica()

        elif opcao == "10":
            comparar_rotas_por_perda()

        elif opcao == "11":
            analisar_conectividade()

        elif opcao == "12":
            visualizar_indicadores()

        elif opcao == "0":
            print("Encerrando o SIGIC. Ate a proxima!")
            break

        else:
            print("Opcao invalida. Escolha uma opcao do menu.\n")


if __name__ == "__main__":
    menu()
