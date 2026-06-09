"""
CSES #1696 - School Dance
Grupo C - Trabalho Prático 3 - Grafos
Algoritmo: Edmonds-Karp (Ford-Fulkerson com BFS)
Linguagem: Python 3 (sem dependências externas)

Modelagem da rede de fluxo:
  S  = 0               (source / origem)
  Bi = i  (i=1..n)     (meninos)
  Gj = n+j (j=1..m)   (meninas)
  T  = n+m+1           (sink / sorvedouro)

Arestas:
  S  -> Bi   cap=1   cada menino dança no máximo 1 vez
  Ba -> Gb   cap=1   par compatível lido da entrada
  Gj -> T    cap=1   cada menina dança no máximo 1 vez

Cada caminho S->Bi->Gj->T representa 1 casal.
Fluxo máximo = emparelhamento máximo.
"""

import sys
from collections import deque


# ---------------------------------------------------------------------------
# add_edge: insere aresta direta u->v(cap) e aresta reversa v->u(0)
#
# Representação de cada aresta: [destino, cap_residual, idx_reversa]
#   - idx_reversa permite acesso O(1) à aresta oposta sem dicionário
# ---------------------------------------------------------------------------
def add_edge(graph, u, v, cap):
    graph[u].append([v, cap, len(graph[v])])
    graph[v].append([u, 0,   len(graph[u]) - 1])


# ---------------------------------------------------------------------------
# bfs: busca em largura de S até T no grafo residual
#
# Retorna array parent onde parent[v] = (u, idx_aresta_em_graph[u])
# Retorna None se T não for alcançável.
# ---------------------------------------------------------------------------
def bfs(graph, S, T, V):
    parent = [None] * V
    parent[S] = (S, -1)
    queue = deque([S])

    while queue:
        u = queue.popleft()
        for i, (v, cap, _) in enumerate(graph[u]):
            if parent[v] is None and cap > 0:
                parent[v] = (u, i)
                if v == T:
                    return parent   # early exit: T alcançado
                queue.append(v)

    return None                     # T inacessível: fluxo máximo atingido


# ---------------------------------------------------------------------------
# edmonds_karp: executa BFS repetidamente até não haver caminho S->T
#
# A cada iteração:
#   1. Calcula gargalo (mínima cap. residual do caminho)
#   2. Atualiza grafo residual (direta -gargalo, reversa +gargalo)
#   3. Acumula gargalo no fluxo total
# ---------------------------------------------------------------------------
def edmonds_karp(graph, S, T, V):
    total_flow = 0

    while True:
        parent = bfs(graph, S, T, V)
        if parent is None:
            break

        # --- gargalo: percorre caminho de T até S via parent ---
        bottleneck = float('inf')
        v = T
        while v != S:
            u, idx = parent[v]
            bottleneck = min(bottleneck, graph[u][idx][1])
            v = u

        # --- atualiza grafo residual ---
        v = T
        while v != S:
            u, idx = parent[v]
            graph[u][idx][1] -= bottleneck              # aresta direta
            rev_idx = graph[u][idx][2]
            graph[v][rev_idx][1] += bottleneck          # aresta reversa
            v = u

        total_flow += bottleneck

    return total_flow


# ---------------------------------------------------------------------------
# recover_pairs: recupera os casais formados
#
# Percorre arestas Bi->Gj (destino no intervalo n+1..n+m).
# cap_direta == 0 significa que 1 unidade de fluxo passou por aqui.
# ---------------------------------------------------------------------------
def recover_pairs(graph, n, m):
    pairs = []
    for boy in range(1, n + 1):
        for edge in graph[boy]:
            dest, cap, _ = edge
            if n < dest <= n + m and cap == 0:
                pairs.append((boy, dest - n))
    return pairs


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main():
    data = sys.stdin.read().split()     # leitura rápida de toda entrada
    ptr = 0

    n = int(data[ptr]); ptr += 1        # número de meninos
    m = int(data[ptr]); ptr += 1        # número de meninas
    k = int(data[ptr]); ptr += 1        # número de pares compatíveis

    S = 0
    T = n + m + 1
    V = n + m + 2

    graph = [[] for _ in range(V)]

    # S -> cada menino (cap=1)
    for i in range(1, n + 1):
        add_edge(graph, S, i, 1)

    # cada menina -> T (cap=1)
    for j in range(1, m + 1):
        add_edge(graph, n + j, T, 1)

    # pares compatíveis: Ba -> Gb (cap=1)
    for _ in range(k):
        a = int(data[ptr]); ptr += 1
        b = int(data[ptr]); ptr += 1
        add_edge(graph, a, n + b, 1)

    # Edmonds-Karp
    max_matching = edmonds_karp(graph, S, T, V)

    # Saída
    out = [str(max_matching)]
    for boy, girl in recover_pairs(graph, n, m):
        out.append(f"{boy} {girl}")

    sys.stdout.write("\n".join(out) + "\n")


main()
