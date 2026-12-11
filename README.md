<p align="center">
  <img src="assets/images/menu/game_logo_new.png" alt="The Merlin's Downfall" width="500">
</p>

# The Merlin's Downfall

Jogo de tower defense 2D em pixel art, feito em Python com pygame para a disciplina de Introdução à Programação do CIn-UFPE.

Repositório: https://github.com/Cristiano-Pinzon/The-Merlin-s-Downfall

O Merlin foi possuído por uma entidade sombria (a Perna Cabeluda) e começou a mandar hordas de monstros contra a torre. O jogador precisa segurar 10 fases de ataque e, no final, derrotar a forma corrompida do Merlin para libertar ele, não para matar.

## Equipe

- Cristiano de Lucena Pinzon (clp2)
- Gabriel Francisco dos Santos Nascimento (gfsn)
- Jerfeson Barbosa de Lima Ferreira Dutra (jblfd)
- João Gabriel Gomes de Barros (jggb)
- Rennan Gabriel Eloi da Silva (rges)
- Vinicius Athayde de Andrade Goes Cavalcanti (vaagc)

## Como rodar

Precisa ter o Python 3 instalado (no Windows, marque "Add Python to PATH" na instalação).

Clone o repositório (ou baixe o .zip em Code > Download ZIP):

```bash
git clone https://github.com/Cristiano-Pinzon/The-Merlin-s-Downfall.git
cd The-Merlin-s-Downfall
```

Instale o pygame:

```bash
python -m pip install pygame-ce
```

A gente usou o pygame-ce porque o pygame normal não instalava nas versões mais novas do Python. Se o seu Python for mais antigo, `pip install pygame` também funciona.

Depois é só rodar, de dentro da pasta onde está o `main.py`:

```bash
python main.py
```

### Controles

- **1, 2, 3 e 4**: acordam um dos heróis (só um fica acordado por vez, os outros continuam como estátua)
- **W A S D**: movem o herói acordado
- **Espaço**: usa a habilidade especial do herói
- **Clique no botão de upgrade**: gasta moedas pra evoluir o herói
- **ESC**: pausa. Com o jogo pausado, **M** volta pro menu
- **Enter**: confirma nas telas de menu, vitória e game over

## Galeria

São três mapas. O primeiro já começa liberado e os outros vão abrindo conforme você vence o anterior.

| Vila | Montanha | Deserto |
|---|---|---|
| ![Mapa da vila](docs/imagens/mapa_vila.png) | ![Mapa da montanha](docs/imagens/mapa_montanha.png) | ![Mapa do deserto](docs/imagens/mapa_deserto.png) |

Pausa, derrota e vitória:

| Pausa | Game over | Vitória |
|---|---|---|
| ![Tela de pausa](docs/imagens/pausa.png) | ![Tela de game over](docs/imagens/game_over.png) | ![Tela de vitória](docs/imagens/vitoria.png) |

A cada fase o mapa muda: a corrupção roxa vem avançando do portal até a torre e a estação do ano vai girando (verão, outono, inverno, primavera). Na vila as janelas das casas quebram, a fumaça das chaminés para e o milho seca. Na montanha as ovelhas vão apodrecendo até sobrar só os ossos, e no deserto os camelos somem.

<p align="center">
  <img src="docs/imagens/fases_vila.jpg" alt="As 10 fases da vila" width="720">
</p>

<details>
<summary>Ver as fases da montanha e do deserto</summary>

![Fases da montanha](docs/imagens/fases_montanha.jpg)
![Fases do deserto](docs/imagens/fases_deserto.jpg)

</details>
## Colecionáveis

O jogo tem **cinco colecionáveis diferentes**: a moeda e um upgrade exclusivo para cada um dos quatro heróis. Cada upgrade pertence ao seu herói e não serve para os outros.

### Moeda

É o recurso que paga todos os upgrades. O jogador começa a partida com **100 moedas** e ganha mais ao derrotar inimigos. A moeda entra sozinha no contador do HUD, com um efeito sonoro.

| Inimigo | Moedas ao ser derrotado |
|---|---|
| Goblin | 10 |
| Monstro Sombrio | 20 |
| Rei Goblin | 250 |
| Merlin corrompido | 400 |

Inimigo que chega na torre não dá moedas.

### Os quatro upgrades

Cada herói tem o seu upgrade, que é um colecionável diferente dos outros três. Todos têm **5 níveis**, e os valores abaixo vão do nível 0 ao nível 5.

| Colecionável | Herói | Dano | Recarga | Velocidade | Habilidade especial |
|---|---|---|---|---|---|
| **Upgrade do Arqueiro** | Robin Rude | 20 → 40 | 1,0 s → 0,57 s | 140 → 196 | Chuva de Flechas |
| **Upgrade da Feiticeira** | Elsa | 20 → 40 | 1,0 s → 0,57 s | 140 → 196 | Onda Congelante |
| **Upgrade do Ninja** | Jackie Chan | 18 → 36 | 0,55 s → 0,31 s | 200 → 280 | Tornado de Shurikens |
| **Upgrade do Clérigo** | Bastião | 18 → 36 | 1,1 s → 0,63 s | 150 → 210 | Aura de Frenesi |

### Como evoluir

O upgrade é comprado com moedas na caixa **UPGRADE**, logo abaixo da carta de cada herói. A cada compra, aparece um painel do lado mostrando o nível novo e quanto subiu cada atributo.

| Nível | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Custo (moedas) | 100 | 200 | 350 | 550 | 800 |
| Dano | +20% | +40% | +60% | +80% | +100% |
| Recarga (ataca mais rápido) | +15% | +30% | +45% | +60% | +75% |
| Velocidade de movimento | +8% | +16% | +24% | +32% | +40% |

Evoluir um herói até o nível 5 custa **2.000 moedas**, e o ganho de cada nível é calculado sobre os valores iniciais dele.
Quando o jogador compra um upgrade, aparece um painel do lado mostrando o nível novo e quanto subiu o dano, a recarga e a velocidade:

![Painel de upgrade](docs/imagens/upgrade.jpg)

---

# Relatório

## Como o código está organizado

A gente separou o jogo em cenas. Cada tela (menu, escolha de mapa, a partida, vitória, game over...) é uma classe própria que herda de `CenaBase`, e o `main.py` só fica trocando de uma pra outra.

```
main.py         loop principal e troca de cenas
constants.py    valores fixos (tela, FPS, vida, moedas iniciais...)
mapas.py        os 3 mapas e as 10 fases
scenes/         uma classe por tela (menu, selecao_mapa, jogo, vitoria...)
classes/        heróis, inimigos, projéteis, habilidades e as ondas de inimigos
systems/        HUD, colisão, sons, upgrade, transição e tudo que desenha o mapa
assets/         imagens, sprites, sons e a fonte
```

O `main.py` tem um `while` que roda o jogo inteiro. Em cada quadro ele pega os eventos do teclado e do mouse e chama três métodos da cena atual: `tratar_eventos`, `atualizar` e `desenhar`. Quando a cena quer mudar de tela, ela preenche `proxima_cena` e o `main.py` cria a próxima com a função `criar_cena`. Isso facilitou bastante, porque cada um podia fazer a sua tela sem mexer na dos outros.

A partida fica em `scenes/jogo.py`. Os inimigos andam por uma lista de pontos (waypoints) que vai do portal até a porta da torre. Quem decide quantos inimigos de cada tipo aparecem em cada fase é a classe `Waves_de_Inimigos`. Os heróis atacam o inimigo mais próximo dentro do alcance, e cada inimigo que morre dá moedas pro upgrade.

O mapa de cada fase é montado por partes. Primeiro pinta a estação, depois o milharal, as casas, os animais, a corrupção e por último a fumaça. Cada parte tem seu próprio arquivo em `systems/`.

## Ferramentas que usamos

- **Python 3**: é a linguagem da disciplina.
- **pygame (pygame-ce)**: cuida da janela, das imagens, do teclado e mouse e dos sons. É a biblioteca mais usada pra jogo 2D em Python e tem muito material na internet.
- **random e math** (já vêm no Python): o `random` sorteia o mapa e espalha flores, folhas e a borda da corrupção. O `math` calcula ângulo e distância das habilidades.
- **Git e GitHub**: pra juntar o código dos seis sem um apagar o do outro. Cada funcionalidade teve sua branch e entrava na main por Pull Request.
- **VS Code**: editor que todo mundo já usava.
- **Trello**: onde ficaram as tarefas e quem estava fazendo cada uma.
- **WhatsApp e Discord**: conversa do grupo e com o monitor.
- **PixelLab**: geramos os sprites dos personagens com as animações de andar e atacar.
- **Gemini**: ajudou nas artes de fundo dos mapas e das telas.
- **Fonte VT323**: fonte pixelada, combina com o estilo do jogo.

## Quem fez o quê

- **Cristiano**: inimigos, sistema de ondas, pausa e game over
- **Gabriel Francisco**: menu, seleção de mapas e fases, colisões e créditos
- **Jerfeson**: balanceamento, efeitos sonoros e animação dos heróis e monstros
- **Vinicius**: estrutura do jogo, primeira versão jogável e a tela "Como jogar"
- **Rennan**: heróis, habilidades, upgrades, economia e animações
- **João Gabriel**: despetrificação dos heróis, mapas, corrupção, estações e transição entre fases

## Conceitos da disciplina que usamos

- **Variáveis e constantes**: `constants.py` guarda os valores que não mudam, como tamanho da tela, FPS e vida do jogador.
- **Condicionais**: em `scenes/jogo.py`, pra saber o que cada tecla faz, e em `main.py`, pra escolher qual cena criar.
- **Laços**: o `while rodando` do `main.py` é o jogo inteiro. Os `for` passam pelos heróis, inimigos e eventos a cada quadro.
- **Funções**: `criar_cena` no `main.py`, e `desbloqueado` e `registrar_vitoria` em `systems/progresso.py`, que controlam quais mapas estão liberados.
- **Listas**: inimigos vivos, heróis, projéteis e habilidades ativas no `jogo.py`, e a lista de mapas já vencidos no `progresso.py`.
- **Dicionários**: `CENARIOS` e `FASES` no `mapas.py` guardam tudo de cada mapa e de cada fase, e `Fases` em `Waves_de_inimigos.py` diz quais inimigos vêm em cada fase.
- **Tuplas**: posições `(x, y)`, cores e os retângulos das casas e obstáculos.
- **Módulos e import**: o projeto é dividido nas pastas `scenes`, `classes` e `systems`, que se importam entre si.
- **Classes e objetos**: cada herói, inimigo, projétil, habilidade, cena e sistema é uma classe.
- **Herança**: `Arqueira`, `Feiticeira`, `Ninja` e `Clerigo` herdam de `Heroi`. `Goblin`, `Monstro_Sombrio`, `Rei_Goblin` e `Merlin` herdam de `Inimigo`. Todas as telas herdam de `CenaBase`.
- **Polimorfismo**: cada herói tem seu próprio `usar_ult` e cada inimigo seu próprio jeito de receber dano. O `main.py` chama `atualizar` e `desenhar` sem precisar saber qual tela está aberta.

## Desafios, erros e o que a gente aprendeu

**Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?**

Começar a programar sem antes puxar a versão mais nova do GitHub. Às vezes alguém mexia numa cópia antiga (um zip baixado ou sem dar `git pull`) e, na hora de mandar, o push era recusado ou dava conflito, porque outra pessoa já tinha mexido no mesmo arquivo. O `jogo.py` era o que mais dava briga, já que quase tudo passa por ele.

Pra resolver, combinamos de sempre dar `git pull` antes de começar, de fazer cada coisa numa branch separada e de só juntar na main por Pull Request, com alguém olhando antes. Quando dava conflito, quem mexeu por último comparava as duas versões e mantinha o que os dois tinham feito.

**Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**

Deixar seis pessoas trabalhando no mesmo jogo sem uma parte quebrar a outra. Tudo depende de tudo: o herói precisa saber onde está o inimigo, o inimigo precisa do caminho do mapa e o mapa precisa saber em que fase está. Se cada um fizesse do seu jeito, nada ia encaixar.

O que ajudou foi dividir as tarefas no Trello e definir as pastas logo no começo. O padrão de cenas também fez todo mundo escrever as telas do mesmo jeito, e o grupo ficou conversando direto no WhatsApp e no Discord.

Teve desafio de código também. Um dos que mais deu trabalho foi o dos personagens saindo da tela: dava pra andar com o herói pra fora do mapa e atravessar casas e animais. A solução foi o `systems/colisao.py`, que guarda os limites do mapa e uma caixa pra cada obstáculo e só deixa o herói andar se o lugar pra onde ele vai estiver livre.

**Quais as lições aprendidas durante o projeto?**

A principal foi que organização e comunicação pesam tanto quanto saber programar. Quando a gente combinava antes quem ia mexer em quê, quase não tinha retrabalho.

A gente também aprendeu a usar o Git de verdade, em grupo: `pull` antes de começar, uma branch por tarefa e commits pequenos. E viu na prática por que dividir o código em classes e arquivos ajuda, porque duas pessoas conseguem trabalhar ao mesmo tempo sem uma travar a outra.

Por último, a testar no computador dos colegas. Coisa que rodava liso num PC quebrava no outro, por versão do Python, do pygame ou até pelo zoom da tela do Windows. Por isso deixamos as instruções de instalação bem explicadas aqui em cima.
