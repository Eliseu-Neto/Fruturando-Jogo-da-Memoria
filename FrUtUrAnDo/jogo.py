from config import INTERVALO, NIVEIS
from tabuleiro import gerar_tabuleiro, obter_carta


def iniciar_jogo(nivel, agora):
    tamanho = NIVEIS[nivel]
    return {'nivel': nivel, 'tamanho': tamanho, 'tabuleiro': gerar_tabuleiro(tamanho),
            'selecionadas': [], 'ocultar_em': None, 'tentativas': 0,
            'acertos': 0, 'inicio': agora, 'fim': None}


def verificar_vitoria(jogo):
    return jogo['acertos'] == jogo['tamanho'] ** 2 // 2


def revelar_carta(jogo, posicao, agora):
    """Retorna o resultado do clique para a interface e para o áudio."""
    if jogo['fim'] is not None or jogo['ocultar_em'] is not None:
        return 'ignorado'
    linha, coluna = posicao
    if not (0 <= linha < jogo['tamanho'] and 0 <= coluna < jogo['tamanho']):
        return 'ignorado'
    carta = obter_carta(jogo['tabuleiro'], posicao)
    if carta['revelada'] or carta['encontrada']:
        return 'ignorado'
    carta['revelada'] = True
    jogo['selecionadas'].append(posicao)
    if len(jogo['selecionadas']) == 1:
        return 'clique'

    jogo['tentativas'] += 1
    primeira, segunda = [obter_carta(jogo['tabuleiro'], p) for p in jogo['selecionadas']]
    if primeira['fruta'] == segunda['fruta']:
        primeira['encontrada'] = segunda['encontrada'] = True
        jogo['acertos'] += 1
        jogo['selecionadas'].clear()
        if verificar_vitoria(jogo):
            jogo['fim'] = agora
            return 'vitoria'
        return 'acerto'

    # O relógio permite ocultar as cartas sem bloquear eventos ou desenhos.
    jogo['ocultar_em'] = agora + INTERVALO
    return 'erro'


def atualizar_jogo(jogo, agora):
    if jogo['ocultar_em'] is not None and agora >= jogo['ocultar_em']:
        for posicao in jogo['selecionadas']:
            obter_carta(jogo['tabuleiro'], posicao)['revelada'] = False
        jogo['selecionadas'].clear()
        jogo['ocultar_em'] = None


def tempo_decorrido(jogo, agora):
    fim = jogo['fim'] if jogo['fim'] is not None else agora
    return max(0, (fim - jogo['inicio']) // 1000)
