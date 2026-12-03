import random
from config import FRUTAS, NIVEIS


def gerar_tabuleiro(tamanho):
    if tamanho not in NIVEIS.values():
        raise ValueError('Tamanho de tabuleiro inválido')
    frutas = random.sample(FRUTAS, tamanho * tamanho // 2)
    cartas = frutas * 2
    random.shuffle(cartas)# Mistura as cartas para que a posição de cada fruta seja aleatória no repete
    # Cada posição tem um dicionário independente, inclusive os dois membros do par.
    return [[{'fruta': cartas[linha * tamanho + coluna], 'revelada': False,
              'encontrada': False} for coluna in range(tamanho)]
            for linha in range(tamanho)]
###
def obter_carta(tabuleiro, posicao):
    linha, coluna = posicao
    return tabuleiro[linha][coluna]
