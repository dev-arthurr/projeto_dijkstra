# Grafos e Algoritmos Clássicos — Algoritmo de Dijkstra

Projeto desenvolvido para a disciplina **Complexidade de Algoritmos e Estrutura de Dados** (Curso de Engenharia de Software — UGB).

## 1. Fundamentação Teórica

Um **grafo** é definido matematicamente por $G = (V, E)$, onde $V$ é o conjunto de vértices (nós) e $E$ é o conjunto de arestas (conexões entre pares de vértices). Na Engenharia de Software, grafos modelam problemas de:

- **Roteamento urbano e GPS** (menor distância ou menor tempo entre localidades);
- **Redes de computadores** (protocolo OSPF para escolha de menor caminho em roteadores);
- **Gerenciamento de dependências** (build systems, compiladores e gerenciadores de pacotes);
- **Inteligência artificial e jogos** (navegação de agentes e busca de caminhos).

### Estrutura de Dados Adotada: Lista de Adjacência

Optou-se pela **Lista de Adjacência** (`dict[str, list[tuple[str, float]]]`) em vez da Matriz de Adjacência:

| Critério | Lista de Adjacência | Matriz de Adjacência |
|---|---|---|
| Memória | $O(V + E)$ | $O(V^2)$ |
| Listar vizinhos de $u$ | $O(\text{grau}(u))$ | $O(V)$ |
| Verificar se aresta $(u, v)$ existe | $O(\text{grau}(u))$ | $O(1)$ |
| Indicação principal | Grafos esparsos (maioria dos cenários reais) | Grafos densos |

## 2. O Algoritmo de Dijkstra e Análise de Complexidade

O **Algoritmo de Dijkstra** resolve o problema do **caminho mínimo de fonte única** em grafos ponderados com **pesos não-negativos** ($w(u, v) \ge 0$). Ele mantém uma fila de prioridade mínima (**Min-Heap**, via módulo padrão `heapq`) e aplica **relaxamento** nas arestas adjacentes ao vértice de menor custo ainda não fechado:

$$\text{se } \text{dist}[u] + w(u, v) < \text{dist}[v], \text{ então } \text{dist}[v] = \text{dist}[u] + w(u, v)$$

### Complexidade Assintótica (Lista de Adjacência + Min-Heap)

- **Tempo:** $O((V + E) \log V)$ — cada vértice é extraído do heap no máximo uma vez em termos efetivos e cada aresta provoca no máximo uma inserção no heap de custo $O(\log V)$.
- **Espaço:** $O(V + E)$ — armazenamento da lista de adjacência, dicionários `distancias` e `predecessores` ($O(V)$) e entradas no Min-Heap ($O(V + E)$ no pior caso).

> **Observação:** Em implementação com Matriz de Adjacência e busca linear do mínimo, o custo seria $O(V^2)$ em tempo e $O(V^2)$ em espaço.

## 3. Estrutura do Repositório

```text
algoritmo/
├── grafo.py            # Classe GrafoPonderado (Lista de Adjacência e validação de pesos)
├── dijkstra.py         # Algoritmo de Dijkstra com Min-Heap e reconstrução de caminho
├── main.py             # Estudo de caso (Roteamento Urbano), trace passo a passo e casos de borda
├── test_dijkstra.py    # Suíte de testes automatizados com unittest
└── README.md           # Documentação do algoritmo e análise de complexidade
```

## 4. Como Executar

Requer apenas **Python 3.10+** (zero dependências externas).

### Executar a demonstração principal
```bash
python3 main.py
```

### Executar em modo interativo (testar origem e destino personalizados)
```bash
python3 main.py --interativo
```

### Executar os testes automatizados
```bash
python3 -m unittest -v test_dijkstra.py
```
