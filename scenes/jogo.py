import random
import pygame
import math
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, FONTS_PATH, VIDA_JOGADOR, MOEDAS_INICIAIS, BLACK
from classes.Waves_de_inimigos import Waves_de_Inimigos, Fases
from systems.hud import Hud
from systems.fumaca import Fumaca
from systems.hud_herois import HudHerois
from systems.painel_upgrade import PainelUpgrade
from classes.Classe_heroi import Arqueira, Feiticeira, Ninja, Clerigo
from .cena_base import CenaBase
from systems.progresso import registrar_vitoria, ORDEM
from classes.Classe_habilidades import Aura_Frenesi
from mapas import CENARIOS, FASES
from systems.estacoes import Estacoes
from systems.milharal import Milharal
from systems.casas import Casas
from systems.animais import Animais
from systems.corrupcao import Corrupcao
from systems.transicao import TransicaoFase
from systems.colisao import Colisao
from systems.dano_flutuante import DanosFlutuantes
from systems.sons import Sons
#sprites de andar de cada inimigo: (arquivo com os quadros lado a lado, quantos quadros tem)
SPRITES_INIMIGOS = {
}

#sprites de andar por direcao: (pasta com walking_south.png, walking_north.png, walking_east.png, walking_west.png, quantos quadros por arquivo)
SPRITES_INIMIGOS_DIRECIONAIS = {
    "Goblin": ("goblin/walking", 8),
    "Monstro_Sombrio": ("monstro_sombrio/walking", 8),
    "Rei_Goblin": ("rei_goblin/walking",8),
    "Merlin": ("merlin/walking", 8),
}

ESCALA_SPRITES = 1.0  #1.0 = tamanho original; números inteiros (1, 2...) deixam o pixel art mais nítido
TEMPO_POR_QUADRO = 0.15  #segundos que cada quadro da animação fica na tela

#provisório: quem ainda não tem sprite é desenhado como um círculo (cor, raio)
CIRCULOS_INIMIGOS = {
    "Chefe_Da_Fase": ((220, 50, 50), 18),
}

COOLDOWN_TROCA = 5.0  #segundos de espera para trocar de heroi novamente

#animações de fim de fase, vitória e derrota (segundos)
TEMPO_QUEDA = 0.5  #quanto demora pra um personagem cair
DURACAO_ANIMACAO = {
    "fase": TEMPO_QUEDA + 1.0,     #último monstro cai e os heróis pulam 1s
    "vitoria": TEMPO_QUEDA + 2.0,  #último monstro cai e os heróis pulam 2s
    "derrota": 2.0,                #heróis caem e os monstros pulam
}
ALTURA_PULO = 22  #pixels


def carregar_animacao(caminho, quantidade_quadros, escala):
    #corta a imagem em quadros do mesmo tamanho, da esquerda para a direita
    folha = pygame.image.load(f"{IMAGES_PATH}/{caminho}").convert_alpha()
    largura = folha.get_width() // quantidade_quadros
    altura = folha.get_height()
    quadros = []
    for i in range(quantidade_quadros):
        quadro = folha.subsurface((i * largura, 0, largura, altura))
        #scale (e não smoothscale) para o pixel art não ficar borrado
        quadro = pygame.transform.scale(quadro, (int(largura * escala), int(altura * escala)))
        quadros.append(quadro)
    return quadros


def congelar_sprite(sprite):
    #cria uma versao azul-gelo mantendo a silhueta e transparencia do sprite original
    congelado = sprite.copy()
    congelado.fill((110, 195, 255, 255), special_flags=pygame.BLEND_RGBA_MULT)
    brilho = sprite.copy()
    brilho.fill((45, 95, 140, 0), special_flags=pygame.BLEND_RGBA_MIN)
    congelado.blit(brilho, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
    return congelado


class Jogo(CenaBase):
    def __init__(self, mapa_escolhido=None):
        super().__init__()
        #mapa_escolhido vem da tela de seleção ("vila", "montanha" ou "deserto"), se vier vazio sorteia
        if mapa_escolhido is None:
            mapa_escolhido = random.choice(list(CENARIOS))
        self.cenario = CENARIOS[mapa_escolhido]
        self.nome_mapa = mapa_escolhido  #o progresso.py precisa do nome pra saber qual mapa foi zerado
        mapa = pygame.image.load(f"{IMAGES_PATH}/{self.cenario['imagem']}").convert()
        self.mapa_original = pygame.transform.scale(mapa, (SCREEN_WIDTH, SCREEN_HEIGHT))
        #o que muda no mapa a cada fase (systems/estacoes.py, milharal.py, casas.py, animais.py e corrupcao.py)
        self.estacoes = Estacoes(self.cenario["areia"])
        self.milharal = Milharal(self.cenario["milho"])
        self.casas = Casas(self.cenario["casas"])
        self.animais = Animais(self.cenario["animais"])
        self.corrupcao = Corrupcao()
        self.danos = DanosFlutuantes()
        self.colisao = Colisao(self.cenario["limites"], self.cenario["obstaculos"])
        self.mostrar_colisao = False  #F1 liga e desliga o desenho das caixas de colisão
        self.hud = Hud()

        #carrega as animações uma vez só, todos os inimigos do mesmo tipo usam os mesmos quadros
        self.animacoes = {}
        self.animacoes_congeladas = {}
        for tipo, (caminho, quantidade_quadros) in SPRITES_INIMIGOS.items():
            quadros = carregar_animacao(caminho, quantidade_quadros, ESCALA_SPRITES)
            self.animacoes[tipo] = quadros
            self.animacoes_congeladas[tipo] = [congelar_sprite(q) for q in quadros]

        self.animacoes_direcionais = {}
        self.animacoes_direcionais_congeladas = {}
        for tipo, (pasta, quantidade_quadros) in SPRITES_INIMIGOS_DIRECIONAIS.items():
            self.animacoes_direcionais[tipo] = {}
            self.animacoes_direcionais_congeladas[tipo] = {}
            escala = 1.4 if tipo == "Rei_Goblin" else ESCALA_SPRITES #escala diferente pro rei
            for direcao in ("south", "north", "east", "west"):
                quadros = carregar_animacao(f"{pasta}/walking_{direcao}.png", quantidade_quadros, escala)
                self.animacoes_direcionais[tipo][direcao] = quadros
                self.animacoes_direcionais_congeladas[tipo][direcao] = [congelar_sprite(q) for q in quadros]

        self.tempo_animacao = 0.0

        self.vida_jogador = VIDA_JOGADOR
        self.moedas = MOEDAS_INICIAIS
        self.inimigos = []  #inimigos que estão no mapa agora
        self.waves = Waves_de_Inimigos(self.cenario["waypoints"])
        self.waves.rodada()  #começa a fase 1
        self.animacao_final = None  #"fase", "vitoria" ou "derrota" enquanto a animação roda
        self.tempo_final = 0.0
        self.monstro_caindo = None
        self.carregar_mapa()
        self.transicao = TransicaoFase(None, 1, self.nome_fase)

        self.sprite_feiticeiro = pygame.image.load(f"{IMAGES_PATH}/feiticeiro/parado.png").convert_alpha()
        #feiticeiro parado ao lado do caminho; a telecinese sai da ponta do cajado dele
        self.rect_feiticeiro = self.sprite_feiticeiro.get_rect(midbottom=self.cenario["feiticeiro"])
        self.ponta_cajado = pygame.Vector2(self.rect_feiticeiro.topleft) + self.achar_ponta_cajado()

        self.hud_herois = HudHerois()
        self.painel_upgrade = PainelUpgrade()
        posicoes = self.cenario["herois"]
        self.herois = [Arqueira(posicoes[0], "Robin Rude"), Feiticeira(posicoes[1], "Elsa"), Ninja(posicoes[2], "Jackie Chan"), Clerigo(posicoes[3], "Bastião")]
        self.heroi_ativo = None
        self.cooldown_troca = 0.0  #0.0 = troca pronta para usar
        self.projeteis = []
        self.ults = []
        self.sons = Sons()
        self.pausado = False
        self.imagem_pausa = pygame.image.load(f"{IMAGES_PATH}/scenes/pausa.png").convert_alpha()

    def carregar_mapa(self):
        #monta o mapa da fase atual: estação, milho, casas, animais e por último a corrupção por cima
        numero = self.waves.numero_da_fase
        fase = FASES[numero]
        mapa = self.estacoes.aplicar(self.mapa_original, fase["estacao"])
        mapa = self.milharal.desenhar(mapa, fase["estacao"], fase["corrupcao"])
        mapa, chamines = self.casas.corromper(mapa, fase["corrupcao"])
        corrupcoes = [FASES[i]["corrupcao"] for i in range(1, numero + 1)]  #as ovelhas apodrecem fase a fase
        mapa = self.animais.desenhar(mapa, corrupcoes)
        self.colisao.atualizar_animais(self.animais.caixas(corrupcoes))  #camelo some com a corrupção, a colisão dele também
        self.mapa = self.corrupcao.aplicar(mapa, fase["corrupcao"])
        self.fumaca = Fumaca(chamines)  #só sai fumaça das casas que a corrupção ainda não pegou
        self.nome_fase = fase["nome"]

    def comecar_animacao(self, tipo, monstro_caindo=None):
        self.animacao_final = tipo
        self.tempo_final = 0.0
        self.monstro_caindo = monstro_caindo
        self.projeteis = []
        self.ults = []
        if tipo == "vitoria":
            #salva o progresso já no começo da animação
            self.sons.tocar("vitoria")
            registrar_vitoria(self.nome_mapa)
        elif tipo == "derrota":
            self.sons.tocar("game_over")

    def terminar_animacao(self):
        if self.animacao_final == "derrota":
            self.proxima_cena = "game_over"
        elif self.animacao_final == "vitoria":
            #o último mapa vai pros parabéns
            if self.nome_mapa == ORDEM[len(ORDEM) - 1]:
                self.proxima_cena = "parabens"
            else:
                self.proxima_cena = "vitoria"
        else:
            mapa_antigo = self.mapa
            self.waves.rodada()
            self.carregar_mapa()
            self.transicao = TransicaoFase(mapa_antigo, self.waves.numero_da_fase, self.nome_fase)
            self.animacao_final = None
            self.monstro_caindo = None

    def trocar_heroi(self, indice):
        escolhido = self.herois[indice]
        if escolhido == self.heroi_ativo:  #apertou o mesmo, volta a ser pedra (sem gastar cooldown)
            escolhido.petrificado = True
            self.heroi_ativo = None
            return
        if self.cooldown_troca > 0:  #ainda em cooldown de troca
            return
        if self.heroi_ativo != None:
            self.heroi_ativo.petrificado = True  #o anterior vira pedra onde ta
        escolhido.petrificado = False
        self.heroi_ativo = escolhido
        self.sons.tocar("heroi_desperta")
        self.cooldown_troca = COOLDOWN_TROCA  #inicia o cooldown ao trocar/despertar

    def tratar_eventos(self, eventos):
    #ESC pausa e continua, M volta pro menu quando está pausado
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.pausado = not self.pausado
                elif evento.key == pygame.K_m and self.pausado:
                    self.proxima_cena = "menu"
                elif evento.key == pygame.K_F1:
                    self.mostrar_colisao = not self.mostrar_colisao
        if self.pausado or self.transicao != None or self.animacao_final != None:
            return
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                #1, 2, 3, 4 troca heroi / espaco = ult
                if evento.key == pygame.K_1:
                    self.trocar_heroi(0)
                elif evento.key == pygame.K_2:
                    self.trocar_heroi(1)
                elif evento.key == pygame.K_3:
                    self.trocar_heroi(2)
                elif evento.key == pygame.K_4:
                    self.trocar_heroi(3)
                elif evento.key == pygame.K_SPACE and self.heroi_ativo != None:
                    if isinstance(self.heroi_ativo, (Feiticeira, Ninja)):
                        ult = self.heroi_ativo.usar_ult(self.inimigos)
                        if ult != None:
                            self.ults.append(ult)
                            self.sons.tocar_ult(ult)
                    elif isinstance(self.heroi_ativo, Clerigo):
                        ult = self.heroi_ativo.usar_ult(self.herois)
                        if ult != None:
                            self.ults.append(ult)
                            self.sons.tocar_ult(ult)
                            self.vida_jogador = min(VIDA_JOGADOR, self.vida_jogador + 10)
                    else:
                        ult = self.heroi_ativo.usar_ult(pygame.mouse.get_pos())
                        if ult != None:
                            self.ults.append(ult)
                            self.sons.tocar_ult(ult)
            #clique na carta ou na estatua tambem troca
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i in range(len(self.herois)):
                    if self.hud_herois.posicao_upgrade(i).collidepoint(evento.pos):
                        custo = self.herois[i].custo_upgrade()
                        if custo is not None and self.moedas >= custo:
                            self.moedas -= custo
                            heroi = self.herois[i]
                            antes = (heroi.nivel_upgrade, heroi.dano, heroi.tempo_recarga, heroi.velocidade)
                            heroi.evoluir()
                            self.painel_upgrade.mostrar(heroi, antes)
                            self.sons.tocar("upgrade")
                    elif self.hud_herois.posicao_carta(i).collidepoint(evento.pos) or self.herois[i].posicao.distance_to(evento.pos) <= 32:
                        self.trocar_heroi(i)

    def atualizar(self, dt):
        if self.pausado:
            return
        self.tempo_animacao += dt
        self.painel_upgrade.atualizar(dt)
        self.fumaca.atualizar(dt)
        vidas_antes = [(i, i.vida_atual) for i in self.inimigos]
        #jogo pausado durante a transição de fase
        if self.transicao != None:
            self.transicao.atualizar(dt)
            if self.transicao.acabou:
                self.transicao = None
            return

        #durante a animação o jogo para, só o tempo dela anda
        if self.animacao_final != None:
            self.tempo_final += dt
            self.danos.atualizar(dt)
            if self.tempo_final >= DURACAO_ANIMACAO[self.animacao_final]:
                self.terminar_animacao()
            return

        #faz nascer o próximo inimigo da fila, quando der o tempo
        novo_inimigo = self.waves.surgimento_inimigos(dt)
        if novo_inimigo:
            self.inimigos.append(novo_inimigo)

        #anda com cada inimigo e vê quem chegou na torre
        for inimigo in self.inimigos:
            inimigo.mudar_posicao_inimigo(dt)
            if inimigo.fim:
                vida_antes_torre = self.vida_jogador
                self.vida_jogador = max(0, inimigo.dano_causado_pelo_inimigo(self.vida_jogador))
                self.danos.adicionar(inimigo.posicao[0], inimigo.posicao[1] - 40, round(vida_antes_torre - self.vida_jogador))
                self.sons.tocar("dano_torre")

        #herois: so o acordado anda, todo mundo atira no inimigo mais adiantado
        if self.heroi_ativo != None:
            self.heroi_ativo.mover(pygame.key.get_pressed(), dt, self.colisao)
        for heroi in self.herois:
            heroi.encontrar_alvo(self.inimigos)
            projetil = heroi.atacar(dt)
            if projetil != None:
                self.projeteis.append(projetil)
                self.sons.tocar_projetil(projetil)
        for projetil in self.projeteis:
            projetil.mover(dt)
        self.projeteis = [p for p in self.projeteis if not p.acabou]
        for ult in self.ults:
            ult.atualizar(dt, self.inimigos)
        self.ults = [u for u in self.ults if not u.acabou]

        if self.cooldown_troca > 0:
            self.cooldown_troca = max(0.0, self.cooldown_troca - dt)
        for inimigo, vida_antes in vidas_antes:
            dano = vida_antes - inimigo.vida_atual
            if dano > 0:
                self.danos.adicionar(inimigo.posicao[0], inimigo.posicao[1] - 40, round(dano))
        self.danos.atualizar(dt)
        #quem morreu dá moedas para o jogador
        ultimo_morto = None
        for inimigo in self.inimigos:
            if not inimigo.esta_vivo():
                ultimo_morto = inimigo
                self.moedas += inimigo.recompensa
                self.sons.tocar("inimigo_morre")
                self.sons.tocar("moeda")

        #guarda os monstros antes de limpar a lista, pra quem chegou na torre pular também
        monstros_na_tela = [i for i in self.inimigos if i.esta_vivo()]

        #tira do mapa quem chegou no fim ou morreu
        self.inimigos = [i for i in self.inimigos if not i.fim and i.esta_vivo()]

        if self.vida_jogador <= 0:
            self.inimigos = monstros_na_tela
            self.comecar_animacao("derrota")
            return

        #acabou a fase: comemora e vai para a próxima ou, se era a última, vitória
        if self.waves.fase_concluida(self.inimigos):
            tipo = "vitoria" if self.waves.terminou_partida else "fase"
            self.comecar_animacao(tipo, ultimo_morto)

    def desenhar(self, tela):
        if self.transicao != None and self.transicao.mostrar_mapa_antigo():
            tela.blit(self.transicao.mapa_antigo, (0, 0))
        else:
            tela.blit(self.mapa, (0, 0))
        self.fumaca.desenhar(tela)

        #quadro atual da animação, vai de 0 até o último e volta pro começo
        indice_quadro = int(self.tempo_animacao / TEMPO_POR_QUADRO)

        for inimigo in self.inimigos:
            self.danos.desenhar(tela)
            tipo = type(inimigo).__name__
            congelado = inimigo.tempo_congelado > 0

            if tipo in self.animacoes_direcionais:  #inimigo com 4 direcoes
                banco = self.animacoes_direcionais_congeladas if congelado else self.animacoes_direcionais
                quadros = banco[tipo][inimigo.direcao]
                quadro = quadros[0] if congelado else quadros[indice_quadro % len(quadros)]
            elif tipo in self.animacoes:  #inimigo normal
                banco = self.animacoes_congeladas if congelado else self.animacoes
                quadros = banco[tipo]
                quadro = quadros[0] if congelado else quadros[indice_quadro % len(quadros)]
            else:
                cor, raio = CIRCULOS_INIMIGOS[tipo]
                if congelado:
                    cor = (120, 210, 255)
                pygame.draw.circle(tela, cor, inimigo.posicao, raio)
                pygame.draw.circle(tela, BLACK, inimigo.posicao, raio, 2)
                self.desenhar_barra_vida(tela, inimigo)
                continue

            # Centraliza o sprite na posicao do inimigo
            if self.animacao_final == "derrota":
                pulo = self.altura_do_pulo()
                tela.blit(quadro, quadro.get_rect(center=(inimigo.posicao[0], inimigo.posicao[1] - pulo)))
                continue
            tela.blit(quadro, quadro.get_rect(center=inimigo.posicao))

            # Barra de vida
            self.desenhar_barra_vida(tela, inimigo)

        if self.monstro_caindo != None:
            self.desenhar_monstro_caindo(tela)

        auras_ativas = [u for u in self.ults if isinstance(u, Aura_Frenesi) and u.duracao > 0]
        for heroi in self.herois:
            if self.animacao_final == "derrota":
                self.desenhar_heroi_caindo(tela, heroi)
            elif self.animacao_final != None and self.tempo_final >= TEMPO_QUEDA:
                posicao = heroi.posicao
                heroi.posicao = posicao - pygame.Vector2(0, self.altura_do_pulo())
                heroi.desenhar(tela)
                heroi.posicao = posicao  #volta pro lugar
            else:
                heroi.desenhar(tela)
        self.desenhar_feiticeiro(tela)
        if self.heroi_ativo != None and self.animacao_final == None:
            self.desenhar_telecinese(tela)
            em_frenesi = any(u.centro.distance_to(self.heroi_ativo.posicao) <= u.raio for u in auras_ativas)
            if not em_frenesi:
                self.heroi_ativo.desenhar_acordado(tela, pygame.mouse.get_pos())
            else:
                pygame.draw.circle(tela, (255, 255, 255), self.heroi_ativo.posicao, self.heroi_ativo.alcance, 1)

        for heroi in self.herois:
            if self.animacao_final == "derrota":
                self.desenhar_heroi_caindo(tela, heroi)
            elif self.animacao_final != None and self.tempo_final >= TEMPO_QUEDA:
                posicao = heroi.posicao
                heroi.posicao = posicao - pygame.Vector2(0, self.altura_do_pulo())
                heroi.desenhar(tela)
                heroi.posicao = posicao  #volta pro lugar
            else:
                heroi.desenhar(tela)
        for projetil in self.projeteis:
            projetil.desenhar(tela)
        for ult in self.ults:
            if not isinstance(ult, Aura_Frenesi):
                ult.desenhar(tela)

        if self.mostrar_colisao == True:
            self.colisao.desenhar_debug(tela, self.herois)

        #o HUD vem por último para ficar por cima de tudo
        energia_hud = 1.0 - (self.cooldown_troca / COOLDOWN_TROCA)
        self.hud.desenhar(tela, self.vida_jogador, self.moedas, self.waves.numero_da_fase, len(Fases))
        self.hud_herois.desenhar(tela, self.herois, self.heroi_ativo, energia_hud, self.cooldown_troca, self.moedas)
        self.painel_upgrade.desenhar(tela)

        if self.transicao != None:
            self.transicao.desenhar(tela)
        
        if self.pausado:
            tela.blit(self.imagem_pausa, (0, 0))


    def altura_do_pulo(self):
        #dois pulinhos por segundo
        return abs(math.sin(self.tempo_final * math.pi * 2)) * ALTURA_PULO

    def desenhar_caido(self, tela, imagem, posicao):
        #gira até deitar e desce um pouco
        progresso = min(1.0, self.tempo_final / TEMPO_QUEDA)
        girada = pygame.transform.rotate(imagem, 90 * progresso)
        centro = (posicao[0], posicao[1] + 16 * progresso)
        tela.blit(girada, girada.get_rect(center=centro))

    def desenhar_heroi_caindo(self, tela, heroi):
        imagem = heroi.imagem_pedra if heroi.petrificado else heroi.imagens[heroi.direcao]
        self.desenhar_caido(tela, imagem, heroi.posicao)

    def desenhar_monstro_caindo(self, tela):
        monstro = self.monstro_caindo
        quadro = self.animacoes_direcionais[type(monstro).__name__][monstro.direcao][0]
        self.desenhar_caido(tela, quadro, monstro.posicao)

    def achar_ponta_cajado(self):
        #procura o cristal azul claro do cajado: pixels azuis mais altos do sprite
        sprite = self.sprite_feiticeiro
        azuis = []
        for x in range(sprite.get_width()):
            for y in range(sprite.get_height()):
                r, g, b, a = sprite.get_at((x, y))
                if a > 200 and b >= 200 and g >= 170 and b > r + 40:
                    azuis.append((x, y))
        if not azuis:  #não achou: usa o topo do sprite
            return pygame.Vector2(sprite.get_width() / 2, 0)
        topo = min(y for x, y in azuis)
        cristal = [(x, y) for x, y in azuis if y <= topo + 8]
        x = sum(p[0] for p in cristal) / len(cristal)
        y = sum(p[1] for p in cristal) / len(cristal)
        return pygame.Vector2(x, y)

    def desenhar_feiticeiro(self, tela):
        #feiticeiro parado ao lado do caminho
        tela.blit(self.sprite_feiticeiro, self.rect_feiticeiro)

    def desenhar_telecinese(self, tela):
        #linha pontilhada da torre ate o heroi acordado
        inicio = pygame.Vector2(self.ponta_cajado)
        distancia = inicio.distance_to(self.heroi_ativo.posicao)
        if distancia == 0:
            return
        direcao = (self.heroi_ativo.posicao - inicio).normalize()
        passo = (pygame.time.get_ticks() // 40) % 12  #faz os pontos andarem
        while passo < distancia:
            pygame.draw.circle(tela, (255, 255, 255), inicio + direcao * passo, 2)
            passo += 12

    def desenhar_barra_vida(self, tela, inimigo):
        #barrinha de vida em cima do inimigo, vai diminuindo conforme ele toma dano
        x = inimigo.posicao[0] - 15
        y = inimigo.posicao[1] - 30
        porcentagem = inimigo.vida_atual / inimigo.vida_maxima
        pygame.draw.rect(tela, BLACK, (x - 1, y - 1, 32, 6))
        pygame.draw.rect(tela, (120, 20, 20), (x, y, 30, 4))
        pygame.draw.rect(tela, (60, 200, 60), (x, y, int(30 * porcentagem), 4))