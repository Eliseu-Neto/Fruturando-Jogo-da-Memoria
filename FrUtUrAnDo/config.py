from pathlib import Path

BASE = Path(__file__).resolve().parent
ASSETS = BASE / 'assets'
RANKING_FILE = BASE / 'dados' / 'ranking.json'
WIDTH, HEIGHT = 1000, 800
FPS = 60
INTERVALO = 800
NIVEIS = {'Fácil': 4, 'Médio': 6, 'Difícil': 8}
#Dcionario com as frutas , em ordem ccomo estão enumeradas
FRUTAS = [
    'Maçã', 'Banana', 'Uva', 'Morango', 'Abacaxi', 'Laranja', 'Melancia', 'Pera',
    'Manga', 'Kiwi', 'Coco', 'Limão', 'Cereja', 'Pêssego', 'Mamão', 'Maracujá',
    'Goiaba', 'Acerola', 'Pitaya', 'Jabuticaba', 'Caju', 'Ameixa', 'Figo', 'Romã',
    'Melão', 'Abacate', 'Carambola', 'Graviola', 'Caqui', 'Creme de Cupuaçu', 'Framboeza', 'Fruta do Conde'
]
FUNDO = (245, 245, 233)
VERDE = (36, 97, 60)
ROXO_CARTA = (216, 196, 240)
TEXTO = (33, 78, 52)
SECUNDARIO = (83, 107, 83)
BRANCO = (255, 255, 255)
ACERTO = (213, 237, 188)
ROXO = (188, 160, 232)
