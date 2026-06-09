# CSES School Dance — Grupo C

[![Problema](https://img.shields.io/badge/CSES-1696%20School%20Dance-blue)](https://cses.fi/problemset/task/1696)
[![Linguagem](https://img.shields.io/badge/Linguagem-Python%203-yellow)](https://www.python.org/)
[![Algoritmo](https://img.shields.io/badge/Algoritmo-Edmonds--Karp-green)]
[![Status](https://img.shields.io/badge/Status-Accepted-brightgreen)](Evidencias/acceptedt3.png)

## Informações do Grupo

| Campo | Valor |
|---|---|
| **Disciplina** | Resolução de Problemas com Grafos |
| **Orientador** | Prof. Me Ricardo Carubbi |
| **Grupo** | C |
| **Problema** | CSES #1696 — School Dance |
| **Link** | https://cses.fi/problemset/task/1696 |
| **Integrantes** | _(Paulo Afonso, Isaac Coelho e Davi Martins)_ |

---

## Estrutura do Repositório

```
T3/
├── README.md                        ← este arquivo
├── acompanhamento/
│   └── roteiro.md                   ← ficha de acompanhamento exigida
├── src/
│   └── main.py                      ← solução (Edmonds-Karp em Python 3)
├── evidencias/
│   └── accepted.png                 ← screenshot do Accepted no CSES
├── apresentacao/
│   └── apresentacao.md              ← 8 slides com texto para falar
└── dados/
    └── entradas_do_problema.txt     ← 10 casos de teste locais comentados
```

---

## Descrição do Problema

Dado um conjunto de **n** meninos, **m** meninas e **k** pares compatíveis,
encontrar o **emparelhamento bipartido máximo**: o maior subconjunto de pares
onde cada aluno aparece no máximo uma vez.

**Restrições:** 1 ≤ n, m ≤ 500 | 1 ≤ k ≤ 1000 | Tempo: 1 s | Memória: 512 MB

---

## Como Executar

### Pré-requisitos

- Python 3.8 ou superior (sem dependências externas)

### Execução com arquivo de teste

```bash
# Copie apenas um caso de cada vez do arquivo de dados
python3 src/main.py < dados/entradas_do_problema.txt
```

### Execução manual

```bash
python3 src/main.py
3 2 4
1 1
1 2
2 1
3 1
^D
```

### Saída esperada para o exemplo acima

```
2
1 2
2 1
```

_(Qualquer solução ótima com 2 casais é aceita pelo CSES.)_

---

## Modelagem como Rede de Fluxo

O problema é reduzido a **fluxo máximo** numa rede construída assim:

```
Numeração:  S=0  |  Bᵢ=i (i=1..n)  |  Gⱼ=n+j (j=1..m)  |  T=n+m+1

         cap=1         cap=1          cap=1
    S ────────► B1 ────────► G1 ────────► T
    │            │              ▲           │
    │           cap=1          cap=1       cap=1
    │            └──► G2 ───────────────► T
    │
   cap=1         cap=1
    ├────────► B2 ────────► G1
    │
   cap=1         cap=1
    └────────► B3 ────────► G1
```

| Aresta | Capacidade | Significado |
|---|---|---|
| S → Bᵢ | 1 | Cada menino dança no máximo 1× |
| Bₐ → Gᵦ | 1 | Par compatível da entrada |
| Gⱼ → T | 1 | Cada menina dança no máximo 1× |

**Cada caminho S→Bᵢ→Gⱼ→T = 1 casal. Fluxo máximo = emparelhamento máximo.**

---

## Algoritmo: Edmonds-Karp (BFS)

```
Enquanto BFS(S → T) encontrar caminho no grafo residual:
    gargalo ← mínima capacidade residual no caminho
    atualizar grafo residual (direta −gargalo, reversa +gargalo)
    fluxo_total += gargalo
```

**Por que Edmonds-Karp e não Ford-Fulkerson com DFS?**
- Garante terminação polinomial O(V·E²) sem depender do valor do fluxo.
- Com capacidades unitárias, executa em ≤ min(n,m) iterações na prática.
- BFS escolhe sempre o caminho mais curto, evitando escolhas subótimas.
- Recomendado pelo professor para este tipo de rede.

---

## Papel do Grafo Residual

Para cada aresta direta `u→v` com capacidade `c` e fluxo atual `f`:
- Capacidade residual direta: `c − f`
- Capacidade residual reversa: `f` (permite desfazer decisões anteriores)

As arestas reversas são o que torna o algoritmo ótimo: permitem redirecionar
fluxo já enviado, corrigindo emparelhamentos subótimos feitos em iterações
anteriores.

---

## Recuperação dos Casais

Após o algoritmo terminar, percorre-se as arestas `Bᵢ→Gⱼ` cujas
capacidades diretas chegaram a 0 (fluxo positivo = casal formado):

```python
for boy in range(1, n+1):
    for edge in graph[boy]:
        dest, cap, _ = edge
        if n < dest <= n+m and cap == 0:
            print(boy, dest - n)
```

---

## Complexidade

| Aspecto | Valor |
|---|---|
| Vértices | V = n + m + 2 ≤ 1002 |
| Arestas (com reversas) | E ≤ 2(n + m + k) ≤ 4000 |
| Iterações (prático) | ≤ min(n, m) ≤ 500 |
| **Tempo** | **O(min(n,m) · (n+m+k)) ≈ O(10⁶)** |
| **Memória** | **O(n + m + k) ≈ O(2000)** |
| Tempo medido (n=m=500, k=1000) | ~134 ms ✓ |

---

## Casos Especiais Testados

| Caso | Resultado |
|---|---|
| k = 0 (sem pares) | Saída: `0` ✓ |
| n = m = 1, sem par | Saída: `0` ✓ |
| Todos compatíveis (n=m=3) | Saída: `3` ✓ |
| Todos competindo por 1 menina | Saída: `1` ✓ |
| Requer aresta reversa | Saída correta ✓ |

---

## Evidência de Accepted

Ver `evidencias/accepted.png`.

---

## Referências

- Aulas da disciplina (AVA/Moodle)
- T3.md — Especificação do Trabalho Prático 3
- CSES Problem Set: https://cses.fi/problemset/task/1696
