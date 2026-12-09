"""Demonstração prática do Algoritmo de Dijkstra em um cenário de roteamento urbano."""

from __future__ import annotations

import argparse
import math

from dijkstra import dijkstra, reconstruir_caminho
from grafo import GrafoPonderado, _formatar_numero


def criar_grafo_urbano() -> GrafoPonderado:
    """Monta a malha viária de entregas usada como estudo de caso.

    Inclui uma via direta enganosa (Centro <-> Aeroporto = 15 km) para evidenciar
    que o algoritmo de Dijkstra encontra o caminho multi-saltos realmente ótimo
    (Centro -> Hospital -> Campus -> Shopping -> Parque -> Aeroporto = 10 km),
    além de um vértice desconexo ('Ilha Isolada') para testar inalcançabilidade.
    """
    grafo = GrafoPonderado(direcionado=False)

    arestas = [
        ("Centro", "Hospital", 2),
        ("Centro", "Campus", 4),
        ("Centro", "Aeroporto", 15),
        ("Hospital", "Campus", 1),
        ("Hospital", "Rodoviaria", 5),
        ("Campus", "Shopping", 3),
        ("Campus", "Rodoviaria", 8),
        ("Rodoviaria", "Parque", 2),
        ("Shopping", "Parque", 1),
        ("Shopping", "Aeroporto", 7),
        ("Parque", "Aeroporto", 3),
    ]

    for origem, destino, peso in arestas:
        grafo.adicionar_aresta(origem, destino, peso)

    grafo.adicionar_vertice("Ilha Isolada")
    return grafo


def _fmt_dist(valor: float) -> str:
    if math.isinf(valor):
        return "∞"
    return f"{_formatar_numero(valor)} km"


def exibir_demonstracao(grafo: GrafoPonderado, origem: str = "Centro") -> None:
    """Executa e imprime no terminal todo o roteiro de demonstração do trabalho."""
    largura_linha = 76
    print("=" * largura_linha)
    print("  GRAFOS E ALGORITMOS CLÁSSICOS — ALGORITMO DE DIJKSTRA (ROTEAMENTO URBANO)")
    print("=" * largura_linha)

    print(
        f"\n[1] Estrutura do Grafo (Lista de Adjacência | "
        f"|V| = {grafo.num_vertices()}, |E| = {grafo.num_arestas()}, "
        f"Direcionado = {grafo.direcionado}):"
    )
    print(grafo.formatar_lista_adjacencia())

    resultado = dijkstra(grafo, origem=origem, rastrear_passos=True)

    print(f"\n[2] Execução Passo a Passo (Origem: {origem}):")
    for passo in resultado.passos:
        print(
            f"  Etapa {passo.etapa}: extraiu '{passo.vertice_atual}' "
            f"(distância definitiva = {_fmt_dist(passo.distancia_atual)})"
        )
        if not passo.relaxamentos:
            print("    -> Nenhum relaxamento melhorou distâncias existentes.")
        for rel in passo.relaxamentos:
            print(
                f"    -> Relaxou {passo.vertice_atual} -> {rel.destino} "
                f"(peso {_formatar_numero(rel.peso_aresta)}): "
                f"{_fmt_dist(rel.distancia_anterior)} -> {_fmt_dist(rel.nova_distancia)}"
            )

    print(f"\n[3] Tabela Final de Caminhos Mínimos a partir de '{origem}':")
    print(f"  {'Destino':<15} | {'Distância':<10} | Caminho Ótimo")
    print("  " + "-" * (largura_linha - 2))
    for vertice in grafo.vertices():
        dist = resultado.distancias[vertice]
        caminho = reconstruir_caminho(resultado.predecessores, origem, vertice)
        caminho_str = " -> ".join(caminho) if caminho else "(inalcançável)"
        print(f"  {vertice:<15} | {_fmt_dist(dist):<10} | {caminho_str}")

    caminho_aero = reconstruir_caminho(resultado.predecessores, origem, "Aeroporto")
    if caminho_aero:
        print(
            f"\n  Destaque: '{origem} -> Aeroporto' via {' -> '.join(caminho_aero)} "
            f"custa {_fmt_dist(resultado.distancias['Aeroporto'])} "
            "(vs. 15 km da via direta!)."
        )

    print("\n[4] Validação de Casos de Borda:")
    caminho_mesmo = reconstruir_caminho(resultado.predecessores, origem, origem)
    print(
        f"  • Origem == Destino ({origem} -> {origem}): "
        f"distância = {_fmt_dist(resultado.distancias[origem])}, caminho = {caminho_mesmo}"
    )

    caminho_ilha = reconstruir_caminho(resultado.predecessores, origem, "Ilha Isolada")
    print(
        f"  • Vértice desconexo ({origem} -> Ilha Isolada): "
        f"distância = {_fmt_dist(resultado.distancias['Ilha Isolada'])}, caminho = {caminho_ilha}"
    )

    try:
        grafo_teste = GrafoPonderado()
        grafo_teste.adicionar_aresta("A", "B", -3)
    except ValueError as erro:
        print(f"  • Peso negativo bloqueado corretamente: {erro}")

    print("=" * largura_linha)


def modo_interativo(grafo: GrafoPonderado) -> None:
    """Permite consultar rotas personalizadas entre quaisquer vértices do grafo."""
    print("\nModo interativo — vértices disponíveis:", ", ".join(grafo.vertices()))
    origem = input("Informe o vértice de origem: ").strip()
    destino = input("Informe o vértice de destino: ").strip()

    try:
        resultado = dijkstra(grafo, origem=origem)
        caminho = reconstruir_caminho(resultado.predecessores, origem, destino)
    except KeyError as erro:
        print(f"Erro: {erro}")
        return

    if not caminho:
        print(f"Não existe caminho de '{origem}' até '{destino}'.")
    else:
        print(
            f"Menor caminho: {' -> '.join(caminho)} "
            f"(custo total: {_fmt_dist(resultado.distancias[destino])})"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Demonstração do Algoritmo de Dijkstra sobre Lista de Adjacência."
    )
    parser.add_argument(
        "--interativo",
        action="store_true",
        help="Solicita origem e destino pelo teclado após a demonstração padrão.",
    )
    args = parser.parse_args()

    grafo = criar_grafo_urbano()
    exibir_demonstracao(grafo, origem="Centro")

    if args.interativo:
        modo_interativo(grafo)


if __name__ == "__main__":
    main()
