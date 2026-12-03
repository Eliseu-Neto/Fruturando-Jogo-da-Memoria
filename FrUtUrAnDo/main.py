import pygame
from config import WIDTH, HEIGHT, FPS
from jogo import iniciar_jogo, revelar_carta, atualizar_jogo, tempo_decorrido
from audio import carregar_audio, tocar, alternar_mudo
from ranking import carregar_ranking, salvar_resultado
from interface import (carregar_imagens, desenhar_menu, desenhar_jogo, desenhar_vitoria,
                       desenhar_ranking, posicao_clique, SOM, VOLTAR, MENU_NIVEIS,
                       INICIAR, VER_RANKING, SAIR, REINICIAR, SALVAR, NOVAMENTE,
                       MENU_VITORIA, RANK_NIVEIS)


def main():
    pygame.mixer.pre_init(44100, -16, 2, 2048)
    pygame.init()
    tela = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Fruturando - Jogo da das Frutas')
    clock = pygame.time.Clock()
    carregar_imagens()
    audio = carregar_audio()
    estado = 'MENU'
    nivel = 'Fácil'
    jogo = None
    registros = carregar_ranking()
    nome = ''
    salvo = False
    mensagem = ''
    rodando = True

    while rodando:
        agora = pygame.time.get_ticks()
        # Realizar os  de eventos, atualização e desenho acontecem a cada frame.
        if estado == 'JOGANDO':
            atualizar_jogo(jogo, agora)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    if estado == 'MENU':
                        rodando = False
                    else:
                        estado = 'MENU'
                        pygame.key.stop_text_input()
                elif estado == 'VITORIA' and not salvo and evento.key == pygame.K_BACKSPACE:
                    nome = nome[:-1]
                elif estado == 'VITORIA' and not salvo and evento.key == pygame.K_RETURN: 
                    #Até beleza, funcionando
                    salvo = salvar_resultado(nome, nivel, jogo['tentativas'], tempo_decorrido(jogo, agora))
                    mensagem = 'Salvo com sucesso!' if salvo else 'Não foi possível salvar. Tente novamente.'
                elif evento.key == pygame.K_m and estado != 'VITORIA':
                    alternar_mudo(audio)
            elif evento.type == pygame.TEXTINPUT and estado == 'VITORIA' and not salvo:
                nome = (nome + evento.text)[:24]
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                ponto = evento.pos
                if SOM.collidepoint(ponto):
                    alternar_mudo(audio)
                elif estado == 'MENU':
                    for opcao, ret in MENU_NIVEIS.items():
                        if ret.collidepoint(ponto):
                            nivel = opcao
                            tocar(audio, 'clique')
                    if INICIAR.collidepoint(ponto):
                        jogo = iniciar_jogo(nivel, agora)
                        estado = 'JOGANDO'
                    elif VER_RANKING.collidepoint(ponto):
                        registros = carregar_ranking()
                        estado = 'RANKING'
                    elif SAIR.collidepoint(ponto):
                        rodando = False
                elif estado == 'JOGANDO':
                    if VOLTAR.collidepoint(ponto):
                        estado = 'MENU'
                    elif REINICIAR.collidepoint(ponto):
                        jogo = iniciar_jogo(nivel, agora)
                    else:
                        posicao = posicao_clique(jogo['tamanho'], ponto)
                        if posicao is not None:
                            resultado = revelar_carta(jogo, posicao, agora)
                            tocar(audio, resultado)
                            if resultado == 'vitoria':
                                estado = 'VITORIA'
                                nome, salvo, mensagem = '', False, ''
                                pygame.key.start_text_input()
                elif estado == 'VITORIA':
                    if SALVAR.collidepoint(ponto) and not salvo:
                        salvo = salvar_resultado(nome, nivel, jogo['tentativas'], tempo_decorrido(jogo, agora))
                        mensagem = 'Salvo com sucesso!' if salvo else 'Não foi possível salvar. Tente novamente.'
                    elif NOVAMENTE.collidepoint(ponto):
                        pygame.key.stop_text_input()
                        jogo = iniciar_jogo(nivel, agora)
                        estado = 'JOGANDO'
                    elif MENU_VITORIA.collidepoint(ponto):
                        pygame.key.stop_text_input()
                        estado = 'MENU'
                elif estado == 'RANKING':
                    if VOLTAR.collidepoint(ponto):
                        estado = 'MENU'
                    for opcao, ret in RANK_NIVEIS.items():
                        if ret.collidepoint(ponto):
                            nivel = opcao
        if not rodando:
            break
        if estado == 'MENU':
            desenhar_menu(tela, nivel, audio['mudo'])
        elif estado == 'JOGANDO':
            desenhar_jogo(tela, jogo, agora, audio['mudo'])
        elif estado == 'VITORIA':
            desenhar_vitoria(tela, jogo, nome, salvo, audio['mudo'], mensagem)
        elif estado == 'RANKING':
            desenhar_ranking(tela, registros, nivel, audio['mudo'])
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()


if __name__ == '__main__':
    main()
