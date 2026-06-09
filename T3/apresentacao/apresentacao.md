# Apresentação — CSES School Dance
**Trabalho Prático 3 | Grupo C | Grafos**
**Prof. Me Ricardo Carubbi**
**Tempo total: 5 minutos (~37 s por slide)**

---

## Slide 1 — Introdução

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│         TRABALHO PRÁTICO 3 — GRAFOS                     │
│                   GRUPO C                               │
│                                                         │
│   Problema:  CSES #1696 — School Dance                  │
│   Link:      cses.fi/problemset/task/1696               │
│                                                         │
│   Tema:      Emparelhamento Bipartido Máximo            │
│              via Fluxo Máximo                           │
│                                                         │
│   Algoritmo: Edmonds-Karp (Ford-Fulkerson + BFS)        │
│   Linguagem: Python 3                                   │
│                                                         │
│   Integrantes: [Paulo, Isaac, Davi]                         │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "Bom dia / boa tarde. Somos o Grupo C e vamos apresentar a solução para o
> problema School Dance do CSES, número 1696. O problema envolve emparelhamento
> bipartido máximo, que modelamos como uma rede de fluxo e resolvemos com o
> algoritmo de Edmonds-Karp em Python. Em cinco minutos vamos cobrir o problema,
> a modelagem, o algoritmo, o grafo residual, a recuperação dos casais e a
> complexidade."

---

## Slide 2 — O Problema

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  SCHOOL DANCE — O PROBLEMA                              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Dado:                                                  │
│    n meninos  (n ≤ 500)                                 │
│    m meninas  (m ≤ 500)                                 │
│    k pares compatíveis  (k ≤ 1000)                      │
│                                                         │
│  Restrição: cada aluno dança no máximo 1 vez            │
│                                                         │
│  Objetivo: maximizar o número de casais                 │
│                                                         │
│  Entrada        │  Saída                                │
│  ─────────────  │  ──────                               │
│  3 2 4          │  2                                    │
│  1 1            │  1 2                                  │
│  1 2            │  3 1                                  │
│  2 1            │                                       │
│  3 1            │                                       │
│                                                         │
│  → EMPARELHAMENTO BIPARTIDO MÁXIMO                      │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "O problema: temos n meninos, m meninas e k pares declarando compatibilidade.
> Queremos o maior número de casais de dança tal que cada aluno apareça em no
> máximo um casal. Na saída informamos quantos casais foram formados e quais são.
> Esse é exatamente o problema de emparelhamento bipartido máximo: dois conjuntos
> disjuntos de vértices, arestas apenas entre eles, e queremos o maior
> subconjunto de arestas sem repetição de vértice."

---

## Slide 3 — Modelagem como Rede de Fluxo

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  MODELAGEM — REDE DE FLUXO                              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  S=0 | Bᵢ=i | Gⱼ=n+j | T=n+m+1                        │
│                                                         │
│       (1)         (1)         (1)                       │
│  S ──────► B1 ──────► G1 ──────► T                     │
│  │          └──(1)──► G2 ──(1)──► T                    │
│  ├──(1)──► B2 ──(1)──► G1                              │
│  └──(1)──► B3 ──(1)──► G1                              │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Aresta       Cap   Significado                         │
│  S  → Bᵢ      1    menino dança no máximo 1×           │
│  Bₐ → Gᵦ      1    par compatível da entrada           │
│  Gⱼ → T       1    menina dança no máximo 1×           │
├─────────────────────────────────────────────────────────┤
│  Todo caminho S→Bᵢ→Gⱼ→T = 1 casal                     │
│  Fluxo máximo = Emparelhamento máximo                   │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "A modelagem cria quatro camadas: o source S, os meninos, as meninas e o
> sink T. S conecta a cada menino com capacidade 1 — isso impede que um menino
> dance mais de uma vez. Cada par compatível vira uma aresta do menino para a
> menina, com capacidade 1. Cada menina conecta ao sink com capacidade 1 —
> impedindo que dance mais de uma vez. A chave: todo caminho de S a T tem a
> forma S→Bᵢ→Gⱼ→T e representa exatamente um casal. O valor do fluxo máximo
> é automaticamente o número máximo de casais."

---

## Slide 4 — Algoritmo Edmonds-Karp

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  EDMONDS-KARP (Ford-Fulkerson + BFS)                    │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Enquanto BFS(S → T) encontrar caminho:                 │
│      gargalo ← mínima cap. residual no caminho          │
│      atualizar grafo residual                           │
│      fluxo_total += gargalo                             │
│                                                         │
│  Por que BFS e não DFS?                                 │
│    ✓ Escolhe o caminho MAIS CURTO                       │
│    ✓ Terminação polinomial: O(V·E²)                     │
│    ✓ Com cap. unitárias: ≤ min(n,m) iterações           │
│    ✓ Mais previsível que Ford-Fulkerson puro            │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Exemplo (n=3, m=2, k=4):                               │
│                                                         │
│  Iter 1: S→B1→G1→T   gargalo=1   fluxo=1              │
│  Iter 2: S→B2→G1→B1→G2→T   gargalo=1   fluxo=2        │
│  Iter 3: BFS não alcança T → PARA                      │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "O Edmonds-Karp usa BFS para encontrar o caminho aumentante mais curto de S
> a T no grafo residual. A cada iteração calculamos o gargalo — a menor
> capacidade residual do caminho — e enviamos essa quantidade de fluxo.
> Atualizamos o grafo residual e repetimos até não haver mais caminho.
> Escolhemos BFS porque garante terminação polinomial e, com capacidades
> unitárias, o número de iterações é no máximo min(n,m) = 500.
> No exemplo: a primeira BFS encontra S→B1→G1→T. A segunda encontra um caminho
> mais longo passando por uma aresta reversa. A terceira não alcança T — para."

---

## Slide 5 — Grafo Residual e Arestas Reversas

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  GRAFO RESIDUAL — APÓS ITERAÇÃO 1                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Após S→B1→G1→T (fluxo=1):                             │
│                                                         │
│    S──(0)──►B1──(0)──►G1──(0)──►T   [arestas diretas] │
│    S◄──(1)──B1◄──(1)──G1◄──(1)──T   [reversas ativas] │
│                                                         │
│  Caminho da iteração 2:                                 │
│                                                         │
│    S──►B2──►G1──[reversa]──►B1──►G2──►T               │
│                                                         │
│    G1→B1 é REVERSA: cancela B1-G1 anterior             │
│    Resultado: B2-G1 e B1-G2 (2 casais no total)        │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Regra do grafo residual:                               │
│    aresta u→v com fluxo f, capacidade c                 │
│    direta:  c - f  (quanto ainda cabe)                  │
│    reversa: f      (quanto pode ser desfeito)           │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "O grafo residual é o que permite o algoritmo corrigir escolhas subótimas.
> Para cada aresta com capacidade c e fluxo f, mantemos capacidade residual
> c-f para frente e f para trás — a aresta reversa. Após a iteração 1,
> B1-G1 foi emparelhado. Na iteração 2, o BFS descobre o caminho
> S→B2→G1→B1→G2→T. A aresta G1→B1 é reversa: ela cancela o emparelhamento
> B1-G1 e permite formar B2-G1 e B1-G2 simultaneamente. Sem as arestas
> reversas, o algoritmo ficaria preso com apenas 1 casal."

---

## Slide 6 — Recuperação dos Casais

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  RECUPERAÇÃO DOS CASAIS                                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Após o algoritmo terminar:                             │
│  Percorrer arestas originais Bᵢ → Gⱼ                   │
│  Se cap_direta == 0 → fluxo passou → CASAL             │
│                                                         │
│  Aresta   Cap.Fwd  Cap.Rev  Casal?                     │
│  ───────  ───────  ───────  ──────                     │
│  B1→G1      1        0      NÃO                        │
│  B1→G2      0        1      SIM ✓ → (1, 2)             │
│  B2→G1      0        1      SIM ✓ → (2, 1)             │
│  B3→G1      1        0      NÃO                        │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Código:                                                │
│  for boy in range(1, n+1):                              │
│      for edge in graph[boy]:                            │
│          dest, cap, _ = edge                            │
│          if n < dest <= n+m and cap == 0:               │
│              print(boy, dest - n)                       │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "Para recuperar os casais, percorremos todas as arestas originais do tipo
> menino para menina. Uma aresta tem fluxo positivo quando sua capacidade
> direta chegou a zero — significa que 1 unidade de fluxo passou por ela,
> ou seja, aquele par foi escolhido. No nosso exemplo: B1→G2 e B2→G1 têm
> capacidade zero, formando os casais (1,2) e (2,1). O enunciado aceita
> qualquer solução ótima com 2 casais."

---

## Slide 7 — Complexidade

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  COMPLEXIDADE                                           │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Tamanho da rede:                                       │
│    V = n + m + 2         ≤ 1002 vértices               │
│    E = n + m + k (×2)   ≤ 4000 arestas (com reversas) │
│                                                         │
│  Edmonds-Karp formal:   O(V · E²) — conservador        │
│                                                         │
│  Na prática (cap. unitárias):                           │
│    Iterações: ≤ min(n,m) ≤ 500                         │
│    BFS por iteração: O(V+E) ≈ 5000 ops                 │
│    Total: ≈ 500 × 5000 = 2,5 × 10⁶ ops  ✓             │
│                                                         │
│  Memória: O(V + E) ≈ 5000 — desprezível               │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Medição real:                                          │
│    n=m=500, k=1000 → ~134 ms  (limite: 1000 ms) ✓     │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "A rede tem no máximo 1002 vértices e 4000 arestas. O bound formal do
> Edmonds-Karp é O(V·E²), que parece grande, mas é extremamente conservador.
> Na prática, com capacidades unitárias, o número de iterações é limitado
> por min(n,m) = 500. Cada BFS custa O(V+E) ≈ 5000 operações, dando cerca
> de 2,5 milhões de operações no total. Medimos 134 milissegundos no pior
> caso — bem dentro do limite de 1 segundo. Memória: O(V+E), desprezível."

---

## Slide 8 — Conclusão

### Conteúdo do Slide

```
┌─────────────────────────────────────────────────────────┐
│  CONCLUSÃO                                              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Emparelhamento Bipartido Máximo                        │
│              ↕  redução                                 │
│  Fluxo Máximo (capacidades unitárias)                   │
│                                                         │
│  Chaves da solução:                                     │
│    1 casal = 1 unidade de fluxo S→T                    │
│    cap=1 em S→Bᵢ  = menino dança no máximo 1×         │
│    cap=1 em Gⱼ→T  = menina dança no máximo 1×         │
│    aresta reversa = permite corrigir escolhas           │
│    cap_direta=0   = esse par foi escolhido              │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Resultado:                                             │
│    ✓ Accepted no CSES                                   │
│    ✓ Edmonds-Karp com BFS (Python 3)                    │
│    ✓ ~134 ms  (limite: 1000 ms)                        │
│    ✓ Sem dependências externas                          │
│                                                         │
│  Repositório: github.com/[usuario]/T3                   │
└─────────────────────────────────────────────────────────┘
```

### Texto para Falar

> "Para concluir: o School Dance é emparelhamento bipartido máximo reduzido
> a fluxo máximo. A modelagem é direta: source, meninos, meninas, sink, tudo
> com capacidade 1. O Edmonds-Karp com BFS encontra o fluxo máximo eficientemente.
> As arestas reversas são o mecanismo que permite corrigir emparelhamentos
> subótimos. Os casais são recuperados verificando quais arestas menino→menina
> têm fluxo positivo. Solução aceita no CSES em 134 milissegundos. Obrigado."

---

## Notas para Apresentação

- **Distribua os slides entre os integrantes do grupo**
- **Slides 3 e 5** são os mais técnicos — pratique as explicações dos diagramas
- **Slide 4→5** é a transição mais difícil: grafo residual e arestas reversas são
  onde a plateia mais tem dúvida
- Os diagramas ASCII podem ser convertidos para figuras com setas coloridas
  em Google Slides, PowerPoint ou Canva antes da apresentação
