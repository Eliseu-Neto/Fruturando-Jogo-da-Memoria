import pygame
from config import ASSETS


def carregar_audio():
    audio = {'sons': {}, 'mudo': False, 'musica': False}
    if not pygame.mixer.get_init():
        return audio
    pygame.mixer.set_num_channels(12)
    for nome in ('clique', 'acerto', 'erro', 'vitoria'):
        try:
            som = pygame.mixer.Sound(str(ASSETS / 'audio' / (nome + '.wav')))
            som.set_volume(0.35)
            audio['sons'][nome] = som
        except (pygame.error, OSError):
            pass
    try:
        pygame.mixer.music.load(str(ASSETS / 'audio' / 'musica.wav'))
        pygame.mixer.music.set_volume(0.20)
        pygame.mixer.music.play(-1)
        audio['musica'] = True
    except (pygame.error, OSError):
        pass
    return audio


def tocar(audio, nome):
    if not audio['mudo'] and nome in audio['sons']:
        audio['sons'][nome].play()


def alternar_mudo(audio):
    audio['mudo'] = not audio['mudo']
    if pygame.mixer.get_init():
        if audio['musica']:
            pygame.mixer.music.set_volume(0 if audio['mudo'] else 0.20)
        for som in audio['sons'].values():
            som.set_volume(0 if audio['mudo'] else 0.35)
