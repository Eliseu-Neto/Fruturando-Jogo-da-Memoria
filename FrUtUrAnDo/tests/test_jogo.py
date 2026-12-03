'''
# se der tempo volto para consertar ######
# Desenvolvido em equipe de amigos : ceros

import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from config import NIVEIS, INTERVALO
from jogo import iniciar_jogo, revelar_carta, atualizar_jogo, tempo_decorrido
from tabuleiro import gerar_tabuleiro, obter_carta
from ranking import carregar_ranking, salvar_resultado, melhores

class JogoTest(unittest.TestCase):
    def test_tamanhos_e_pares(self):
        for n in NIVEIS.values():
            #Eu odeio a identação do pythin
            tabuleiro = gerar_tabuleiro(n)
            self.assertEqual(len(tabuleiro), n)
            self.assertTrue(all(len(linha) == n for linha in tabuleiro))
            contagem = Counter(c['fruta'] for linha in tabuleiro for c in linha)
            self.assertEqual(len(contagem), n*n//2)
            self.assertTrue(all(v == 2 for v in contagem.values()))
            self.assertTrue(all(not c['revelada'] for linha in tabuleiro for c in linha))
    def test_embaralhamento(self):
        arranjos = {tuple(c['fruta'] for linha in gerar_tabuleiro(4) for c in linha) for _ in range(6)}
        self.assertGreater(len(arranjos), 1)
    def test_mismatch_e_cliques(self):
        j = iniciar_jogo('Fácil', 0)
        a = (0,0)
        b = next((l,c) for l in range(4) for c in range(4) if obter_carta(j['tabuleiro'], (l,c))['fruta'] != obter_carta(j['tabuleiro'], a)['fruta'])
        self.assertEqual(revelar_carta(j, (-1,0), 0), 'ignorado')
        self.assertEqual(revelar_carta(j, a, 10), 'clique')
        self.assertEqual(revelar_carta(j, a, 11), 'ignorado')
        self.assertEqual(revelar_carta(j, b, 20), 'erro')
        self.assertEqual(revelar_carta(j, (3,3), 21), 'ignorado')
        atualizar_jogo(j, 20+INTERVALO-1)
        self.assertTrue(obter_carta(j['tabuleiro'], a)['revelada'])
        atualizar_jogo(j, 20+INTERVALO)
        self.assertFalse(obter_carta(j['tabuleiro'], a)['revelada'])
        self.assertEqual(j['tentativas'], 1)
        self.assertEqual(j['selecionadas'], [])
    def test_vitoria_todos_niveis(self):
        for nivel,n in NIVEIS.items():
            j = iniciar_jogo(nivel, 100)
            pares = {}
            for l in range(n):
                for c in range(n):
                    pares.setdefault(j['tabuleiro'][l][c]['fruta'], []).append((l,c))
            for a,b in pares.values():
                self.assertEqual(revelar_carta(j,a,200), 'clique')
                resultado = revelar_carta(j,b,2200)
                self.assertIn(resultado, ('acerto','vitoria'))
                self.assertTrue(obter_carta(j['tabuleiro'],a)['encontrada'])
                self.assertEqual(revelar_carta(j,a,2300),'ignorado')
            self.assertEqual(resultado,'vitoria')
            self.assertEqual(j['acertos'],n*n//2)
            self.assertEqual(j['tentativas'],n*n//2)
            self.assertEqual(tempo_decorrido(j,99999),2)
    def test_ranking(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/'ranking.json'
            self.assertEqual(carregar_ranking(p),[])
            p.write_text('{invalido',encoding='utf8')
            self.assertEqual(carregar_ranking(p),[])
            for i in range(15): self.assertTrue(salvar_resultado('Jogador','Fácil',20-i,60,p))
            self.assertTrue(salvar_resultado('Outro','Médio',20,60,p))
            top=melhores(carregar_ranking(p),'Fácil')
            self.assertEqual(len(top),10)
            self.assertEqual(top[0]['tentativas'],6)
            self.assertEqual(len(melhores(carregar_ranking(p),'Médio')),1)

if __name__=='__main__': unittest.main()
'''