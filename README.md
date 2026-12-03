# 🍓 Fruturando — Jogo da Memória

O Fruturando é um jogo da memória desenvolvido em Python com a biblioteca Pygame. O objetivo é encontrar todos os pares de frutas utilizando o menor número de tentativas possível, exercitando a memória visual, a atenção e a concentração.

## Sobre a atividade

Este projeto surgiu a partir de uma atividade elaborada pela galera da UFS, utilizando a metodologia PBL (Problem-Based Learning), também conhecida como Aprendizagem Baseada em Problemas.

Foi uma experiência muito massa e uma maneira interessante de aprender programação na prática. Durante as aulas, trabalhamos de forma colaborativa, compartilhando conhecimentos, discutindo soluções e ajudando uns aos outros a superar as dificuldades que surgiam ao longo do aprendizado.

Além dos conhecimentos técnicos em Python, lógica de programação e desenvolvimento de jogos, a atividade proporcionou momentos de troca de experiências, cooperação e desenvolvimento do raciocínio lógico. Agradeço à galera da UFS pela proposta e a todos que fizeram parte dessa experiência!

## Tecnologias utilizadas

- Python 3.12 ou 3.13
- Pygame
- JSON para persistência do ranking

## Como executar

### Windows

Abra a pasta extraída `fruturando` no VS Code e execute os seguintes comandos no terminal PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Linux/macOS

Abra o terminal na pasta `afruturando` e execute:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

## Como jogar

- Escolha a dificuldade: Fácil (4×4), Médio (6×6) ou Difícil (8×8).
- Clique em duas cartas para revelar as frutas.
- Se forem iguais, permanecem reveladas. Caso contrário, são ocultadas após 800 ms.
- Cada seleção de duas cartas válidas corresponde a uma tentativa.
- Encontre todos os pares para vencer.
- Na tela de vitória, informe seu nome para salvar o resultado no ranking, se desejar.
- O ranking armazena até dez resultados por dificuldade, ordenados pelo menor número de tentativas e, em caso de empate, pelo menor tempo.

### Controles

| Controle | Ação |
|---|---|
| Mouse | Selecionar cartas e botões |
| Esc | Voltar ao menu ou fechar o jogo quando estiver no menu |
| M | Ativar ou desativar o áudio fora da tela de vitória |
| Botão Som | Ativar ou desativar o áudio |

## Organização do projeto

| Arquivo ou pasta | Responsabilidade |
|---|---|
| `main.py` | Eventos e loop principal do jogo |
| `config.py` | Configurações, cores e lista de frutas |
| `tabuleiro.py` | Geração e embaralhamento das matrizes |
| `jogo.py` | Regras, temporizador e condição de vitória |
| `interface.py` | Menu, tabuleiro, indicadores, ranking e tela de vitória |
| `ranking.py` | Persistência dos resultados em JSON |
| `audio.py` | Reprodução e controle do áudio |
| `assets/` | Imagens das frutas e arquivos de áudio |
| `dados/ranking.json` | Armazenamento local do ranking |
| `requirements.txt` | Dependências do projeto |
| `tests/test_jogo.py` (se mantido) | Testes automatizados da lógica |

## Relação com o barema

- Dificuldade: três tamanhos de matriz com layout calculado dinamicamente.
- Tabuleiro: frutas com imagens e nomes, embaralhamento e formação de pares.
- Revelação: seleção de duas cartas, identificação de pares e ocultação de cartas diferentes.
- Condições de jogo: contador de acertos, progresso e tela de vitória.
- Interface: menu, cronômetro e contador de tentativas.
- Eventos: tratamento de cliques e temporização não bloqueante.
- Organização: divisão em módulos, funções e nomes descritivos.

O ranking e os efeitos sonoros são funcionalidades adicionais. A resolução da interface é de 1000 × 800 pixels e pode exigir ajustes em telas menores.

## Testes

Caso a pasta `tests` esteja presente, os testes automatizados podem ser executados com:

```bash
python -m unittest discover -s tests -v
```

Na versão de referência, cinco testes automatizados passaram e a sintaxe dos módulos foi validada. A interface gráfica e o áudio não foram testados no ambiente de criação, sendo necessária a validação local.
