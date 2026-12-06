
# -*- coding: utf-8 -*-
# a_estrela.py — Fase 6: programa completo da busca A*.
# Rode com: python a_estrela.py
#
# f(n) = g(n) + h(n)
# g(n): distância real acumulada desde a origem.
# h(n): distância estimada até o objetivo.
# f(n): estimativa do custo total do caminho.

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: função auxiliar para apresentar a fronteira -----
def resumo_fronteira(fronteira):
    """Retorna um texto com as cidades e seus custos estimados."""

    return ', '.join(
        f'{cidade}({f})' for f, g, cidade, caminho in fronteira
    )


# ----- PASSO 3: implementar a busca A* completa -----
def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Retorna o caminho de menor custo ou None e infinito.

    Cada nó é representado por:
    (f, g, cidade, caminho)
    """

    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Calculando a melhor rota de {inicio} até {objetivo} ---')

    while fronteira:

        iteracao = iteracao + 1

        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(f'Etapa {iteracao}: analisando {cidade_atual} | '
                  f'Custo percorrido (g)={g_atual} km | '
                  f'Estimativa restante (h)={heuristica[cidade_atual]} km | '
                  f'Custo total estimado (f)={f_atual} km')

        # Verifica se o objetivo foi alcançado
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Evita expandir uma cidade já processada
        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        # Expande os vizinhos da cidade atual
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):

            if vizinho not in explorados:

                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

        if mostrar:
            fronteira.sort(key=lambda no: no[0])

            print('   Próximas opções em ordem de prioridade:',
                  resumo_fronteira(fronteira))

    return None, float('inf')


# ----- PASSO 4: criar o programa principal -----
def main():

    caminho, custo = busca_a_estrela(
        'Arad', 'Bucharest', mapa_romenia, heuristica_bucareste
    )

    print()
    print('--- Resultado da busca A* ---')

    if caminho:
        print('Rota de menor custo encontrada:', ' -> '.join(caminho))

        print(f'Distância real total: {custo} km '
              f'em {len(caminho) - 1} estradas percorridas')

    else:
        print('Não foi encontrada uma rota até o destino.')

    # Teste de regressão baseado no resultado do livro
    if caminho and custo == 418 and len(caminho) - 1 == 4:
        print('Conferido: igual ao livro (418 km, 4 passos).')

    else:
        print('ATENÇÃO: o resultado está diferente do esperado no livro.')

    print()
    print('--- Verificação de rotas com diferentes pontos de partida ---')

    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:

        caminho, custo = busca_a_estrela(
            origem, 'Bucharest',
            mapa_romenia, heuristica_bucareste,
            mostrar=False
        )

        print(f'Origem: {origem:<10} | Distância: {custo:>4} km | '
              f'Rota: {" -> ".join(caminho)}')


# ----- PASSO 5: executar o programa principal -----
if __name__ == '__main__':
    main()
