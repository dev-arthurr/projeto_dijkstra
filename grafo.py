"""Estrutura de dados de grafo ponderado usando Lista de Adjacência."""

from __future__ import annotations


class GrafoPonderado:
    """Representa um grafo ponderado com pesos não-negativos via Lista de Adjacência.

    A escolha da Lista de Adjacência garante complexidade espacial O(V + E),
    sendo muito mais eficiente que a Matriz de Adjacência O(V^2) para grafos esparsos,
    além de permitir iterar apenas pelos vizinhos reais de cada vértice no Dijkstra.
    """

    def __init__(self, direcionado: bool = False) -> None:
        """Inicializa um grafo vazio.

        Args:
            direcionado: Se True, as arestas possuem direção única (u -> v).
                Se False, as arestas são bidirecionais (u <-> v).
        """
        self.direcionado: bool = direcionado
        self._adjacencia: dict[str, list[tuple[str, float]]] = {}
        self._num_arestas: int = 0

    def adicionar_vertice(self, vertice: str) -> None:
        """Adiciona um vértice ao grafo caso ainda não exista."""
        if vertice not in self._adjacencia:
            self._adjacencia[vertice] = []

    def adicionar_aresta(self, origem: str, destino: str, peso: float) -> None:
        """Adiciona uma aresta ponderada entre origem e destino.

        Args:
            origem: Nome do vértice de origem.
            destino: Nome do vértice de destino.
            peso: Custo não-negativo da aresta.

        Raises:
            ValueError: Se o peso for negativo (incompatível com o algoritmo de Dijkstra).
        """
        if peso < 0:
            raise ValueError(
                f"Peso negativo ({peso}) não é permitido em {origem} -> {destino}: "
                "o algoritmo de Dijkstra pressupõe pesos >= 0 para garantir a "
                "propriedade gulosa de caminho mínimo definitivo."
            )

        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)

        self._adjacencia[origem].append((destino, float(peso)))
        if not self.direcionado and origem != destino:
            self._adjacencia[destino].append((origem, float(peso)))

        self._num_arestas += 1

    def vizinhos(self, vertice: str) -> list[tuple[str, float]]:
        """Retorna a lista de pares (vizinho, peso) conectados ao vértice.

        Raises:
            KeyError: Se o vértice não existir no grafo.
        """
        if vertice not in self._adjacencia:
            raise KeyError(f"Vértice '{vertice}' não encontrado no grafo.")
        return list(self._adjacencia[vertice])

    def vertices(self) -> list[str]:
        """Retorna todos os vértices cadastrados no grafo."""
        return list(self._adjacencia.keys())

    def num_vertices(self) -> int:
        """Retorna a quantidade de vértices |V|."""
        return len(self._adjacencia)

    def num_arestas(self) -> int:
        """Retorna a quantidade lógica de arestas |E| adicionadas."""
        return self._num_arestas

    def formatar_lista_adjacencia(self) -> str:
        """Retorna uma representação legível da Lista de Adjacência."""
        linhas: list[str] = []
        largura = max((len(v) for v in self._adjacencia), default=0)
        for vertice, lista in self._adjacencia.items():
            if not lista:
                conexoes = "(sem conexões)"
            else:
                conexoes = ", ".join(
                    f"{dest} ({_formatar_numero(peso)})" for dest, peso in lista
                )
            linhas.append(f"  {vertice:<{largura}} -> {conexoes}")
        return "\n".join(linhas)


def _formatar_numero(valor: float) -> str:
    """Formata inteiros sem '.0' para exibição limpa."""
    return str(int(valor)) if valor.is_integer() else f"{valor:.2f}"
