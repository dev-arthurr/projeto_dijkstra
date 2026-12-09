"""Testes automatizados para GrafoPonderado e Algoritmo de Dijkstra."""

import math
import unittest

from dijkstra import dijkstra, reconstruir_caminho
from grafo import GrafoPonderado
from main import criar_grafo_urbano


class TestDijkstra(unittest.TestCase):
    """Cobre cenários normais, grafos direcionados e casos de borda."""

    def test_caminho_otimo_grafo_urbano(self) -> None:
        grafo = criar_grafo_urbano()
        resultado = dijkstra(grafo, "Centro")

        self.assertEqual(resultado.distancias["Aeroporto"], 10.0)
        self.assertEqual(
            reconstruir_caminho(resultado.predecessores, "Centro", "Aeroporto"),
            ["Centro", "Hospital", "Campus", "Shopping", "Parque", "Aeroporto"],
        )
        self.assertEqual(resultado.distancias["Rodoviaria"], 7.0)
        self.assertEqual(
            reconstruir_caminho(resultado.predecessores, "Centro", "Rodoviaria"),
            ["Centro", "Hospital", "Rodoviaria"],
        )

    def test_grafo_direcionado(self) -> None:
        grafo = GrafoPonderado(direcionado=True)
        grafo.adicionar_aresta("A", "B", 2)
        grafo.adicionar_aresta("B", "C", 3)
        grafo.adicionar_aresta("C", "A", 1)

        res_a = dijkstra(grafo, "A")
        self.assertEqual(res_a.distancias["C"], 5.0)
        self.assertEqual(reconstruir_caminho(res_a.predecessores, "A", "C"), ["A", "B", "C"])

        res_c = dijkstra(grafo, "C")
        self.assertEqual(res_c.distancias["B"], 3.0)
        self.assertEqual(reconstruir_caminho(res_c.predecessores, "C", "B"), ["C", "A", "B"])

    def test_vertice_desconexo_inalcancavel(self) -> None:
        grafo = criar_grafo_urbano()
        resultado = dijkstra(grafo, "Centro")

        self.assertTrue(math.isinf(resultado.distancias["Ilha Isolada"]))
        self.assertEqual(
            reconstruir_caminho(resultado.predecessores, "Centro", "Ilha Isolada"),
            [],
        )

    def test_origem_igual_ao_destino(self) -> None:
        grafo = criar_grafo_urbano()
        resultado = dijkstra(grafo, "Centro")

        self.assertEqual(resultado.distancias["Centro"], 0.0)
        self.assertEqual(
            reconstruir_caminho(resultado.predecessores, "Centro", "Centro"),
            ["Centro"],
        )

    def test_peso_negativo_lanca_erro(self) -> None:
        grafo = GrafoPonderado()
        with self.assertRaises(ValueError):
            grafo.adicionar_aresta("A", "B", -1.5)

    def test_vertice_inexistente_lanca_erro(self) -> None:
        grafo = criar_grafo_urbano()
        with self.assertRaises(KeyError):
            dijkstra(grafo, "Desconhecido")

        resultado = dijkstra(grafo, "Centro")
        with self.assertRaises(KeyError):
            reconstruir_caminho(resultado.predecessores, "Centro", "Desconhecido")

    def test_caminhos_de_custo_igual(self) -> None:
        grafo = GrafoPonderado()
        grafo.adicionar_aresta("Inicio", "Rota1", 5)
        grafo.adicionar_aresta("Rota1", "Fim", 5)
        grafo.adicionar_aresta("Inicio", "Rota2", 3)
        grafo.adicionar_aresta("Rota2", "Fim", 7)

        resultado = dijkstra(grafo, "Inicio")
        caminho = reconstruir_caminho(resultado.predecessores, "Inicio", "Fim")

        self.assertEqual(resultado.distancias["Fim"], 10.0)
        self.assertEqual(len(caminho), 3)
        self.assertEqual(caminho[0], "Inicio")
        self.assertEqual(caminho[-1], "Fim")


if __name__ == "__main__":
    unittest.main()
