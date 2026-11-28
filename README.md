# astar-romenia

# Busca A* — Mapa da Romênia

Projeto acadêmico desenvolvido na disciplina de Engenharia de Software, com o objetivo de estudar e implementar o algoritmo de busca A* utilizando Python.

O projeto é baseado no problema de navegação entre cidades da Romênia apresentado no capítulo 3 do livro Inteligência Artificial, de Russell e Norvig.

**Aluno:** [Seu nome]

## Objetivo

Encontrar o caminho de menor custo entre Arad e Bucareste, utilizando a distância real das estradas e a estimativa da distância restante até o destino.

O algoritmo utiliza a fórmula:

**f(n) = g(n) + h(n)**

- g(n): custo real acumulado do caminho.
- h(n): distância estimada até o destino.
- f(n): estimativa do custo total do percurso.

## Tecnologias utilizadas

- Python 3
- Git
- GitHub

## Etapas do desenvolvimento

| Arquivo | Descrição |
|---|---|
| mapa.py | Dados das cidades, estradas e heurísticas |
| fase1_explorar.py | Exploração das estruturas de dados |
| fase2_caminhos.py | Cálculo dos custos dos caminhos |
| fase3_fronteira.py | Criação de nós e ordenação da fronteira |
| fase4_expandir.py | Expansão de nós e controle de cidades exploradas |
| fase5_busca.py | Implementação do algoritmo A* |
| a_estrela.py | Versão completa do programa |

## Como executar

No terminal, dentro da pasta do projeto, execute:

`python a_estrela.py`

Não é necessário instalar bibliotecas externas.

## Resultado esperado

Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest

- Distância total: 418 km.
- Quantidade de estradas percorridas: 4.

O resultado corresponde ao caminho de menor custo apresentado no livro utilizado como referência.

## Referência

RUSSELL, S.; NORVIG, P. Inteligência Artificial. 3. ed. Rio de Janeiro: Elsevier, 2013.
