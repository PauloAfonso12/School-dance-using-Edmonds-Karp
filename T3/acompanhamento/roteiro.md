# Ficha de Acompanhamento — Grupo C
**Disciplina:** Resolução de Problemas com Grafos
**Orientador:** Prof. Me Ricardo Carubbi
**Problema:** CSES #1696 — School Dance
**Integrantes:** _(Paulo Afonso, Isaac Coelho, Davi Martins)_

---

## 1. Resumo do Problema em Linguagem Própria

Há **n** meninos e **m** meninas em uma escola. Existe uma lista de **k** pares
compatíveis — cada par indica que um menino específico e uma menina específica
estão dispostos a dançar juntos. O objetivo é organizar o maior número possível
de casais de dança, com a restrição de que cada aluno pode participar de no
máximo um casal. Além de informar a quantidade máxima de casais, devemos listar
quais casais foram formados.

---

## 2. Interpretação da Entrada e da Saída

### Entrada

```
n m k
a₁ b₁
a₂ b₂
...
aₖ bₖ
```

- Linha 1: `n` = nº de meninos, `m` = nº de meninas, `k` = nº de pares compatíveis.
- Linhas 2 a k+1: cada linha `a b` significa que o menino `a` e a menina `b`
  podem dançar juntos.

**Exemplo:**
```
3 2 4
1 1
1 2
2 1
3 1
```
→ B1 é compatível com G1 e G2. B2 e B3 são compatíveis apenas com G1.

### Saída

```
r
a₁ b₁
...
aᵣ bᵣ
```

- Linha 1: `r` = número máximo de casais.
- Linhas seguintes: cada casal formado. Qualquer solução ótima é aceita.

**Exemplo:**
```
2
1 2
2 1
```

---

## 3. Modelagem da Rede de Fluxo

### Vértices

```
S   = 0                 source (origem artificial)
Bᵢ  = i  (i=1..n)      um vértice por menino
Gⱼ  = n+j (j=1..m)     um vértice por menina
T   = n+m+1             sink (sorvedouro artificial)

Total de vértices: V = n + m + 2
```

### Arestas e Capacidades

| Tipo | Aresta | Cap | Motivo |
|---|---|---|---|
| Source → meninos | S → Bᵢ | 1 | Cada menino dança no máximo 1× |
| Par compatível | Bₐ → Gᵦ | 1 | Só existe para pares da entrada |
| Meninas → sink | Gⱼ → T | 1 | Cada menina dança no máximo 1× |

### Diagrama da Rede (exemplo do enunciado)

```
         (1)          (1)          (1)
    S ────────► B1 ────────► G1 ────────► T
    │             └──(1)──► G2 ──(1)──► T
    ├──(1)──► B2 ──(1)──► G1
    └──(1)──► B3 ──(1)──► G1
```

### Por que está correto

- Cap 1 em S→Bᵢ: menino participa de no máximo 1 casal.
- Cap 1 em Gⱼ→T: menina participa de no máximo 1 casal.
- Arestas Bₐ→Gᵦ existem apenas para pares compatíveis.
- Todo caminho S→T tem forma S→Bᵢ→Gⱼ→T = exatamente 1 casal.
- Valor do fluxo máximo = número de casais = emparelhamento máximo.

---

## 4. Justificativa: Edmonds-Karp vs Ford-Fulkerson (DFS)

| Critério | Ford-Fulkerson (DFS) | Edmonds-Karp (BFS) |
|---|---|---|
| Busca de caminho | Qualquer (DFS) | Mais curto (BFS) |
| Complexidade | O(E · \|f\|) | O(V · E²) |
| Dependência do valor do fluxo | Sim | Não |
| Previsibilidade | Menor | Maior |

**Escolhemos Edmonds-Karp porque:**
1. Garante terminação polinomial independente do fluxo.
2. Com capacidades unitárias, executa em ≤ min(n,m) iterações na prática.
3. BFS escolhe sempre o caminho mais curto, evitando escolhas subótimas.
4. O T3.md recomenda Edmonds-Karp como mais previsível em caso de dúvida.

---

## 5. Instância Pequena

**Entrada:**
```
3 2 4
1 1
1 2
2 1
3 1
```

**Rede construída (S=0, B1=1, B2=2, B3=3, G1=4, G2=5, T=6):**
```
0→1(1), 0→2(1), 0→3(1)
1→4(1), 1→5(1)
2→4(1)
3→4(1)
4→6(1), 5→6(1)
```

---

## 6. Execução Manual Passo a Passo

### Estado inicial do grafo residual

```
Aresta   Fwd  Rev
0→1       1    0
0→2       1    0
0→3       1    0
1→4       1    0
1→5       1    0
2→4       1    0
3→4       1    0
4→6       1    0
5→6       1    0
```

---

### Iteração 1 — BFS de S=0 até T=6

```
Fila: [0]
Nível 1: {1, 2, 3}         via 0→1, 0→2, 0→3
Nível 2: {4, 5}            via 1→4, 1→5  (2→4 e 3→4 chegam em 4 já visitado)
Nível 3: {6}               via 4→6

Caminho encontrado: 0 → 1 → 4 → 6
parent: [6←4, 4←1, 1←0]
```

**Gargalo:** min(cap 0→1, cap 1→4, cap 4→6) = min(1,1,1) = **1**

**Atualização do grafo residual:**
```
0→1: 1-1=0  |  1→0: 0+1=1
1→4: 1-1=0  |  4→1: 0+1=1   ← aresta reversa criada!
4→6: 1-1=0  |  6→4: 0+1=1
```

**Fluxo total: 1**

---

### Iteração 2 — BFS de S=0 até T=6

```
Grafo residual relevante:
  0→2(1), 0→3(1)   [0→1 saturada]
  2→4(1), 3→4(1)
  4→1(1) reversa!
  1→5(1)
  5→6(1)           [4→6 saturada]

Fila: [0]
Nível 1: {2, 3}            [0→1 cap=0, ignora]
Nível 2: {4}               via 2→4
Nível 3: {1}               via 4→1 (ARESTA REVERSA!)
Nível 4: {5}               via 1→5  [1→4 cap=0]
Nível 5: {6}               via 5→6

Caminho encontrado: 0 → 2 → 4 → 1 → 5 → 6
```

> A aresta reversa 4→1 (G1→B1) DESFAZ o emparelhamento B1-G1 e permite
> que B2-G1 e B1-G2 sejam formados simultaneamente.

**Gargalo:** min(1,1,1,1,1) = **1**

**Atualização:**
```
0→2: 0  |  2→0: 1
2→4: 0  |  4→2: 1
4→1: 0  |  1→4: 1    ← restaura aresta direta
1→5: 0  |  5→1: 1
5→6: 0  |  6→5: 1
```

**Fluxo total: 2**

---

### Iteração 3 — Verificação de parada

```
De 0: apenas 0→3(1) disponível
De 3: 3→4(1) → nó 4 alcançado
De 4: 4→6(0) saturada | 4→1(0) saturada | 4→2(1) → nó 2
De 2: 2→0(1) → já visitado

T=6 não foi alcançado → BFS retorna None → algoritmo para.
```

**Fluxo máximo = 2**

---

## 7. Verificação da Resposta Final

**Arestas Bᵢ→Gⱼ com cap_direta = 0 (fluxo positivo):**

```
Aresta B1→G1 (1→4): cap=1 → sem fluxo
Aresta B1→G2 (1→5): cap=0 → CASAL (1, 2)  ✓
Aresta B2→G1 (2→4): cap=0 → CASAL (2, 1)  ✓
Aresta B3→G1 (3→4): cap=1 → sem fluxo
```

**Saída final:**
```
2
1 2
2 1
```

**Verificações:**
- ✓ 2 casais formados (máximo possível)
- ✓ Nenhum menino aparece duas vezes
- ✓ Nenhuma menina aparece duas vezes
- ✓ Ambos os pares estavam na lista de compatíveis
