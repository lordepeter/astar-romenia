
import unittest

from a_estrela import busca_a_estrela, resumo_fronteira
from mapa import mapa_romenia, heuristica_bucareste


class TesteBuscaAEstrela(unittest.TestCase):

    def buscar(self, origem, destino, grafo=mapa_romenia,
               heuristica=heuristica_bucareste):
        return busca_a_estrela(
            origem, destino, grafo, heuristica, mostrar=False
        )

    def test_rota_principal(self):
        caminho, custo = self.buscar('Arad', 'Bucharest')

        self.assertEqual(custo, 418)
        self.assertEqual(
            caminho,
            ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']
        )

    def test_numero_de_estradas(self):
        caminho, custo = self.buscar('Arad', 'Bucharest')

        self.assertEqual(len(caminho) - 1, 4)

    def test_origem_igual_ao_destino(self):
        caminho, custo = self.buscar('Arad', 'Arad')

        self.assertEqual(caminho, ['Arad'])
        self.assertEqual(custo, 0)

    def test_outras_cidades_de_origem(self):
        resultados = {
            'Timisoara': 536,
            'Oradea': 429,
            'Craiova': 239,
            'Iasi': 319,
        }

        for origem, custo_esperado in resultados.items():
            with self.subTest(origem=origem):
                caminho, custo = self.buscar(origem, 'Bucharest')
                self.assertEqual(custo, custo_esperado)
                self.assertEqual(caminho[0], origem)
                self.assertEqual(caminho[-1], 'Bucharest')

    def test_heuristica_zero(self):
        h_zero = {cidade: 0 for cidade in mapa_romenia}

        caminho, custo = self.buscar(
            'Arad', 'Bucharest', heuristica=h_zero
        )

        self.assertEqual(custo, 418)

    def test_destino_inacessivel(self):
        grafo = {
            'Arad': [('Sibiu', 140)],
            'Sibiu': [('Arad', 140)],
            'Bucharest': [],
        }

        heuristica = {
            'Arad': 366,
            'Sibiu': 253,
            'Bucharest': 0,
        }

        caminho, custo = self.buscar(
            'Arad', 'Bucharest', grafo, heuristica
        )

        self.assertIsNone(caminho)
        self.assertEqual(custo, float('inf'))

    def test_resumo_da_fronteira(self):
        fronteira = [
            (393, 140, 'Sibiu', ['Arad', 'Sibiu']),
            (447, 118, 'Timisoara', ['Arad', 'Timisoara']),
        ]

        resultado = resumo_fronteira(fronteira)

        self.assertEqual(resultado, 'Sibiu(393), Timisoara(447)')


if __name__ == '__main__':
    unittest.main()
