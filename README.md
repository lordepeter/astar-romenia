
# Busca A* — Mapa da Romênia

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-Controle_de_Versão-orange?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repositório-black?logo=github)
![Testes](https://img.shields.io/badge/Testes-unittest-blue)

Projeto desenvolvido na disciplina de Engenharia de Software, com o objetivo de estudar e implementar o algoritmo de busca A* utilizando a linguagem Python.

O trabalho foi desenvolvido em etapas, partindo da representação das cidades e estradas até a implementação completa do algoritmo, incluindo desafios complementares e testes automatizados.

**Aluno:** Pedro Vieira Lima

---

## Sobre o projeto

O projeto é baseado no problema clássico de navegação entre cidades da Romênia, apresentado no livro *Inteligência Artificial*, de Stuart Russell e Peter Norvig.

O principal objetivo é encontrar o caminho de menor custo entre a cidade de Arad e Bucareste, considerando as distâncias das estradas e uma estimativa da distância restante até o destino.

Além da implementação do algoritmo, o projeto também busca colocar em prática conceitos de Engenharia de Software, como organização de código, modularização, controle de versão, documentação e testes.

## Tecnologias utilizadas

- Python 3 — desenvolvimento do algoritmo.
- Git — controle de versão e histórico de alterações.
- GitHub — armazenamento e organização do projeto.
- Unittest — criação e execução dos testes unitários.
- Markdown — elaboração da documentação.
- Mermaid — representação visual do funcionamento do algoritmo.

## Como funciona o algoritmo A*?

O A* é um algoritmo de busca que utiliza tanto o custo já percorrido quanto uma estimativa do custo restante para escolher qual caminho deve analisar primeiro.

Sua função de avaliação é representada por:

$$f(n) = g(n) + h(n)$$

| Valor | Significado |
|---|---|
| g(n) | Distância real percorrida desde a origem. |
| h(n) | Estimativa da distância restante até o destino. |
| f(n) | Estimativa do custo total do caminho. |

Neste projeto, a heurística utilizada corresponde à distância em linha reta de cada cidade até Bucareste.

O algoritmo organiza os possíveis caminhos em uma estrutura chamada fronteira, priorizando aqueles que possuem o menor valor de f(n).

Também é utilizado um conjunto de cidades exploradas para evitar que o programa processe repetidamente cidades que já foram visitadas pela busca.

### Representação dos dados

As cidades e suas respectivas estradas são armazenadas em um dicionário Python.

Exemplo:

```python
'Arad': [
    ('Zerind', 75),
    ('Sibiu', 140),
    ('Timisoara', 118)
]
```

Nesse exemplo, Arad possui três cidades vizinhas, cada uma acompanhada da distância da estrada que as conecta.

Cada nó da busca é representado por uma tupla:

```python
(393, 140, 'Sibiu', ['Arad', 'Sibiu'])
```

Essa tupla contém, respectivamente:

- Custo total estimado.
- Custo real acumulado.
- Cidade atual.
- Caminho percorrido até o momento.

## Fluxograma do algoritmo

O fluxograma abaixo representa as principais etapas realizadas durante a busca.

```mermaid
flowchart TD
    A[Iniciar busca] --> B[Criar fronteira e conjunto de explorados]
    B --> C{A fronteira está vazia?}
    C -->|Sim| D[Nenhum caminho encontrado]
    C -->|Não| E[Ordenar fronteira pelo menor f]
    E --> F[Retirar primeiro nó]
    F --> G{Chegou ao destino?}
    G -->|Sim| H[Retornar caminho e custo]
    G -->|Não| I{Cidade já explorada?}
    I -->|Sim| C
    I -->|Não| J[Adicionar cidade aos explorados]
    J --> K[Gerar nós dos vizinhos]
    K --> L[Adicionar novos nós à fronteira]
    L --> C
```

## Estrutura do projeto

```text
astar-romenia/
│
├── mapa.py
├── fase1_explorar.py
├── fase2_caminhos.py
├── fase3_fronteira.py
├── fase4_expandir.py
├── fase5_busca.py
├── a_estrela.py
│
├── desafio1.py
├── desafio2.py
├── desafio3.py
├── desafio4.py
├── desafio5.py
├── desafio6.py
│
├── test_a_estrela.py
├── .gitignore
└── README.md
```

O projeto foi dividido em diferentes arquivos para facilitar a compreensão de cada etapa do desenvolvimento.

## Etapas do desenvolvimento

| Fase | Arquivo | Descrição |
|---|---|---|
| 1 | `fase1_explorar.py` | Exploração das cidades, estradas e estruturas de dados. |
| 2 | `fase2_caminhos.py` | Criação de funções para calcular custos e valores de g, h e f. |
| 3 | `fase3_fronteira.py` | Criação dos nós e ordenação da fronteira. |
| 4 | `fase4_expandir.py` | Implementação da expansão e controle das cidades exploradas. |
| 5 | `fase5_busca.py` | Implementação da busca A* de maneira automática. |
| 6 | `a_estrela.py` | Versão completa do algoritmo, com exibição das etapas e validação dos resultados. |

Durante cada fase, também foram realizados desafios complementares para testar diferentes comportamentos do algoritmo e aprofundar os conceitos apresentados no roteiro.

## Como executar o projeto

### 1. Pré-requisitos

É necessário possuir o Python 3 instalado no computador.

O projeto utiliza apenas bibliotecas nativas do Python, portanto não é necessário instalar dependências externas.

### 2. Clonar o repositório

```bash
git clone https://github.com/lordepeter/astar-romenia.git
cd astar-romenia
```

### 3. Executar o programa principal

```bash
python a_estrela.py
```

Também é possível executar individualmente cada fase do desenvolvimento.

Por exemplo:

```bash
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
```

## Resultados e discussões

O principal resultado esperado é o caminho de menor custo entre Arad e Bucareste.

A rota encontrada pelo algoritmo é:

```mermaid
flowchart LR
    A[Arad] -->|140 km| B[Sibiu]
    B -->|80 km| C[Rimnicu Vilcea]
    C -->|97 km| D[Pitesti]
    D -->|101 km| E[Bucharest]
```

| Informação | Resultado |
|---|---|
| Cidade de origem | Arad |
| Cidade de destino | Bucharest |
| Distância total | 418 km |
| Cidades no caminho | 5 |
| Estradas percorridas | 4 |

O resultado corresponde ao apresentado no livro utilizado como referência.

### Etapas da busca

Durante a execução, o algoritmo analisa as cidades de acordo com seus custos reais e estimados.

| Cidade analisada | g(n) | h(n) | f(n) |
|---|---:|---:|---:|
| Arad | 0 | 366 | 366 |
| Sibiu | 140 | 253 | 393 |
| Rimnicu Vilcea | 220 | 193 | 413 |
| Fagaras | 239 | 176 | 415 |
| Pitesti | 317 | 100 | 417 |
| Bucharest | 418 | 0 | 418 |

Um ponto interessante é que Fagaras também é analisada durante a busca, mesmo não fazendo parte do caminho final.

Isso demonstra que o algoritmo pode considerar diferentes possibilidades antes de decidir qual caminho apresenta o menor custo.

### Comparação entre estratégias de busca

Durante os desafios, foram estudadas diferentes maneiras de selecionar os próximos nós.

| Estratégia | Critério de seleção | Custo esperado |
|---|---|---:|
| Busca A* | g(n) + h(n) | 418 km |
| Busca gulosa | h(n) | 450 km |
| Busca de custo uniforme | g(n) | 418 km |

A busca gulosa considera apenas a estimativa da distância restante, ignorando o custo que já foi percorrido. Por isso, nesse exemplo, ela pode encontrar um caminho mais caro.

Já a busca de custo uniforme considera apenas o custo real acumulado. Ela também encontra o caminho de menor custo, mas não utiliza informações sobre a proximidade do destino.

O A* combina essas duas informações, permitindo uma busca mais direcionada.

### Outras cidades de origem

O programa também permite testar diferentes cidades de partida, mantendo Bucareste como destino.

| Origem | Destino | Distância esperada |
|---|---|---:|
| Arad | Bucharest | 418 km |
| Timisoara | Bucharest | 536 km |
| Oradea | Bucharest | 429 km |
| Craiova | Bucharest | 239 km |
| Iasi | Bucharest | 319 km |

Esses exemplos ajudam a demonstrar que a função de busca pode ser reutilizada sem a necessidade de modificar sua implementação.

## Testes automatizados

Além dos testes realizados durante as fases do desenvolvimento, foi criado um arquivo de testes unitários utilizando a biblioteca `unittest`.

Os testes têm como objetivo verificar se o algoritmo continua funcionando corretamente, mesmo após possíveis alterações no projeto.

| Teste | Objetivo |
|---|---|
| Rota principal | Verificar o caminho de 418 km. |
| Número de estradas | Confirmar os quatro passos da rota principal. |
| Origem igual ao destino | Verificar se o custo retornado é zero. |
| Diferentes origens | Conferir os custos de outras rotas. |
| Heurística zero | Verificar o comportamento sem estimativa de distância. |
| Destino inacessível | Verificar o comportamento quando não existe uma rota. |
| Resumo da fronteira | Conferir a formatação das informações apresentadas. |

### Executando os testes

```bash
python -m unittest discover -v
```

O resultado esperado é a aprovação dos sete métodos de teste implementados.

A utilização de testes automatizados facilita a identificação de erros e permite verificar se novas alterações prejudicaram funcionalidades que já estavam funcionando.

## Controle de versão e organização

Durante o desenvolvimento, foi utilizado o Git para registrar as alterações realizadas em cada etapa do projeto.

Os commits foram organizados de acordo com as funcionalidades implementadas, correções realizadas e desafios desenvolvidos.

Também foram utilizadas branches para realizar melhorias de maneira independente, sem modificar diretamente a versão principal.

### Branches do projeto

| Branch | Finalidade |
|---|---|
| `main` | Versão principal do projeto. |
| `fix/nome-arquivo-final` | Correção do nome do programa principal. |
| `test/testes-automatizados` | Implementação dos testes unitários. |
| `docs/documentacao` | Melhoria da documentação do projeto. |

### Fluxo de desenvolvimento

```mermaid
flowchart LR
    A[Criar branch] --> B[Realizar alterações]
    B --> C[Registrar commits]
    C --> D[Abrir Pull Request]
    D --> E[Revisar alterações]
    E --> F[Integrar à main]
```

A utilização de branches e pull requests permitiu organizar as melhorias de forma separada, mantendo um histórico das alterações realizadas.

### Organização dos commits

Foram utilizados prefixos para facilitar a identificação do objetivo de cada commit.

| Prefixo | Finalidade |
|---|---|
| `feat` | Implementação de funcionalidades. |
| `fix` | Correção de problemas. |
| `test` | Criação ou alteração de testes. |
| `docs` | Alterações na documentação. |

## Possíveis melhorias futuras

Apesar de o projeto atender ao objetivo principal, existem algumas funcionalidades que poderiam ser desenvolvidas futuramente:

- Permitir que o usuário escolha a cidade de origem pelo terminal.
- Implementar uma interface gráfica para visualizar as rotas.
- Representar visualmente as cidades e estradas do mapa.
- Comparar o desempenho de diferentes algoritmos de busca.
- Utilizar uma fila de prioridade para melhorar a organização da fronteira.
- Adaptar o algoritmo para outros mapas e destinos.

## Conclusão

O desenvolvimento deste projeto permitiu compreender melhor o funcionamento do algoritmo A* e a importância da utilização de heurísticas na resolução de problemas de busca.

A divisão do trabalho em fases facilitou o aprendizado, permitindo entender cada parte do algoritmo antes de chegar à sua implementação completa.

Além dos conhecimentos relacionados à programação em Python, o projeto também possibilitou praticar conceitos de Engenharia de Software, como modularização, documentação, testes unitários, controle de versão e utilização de branches e pull requests.

## Referência

RUSSELL, Stuart; NORVIG, Peter. Inteligência Artificial. 3. ed. Rio de Janeiro: Elsevier, 2013.

---

Projeto acadêmico desenvolvido para a disciplina de Engenharia de Software.
