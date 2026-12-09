"""Implementação do Algoritmo de Dijkstra com fila de prioridade (Min-Heap)."""

from __future__ import annotations

from dataclasses import dataclass, field
import heapq
import math

from grafo import GrafoPonderado


@dataclass(frozen=True)
class RelaxamentoInfo:
    """Registra uma tentativa bem-sucedida de relaxamento de aresta u -> v."""

    destino: str
    peso_aresta: float
    distancia_anterior: float
    nova_distancia: float


@dataclass(frozen=True)
class PassoDijkstra:
    """Representa uma etapa da execução do Dijkstra ao extrair um vértice do Min-Heap."""

    etapa: int
    vertice_atual: str
    distancia_atual: float
    relaxamentos: list[RelaxamentoInfo] = field(default_factory=list)


@dataclass
class ResultadoDijkstra:
    """Agrupa todas as saídas geradas pelo algoritmo de Dijkstra."""

    origem: str
    distancias: dict[str, float]
    predecessores: dict[str, str | None]
    ordem_visitacao: list[str]
    passos: list[PassoDijkstra]


def dijkstra(
    grafo: GrafoPonderado,
    origem: str,
    rastrear_passos: bool = False,
) -> ResultadoDijkstra:
    """Calcula os caminhos mínimos a partir de um vértice de origem usando Dijkstra.

    Complexidade (Lista de Adjacência + Min-Heap):
        Tempo:  O((V + E) log V)
        Espaço: O(V + E)

    Args:
        grafo: Grafo ponderado com pesos não-negativos.
        origem: Vértice inicial da busca.
        rastrear_passos: Se True, registra cada extração e relaxamento para exibição.

    Returns:
        ResultadoDijkstra contendo distâncias mínimas, predecessores e ordem de visita.

    Raises:
        KeyError: Se o vértice de origem não existir no grafo.
    """
    vertices = grafo.vertices()
    if origem not in vertices:
        raise KeyError(f"Vértice de origem '{origem}' não existe no grafo.")

    distancias: dict[str, float] = {v: math.inf for v in vertices}
    predecessores: dict[str, str | None] = {v: None for v in vertices}
    distancias[origem] = 0.0

    # Min-Heap armazena tuplas (distancia_acumulada, vertice)
    fila_prioridade: list[tuple[float, str]] = [(0.0, origem)]
    ordem_visitacao: list[str] = []
    passos: list[PassoDijkstra] = []

    while fila_prioridade:
        dist_atual, u = heapq.heappop(fila_prioridade)

        # Descarta entradas obsoletas que permaneceram na heap após um relaxamento melhor
        if dist_atual > distancias[u]:
            continue

        ordem_visitacao.append(u)
        relaxamentos_etapa: list[RelaxamentoInfo] = []

        for v, peso in grafo.vizinhos(u):
            nova_dist = dist_atual + peso
            if nova_dist < distancias[v]:
                dist_anterior = distancias[v]
                distancias[v] = nova_dist
                predecessores[v] = u
                heapq.heappush(fila_prioridade, (nova_dist, v))

                if rastrear_passos:
                    relaxamentos_etapa.append(
                        RelaxamentoInfo(
                            destino=v,
                            peso_aresta=peso,
                            distancia_anterior=dist_anterior,
                            nova_distancia=nova_dist,
                        )
                    )

        if rastrear_passos:
            passos.append(
                PassoDijkstra(
                    etapa=len(ordem_visitacao),
                    vertice_atual=u,
                    distancia_atual=dist_atual,
                    relaxamentos=relaxamentos_etapa,
                )
            )

    return ResultadoDijkstra(
        origem=origem,
        distancias=distancias,
        predecessores=predecessores,
        ordem_visitacao=ordem_visitacao,
        passos=passos,
    )


def reconstruir_caminho(
    predecessores: dict[str, str | None],
    origem: str,
    destino: str,
) -> list[str]:
    """Reconstrói o caminho mínimo da origem até o destino usando os predecessores.

    Returns:
        Lista ordenada de vértices [origem, ..., destino], ou [] se inalcançável.

    Raises:
        KeyError: Se origem ou destino não estiverem presentes no dicionário.
    """
    if origem not in predecessores:
        raise KeyError(f"Vértice de origem '{origem}' não encontrado.")
    if destino not in predecessores:
        raise KeyError(f"Vértice de destino '{destino}' não encontrado.")

    if origem == destino:
        return [origem]

    caminho: list[str] = []
    atual: str | None = destino
    while atual is not None:
        caminho.append(atual)
        if atual == origem:
            break
        atual = predecessores[atual]

    if not caminho or caminho[-1] != origem:
        return []

    caminho.reverse()
    return caminho
