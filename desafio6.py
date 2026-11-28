
from a_estrela import busca_a_estrela
from mapa import mapa_romenia, heuristica_bucareste


# ----- DESAFIO 1: utilizar heurística igual a zero -----

h_zero = {c: 0 for c in mapa_romenia}

print('--- Busca utilizando heurística igual a zero ---')

caminho, custo = busca_a_estrela(
    'Arad', 'Bucharest',
    mapa_romenia, h_zero
)

print()
print('Rota encontrada:', ' -> '.join(caminho))
print('Distância total:', custo, 'km')


# ----- DESAFIO 2: testar outras cidades -----

print()
print('--- Testando novos pontos de partida ---')

for origem in ['Lugoj', 'Mehadia', 'Eforie']:

    caminho, custo = busca_a_estrela(
        origem, 'Bucharest',
        mapa_romenia, heuristica_bucareste,
        mostrar=False
    )

    print(f'Origem: {origem:<10} | Distância: {custo:>4} km | '
          f'Rota: {" -> ".join(caminho)}')
