import pygame
from config import (ASSETS, WIDTH, HEIGHT, FRUTAS, FUNDO, VERDE, ROXO_CARTA,
                    TEXTO, SECUNDARIO, BRANCO, ACERTO, ROXO, NIVEIS)
from jogo import tempo_decorrido
from ranking import melhores

FONTES = {}
IMAGENS = {}


def fonte(tamanho, negrito=False):
    chave = (tamanho, negrito)
    if chave not in FONTES:
        FONTES[chave] = pygame.font.SysFont('arial', tamanho, bold=negrito)
    return FONTES[chave]


def texto(tela, conteudo, x, y, tamanho=22, cor=TEXTO, centro=False, negrito=False):
    imagem = fonte(tamanho, negrito).render(str(conteudo), True, cor)
    ret = imagem.get_rect(center=(x, y)) if centro else imagem.get_rect(topleft=(x, y))
    tela.blit(imagem, ret)


def painel(tela, ret, cor=BRANCO, raio=14, borda=None):
    pygame.draw.rect(tela, cor, ret, border_radius=raio)
    if borda:
        pygame.draw.rect(tela, borda, ret, width=2, border_radius=raio)


def botao(tela, ret, rotulo, ativo=True, principal=True):
    mouse = pygame.mouse.get_pos()
    cor = VERDE if principal else BRANCO
    if ativo and ret.collidepoint(mouse):
        cor = (46, 126, 77) if principal else (228, 239, 220)
    if not ativo:
        cor = (198, 207, 191)
    painel(tela, ret, cor, borda=None if principal else VERDE)
    texto(tela, rotulo, *ret.center, 21, BRANCO if principal else VERDE, True, True)


def carregar_imagens():
    for indice, fruta in enumerate(FRUTAS):
        try:
            IMAGENS[fruta] = pygame.image.load(str(ASSETS / 'frutas' / f'{indice:02}.png')).convert_alpha()
        except (pygame.error, OSError):
            continue


def desenhar_fruta(tela, fruta, centro, tamanho):
    original = IMAGENS.get(fruta)
    if original:
        chave = (fruta, tamanho)
        if chave not in IMAGENS:
            IMAGENS[chave] = pygame.transform.smoothscale(original, (tamanho, tamanho))
        imagem = IMAGENS[chave]
        tela.blit(imagem, imagem.get_rect(center=centro))
    else:
        pygame.draw.circle(tela, ROXO, centro, max(5, tamanho // 3))
        texto(tela, fruta[0], *centro, max(12, tamanho // 2), BRANCO, True, True)


def formatar_tempo(segundos):
    return f'{segundos // 60:02d}:{segundos % 60:02d}'


def cabecalho(tela, mudo):
    tela.fill(FUNDO)
    texto(tela, 'Fruturando', 38, 24, 26, VERDE, negrito=True)
    texto(tela, 'JOGO DA MEMÓRIA', 40, 57, 12, SECUNDARIO)
    botao(tela, pygame.Rect(850, 26, 112, 44), 'Som: ' + ('OFF' if mudo else 'ON'), principal=False)
    pygame.draw.line(tela, (215, 226, 207), (38, 85), (962, 85), 1)


SOM = pygame.Rect(850, 26, 112, 44)
VOLTAR = pygame.Rect(38, 99, 116, 42)
MENU_NIVEIS = {nivel: pygame.Rect(220, 365 + i * 69, 560, 59)
               for i, nivel in enumerate(NIVEIS)}
INICIAR = pygame.Rect(220, 585, 560, 56)
VER_RANKING = pygame.Rect(220, 655, 270, 48)
SAIR = pygame.Rect(510, 655, 270, 48)
REINICIAR = pygame.Rect(850, 99, 112, 42)
SALVAR = pygame.Rect(275, 551, 450, 50)
NOVAMENTE = pygame.Rect(275, 618, 450, 50)
MENU_VITORIA = pygame.Rect(275, 682, 450, 48)
RANK_NIVEIS = {nivel: pygame.Rect(190 + i * 210, 162, 200, 45) for i, nivel in enumerate(NIVEIS)}


def desenhar_menu(tela, nivel, mudo):
    cabecalho(tela, mudo)
    for i, fruta in enumerate(('Melancia', 'Morango', 'ROXO')):
        ret = pygame.Rect(383 + i * 80, 112 + (i % 2) * -10, 74, 100)
        painel(tela, ret, BRANCO, borda=(215, 226, 207))
        desenhar_fruta(tela, fruta, (ret.centerx, ret.centery - 5), 65)
    texto(tela, 'Fruturando', WIDTH // 2, 248, 52, VERDE, True, True)
    texto(tela, 'Encontre todos os pares.', WIDTH // 2, 306, 23, SECUNDARIO, True)
    texto(tela, 'Escolha a dificuldade', WIDTH // 2, 343, 19, TEXTO, True, True)
    for nome, ret in MENU_NIVEIS.items():
        n = NIVEIS[nome]
        selecionado = nome == nivel
        painel(tela, ret, (230, 240, 220) if selecionado else BRANCO,
               borda=VERDE if selecionado else (214, 225, 207))
        texto(tela, f'{n} × {n}', ret.x + 48, ret.centery, 25, VERDE, True, True)
        texto(tela, nome, ret.x + 110, ret.y + 8, 22, TEXTO, negrito=True)
        texto(tela, f'{n*n} cartas / {n*n//2} pares', ret.x + 110, ret.y + 34, 15, SECUNDARIO)
        pygame.draw.circle(tela, VERDE, (ret.right - 29, ret.centery), 10, 2)
        if selecionado:
            pygame.draw.circle(tela, VERDE, (ret.right - 29, ret.centery), 5)
    botao(tela, INICIAR, 'Iniciar partida')
    botao(tela, VER_RANKING, 'Ranking', principal=False)
    botao(tela, SAIR, 'Sair', principal=False)
    texto(tela, 'Selecione duas cartas por vez para encontrar frutas iguais.', WIDTH // 2, 750, 16, SECUNDARIO, True)
#Tabuleiro 
def retangulos_tabuleiro(n):
    area = pygame.Rect(180, 237, 640, 530)
    espaco = 8 if n == 8 else 10
    lado = min((area.width - (n - 1) * espaco) // n,
               (area.height - (n - 1) * espaco) // n)
    largura = n * lado + (n - 1) * espaco
    x = area.centerx - largura // 2
    y = area.centery - largura // 2
    return [[pygame.Rect(x + c * (lado + espaco), y + l * (lado + espaco), lado, lado)
             for c in range(n)] for l in range(n)]
def posicao_clique(n, ponto):
    for l, linha in enumerate(retangulos_tabuleiro(n)):
        for c, ret in enumerate(linha):
            if ret.collidepoint(ponto):
             return l, c
    return None
def desenhar_jogo(tela, jogo, agora, mudo):
    cabecalho(tela, mudo)
    botao(tela, VOLTAR, 'Menu', principal=False)
    botao(tela, REINICIAR, 'Reiniciar', principal=False)
    texto(tela, f'{jogo["nivel"]} • {jogo["tamanho"]} × {jogo["tamanho"]}', WIDTH // 2, 120, 23, VERDE, True, True)
    total = jogo['tamanho'] ** 2 // 2
    dados = [('TEMPO', formatar_tempo(tempo_decorrido(jogo, agora))),
             ('TENTATIVAS', jogo['tentativas']), ('PARES', f'{jogo["acertos"]}/{total}')]
    for i, (titulo, valor) in enumerate(dados):
        ret = pygame.Rect(180 + i * 217, 151, 206, 65)
        painel(tela, ret)
        texto(tela, titulo, ret.centerx, ret.y + 14, 13, SECUNDARIO, True, True)
        texto(tela, valor, ret.centerx, ret.y + 41, 27, VERDE, True, True)
    painel(tela, pygame.Rect(180, 224, 640, 6), (218, 230, 207), 3)
    progresso = int(640 * jogo['acertos'] / total)
    if progresso:
        painel(tela, pygame.Rect(180, 224, progresso, 6), VERDE, 3)
    retangulos = retangulos_tabuleiro(jogo['tamanho'])
    for l, linha in enumerate(jogo['tabuleiro']):
        for c, carta in enumerate(linha):
            ret = retangulos[l][c]
            lado = ret.width
            if carta['revelada'] or carta['encontrada']:
                painel(tela, ret, ACERTO if carta['encontrada'] else BRANCO, 8,
                       (130, 182, 91) if carta['encontrada'] else ROXO)
                desenhar_fruta(tela, carta['fruta'], (ret.centerx, ret.y + int(lado * .40)), int(lado * .67))
                tamanho = max(10, min(20, lado // 6))
                while tamanho > 8 and fonte(tamanho, True).size(carta['fruta'])[0] > lado - 4:
                    tamanho -= 1
                texto(tela, carta['fruta'], ret.centerx, ret.y + int(lado * .82), tamanho, TEXTO, True, True)
            else:
                cor = (61, 135, 83) if ret.collidepoint(pygame.mouse.get_pos()) and jogo['ocultar_em'] is None else ROXO_CARTA
                painel(tela, ret, cor, 8, VERDE)
                texto(tela, '?', *ret.center, max(20, lado // 2), (190, 222, 180), True, True)
    texto(tela, 'Encontre todas as frutas iguais!', WIDTH // 2, 785, 15, SECUNDARIO, True)


def desenhar_vitoria(tela, jogo, nome, salvo, mudo, mensagem):
    cabecalho(tela, mudo)
    pygame.draw.circle(tela, ACERTO, (500, 165), 51)
    texto(tela, '✓', 500, 165, 55, VERDE, True, True)
    texto(tela, 'Parabéns!', 500, 239, 49, VERDE, True, True)
    texto(tela, 'Você encontrou todos os pares de frutas!', 500, 295, 24, SECUNDARIO, True)
    painel(tela, pygame.Rect(275, 325, 450, 160))
    valores = [('Dificuldade', jogo['nivel']), ('Tempo final', formatar_tempo(tempo_decorrido(jogo, jogo['fim']))),
               ('Tentativas', jogo['tentativas']), ('Pares encontrados', jogo['acertos'])]
    for i, (rotulo, valor) in enumerate(valores):
        y = 338 + i * 36
        texto(tela, rotulo, 292, y, 18, SECUNDARIO)
        texto(tela, valor, 625, y + 11, 20, TEXTO, True, True)
    entrada = pygame.Rect(275, 499, 450, 43)
    painel(tela, entrada, BRANCO, borda=VERDE)
    texto(tela, nome or 'Digite seu nome', 288, 510, 20, TEXTO if nome else SECUNDARIO)
    botao(tela, SALVAR, 'Resultado salvo' if salvo else 'Salvar no ranking', not salvo)
    if mensagem:
        texto(tela, mensagem, 500, 608, 13, SECUNDARIO, True)
    botao(tela, NOVAMENTE, 'Jogar novamente')
    botao(tela, MENU_VITORIA, 'Voltar ao menu', principal=False)


def desenhar_ranking(tela, registros, nivel, mudo):
    cabecalho(tela, mudo)
    botao(tela, VOLTAR, 'Menu', principal=False)
    texto(tela, 'Hall da fama', 500, 125, 32, VERDE, True, True)
    for nome, ret in RANK_NIVEIS.items():
        botao(tela, ret, nome, principal=nome == nivel)
    painel(tela, pygame.Rect(150, 230, 700, 500))
    for titulo, x in [('POS.', 178), ('JOGADOR', 260), ('TENTATIVAS', 580), ('TEMPO', 737)]:
        texto(tela, titulo, x, 252, 15, SECUNDARIO, negrito=True)
    for i, r in enumerate(melhores(registros, nivel)):
        y = 294 + i * 40
        if i % 2 == 0:
            painel(tela, pygame.Rect(164, y - 5, 672, 35), (239, 245, 232), 5)
        texto(tela, f'{i+1:02}', 180, y, 19, VERDE, negrito=True)
        texto(tela, r['nome'][:24], 260, y, 19)
        texto(tela, r['tentativas'], 619, y + 11, 19, TEXTO, True)
        texto(tela, formatar_tempo(r['tempo']), 766, y + 11, 19, TEXTO, True)
    if not melhores(registros, nivel):
        texto(tela, 'Nenhuma partida registrada neste nível.', 500, 440, 21, SECUNDARIO, True)
    texto(tela, 'Menos tentativas primeiro. Menor tempo como desempate.', 500, 759, 16, SECUNDARIO, True)
