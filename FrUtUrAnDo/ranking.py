import json
from datetime import datetime
from config import RANKING_FILE, NIVEIS


def carregar_ranking(caminho=RANKING_FILE):
    try:
        with open(caminho, encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        registros = dados.get('top_scores', []) if isinstance(dados, dict) else []
        if not isinstance(registros, list):
            return []
        return [r for r in registros if isinstance(r, dict)
                and isinstance(r.get('nome'), str) and r.get('dificuldade') in NIVEIS
                and type(r.get('tentativas')) is int and r['tentativas'] >= 0
                and type(r.get('tempo')) is int and r['tempo'] >= 0]
    except (OSError, ValueError):
        return []


def melhores(registros, nivel):
    return sorted((r for r in registros if r['dificuldade'] == nivel),
                  key=lambda r: (r['tentativas'], r['tempo']))[:10]

# Maldito seja a identação do python
def salvar_resultado(nome, nivel, tentativas, tempo, caminho=RANKING_FILE):
    #Não mexe aqui
    registros = carregar_ranking(caminho)
    registros.append({'nome': nome.strip() or 'Jogador', 'dificuldade': nivel,
                      'tentativas': tentativas, 'tempo': tempo,
                      'data': datetime.now().strftime('%Y-%m-%d %H:%M:%S')})
    top = [r for n in NIVEIS for r in melhores(registros, n)]
    try:
        caminho.parent.mkdir(parents=True, exist_ok=True)
        temporario = caminho.with_suffix('.tmp')
        with open(temporario, 'w', encoding='utf-8') as arquivo:
            #Salva no jason os dados de quem fez mais pontos
            json.dump({'top_scores': top}, arquivo, ensure_ascii=False, indent=4)
        temporario.replace(caminho)
        return True
    except OSError:
        return False
