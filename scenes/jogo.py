import pygame
import random
import math
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, WAYPOINTS, VIDA_JOGADOR, MOEDAS_INICIAIS, BLACK
from classes.Waves_de_inimigos import Waves_de_Inimigos, Fases
from systems.hud import Hud
from systems.fumaca import Fumaca
from systems.hud_herois import HudHerois
from classes.Classe_heroi import Arqueira, Feiticeira
from .cena_base import CenaBase

#sprites de andar de cada inimigo: (arquivo com os quadros lado a lado, quantos quadros tem)
SPRITES_INIMIGOS = {
    "Goblin": ("goblin/walking.png", 4),
    "Monstro_Sombrio": ("monstro_sombrio/walking.png", 4),
}

SPRITES_CONGELADOS = {
    "Goblin": "goblin/frozen.png",
    "Monstro_Sombrio": "monstro_sombrio/frozen.png",
}

ESCALA_SPRITES = 1.0  #1.0 = tamanho original; números inteiros (1, 2...) deixam o pixel art mais nítido
TEMPO_POR_QUADRO = 0.15  #segundos que cada quadro da animação fica na tela

#provisório: quem ainda não tem sprite é desenhado como um círculo (cor, raio)
CIRCULOS_INIMIGOS = {
    "Chefe_Da_Fase": ((220, 50, 50), 18),
    "Merlin": ((50, 120, 255), 24),
}


#herois comecam como estatua nesses lugares (fora do caminho)
POSICOES_HEROIS = [(450, 420), (750, 420), (1010, 380)]
TORRE = (1140, 490)  #porta da torre, de onde sai a telecinese
COOLDOWN_TROCA = 3.0  # segundos de espera para trocar de heroi novamente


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


class Jogo(CenaBase):
    def __init__(self):
        super().__init__()
        #versão do mapa sem a fumaça desenhada, porque a fumaça agora é animada (systems/fumaca.py)
        mapa = pygame.image.load(f"{IMAGES_PATH}/map_sem_fumaca.png").convert()
        self.mapa = pygame.transform.scale(mapa, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.hud = Hud()
        self.fumaca = Fumaca()

        #carrega as animações uma vez só, todos os inimigos do mesmo tipo usam os mesmos quadros
        self.animacoes = {}
        for tipo, (caminho, quantidade_quadros) in SPRITES_INIMIGOS.items():
            self.animacoes[tipo] = carregar_animacao(caminho, quantidade_quadros, ESCALA_SPRITES)
        self.tempo_animacao = 0.0

        self.vida_jogador = VIDA_JOGADOR
        self.moedas = MOEDAS_INICIAIS
        self.inimigos = []  #inimigos que estão no mapa agora
        self.waves = Waves_de_Inimigos(WAYPOINTS)
        self.waves.rodada()  #começa a fase 1

        self.hud_herois = HudHerois()
        self.herois = [Arqueira(POSICOES_HEROIS[0], "Arthur"), Feiticeira(POSICOES_HEROIS[1], "Lyra"), Arqueira(POSICOES_HEROIS[2], "Finn")]  #por enquanto sao 3 arqueiras
        self.heroi_ativo = None
        self.cooldown_troca = 0.0  # 0.0 = troca pronta para usar
        self.projeteis = []
        self.ults = []
        self.particulas_gelo = []
        self.sprites_congelados = {}

        for tipo, caminho in SPRITES_CONGELADOS.items():
            imagem = pygame.image.load(f"{IMAGES_PATH}/{caminho}").convert_alpha()

            tamanho = self.animacoes[tipo][0].get_size()

            imagem = pygame.transform.scale(imagem, tamanho)

            self.sprites_congelados[tipo] = imagem
    def trocar_heroi(self, indice):
        escolhido = self.herois[indice]
        if escolhido == self.heroi_ativo:  # apertou o mesmo, volta a ser pedra (sem gastar cooldown)
            escolhido.petrificado = True
            self.heroi_ativo = None
            return
        if self.cooldown_troca > 0:  # ainda em cooldown de troca
            return
        if self.heroi_ativo != None:
            self.heroi_ativo.petrificado = True  # o anterior vira pedra onde ta
        escolhido.petrificado = False
        self.heroi_ativo = escolhido
        self.cooldown_troca = COOLDOWN_TROCA  # inicia o cooldown ao trocar/despertar

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                #teste: atalhos para checar a troca de cenas.
                #(o game over de verdade, quando a vida zera, fica no atualizar)
                if evento.key == pygame.K_v:
                    self.proxima_cena = "vitoria"
                elif evento.key == pygame.K_g:
                    self.proxima_cena = "game_over"
                #1, 2, 3 troca heroi / espaco = ult
                elif evento.key == pygame.K_1:
                    self.trocar_heroi(0)
                elif evento.key == pygame.K_2:
                    self.trocar_heroi(1)
                elif evento.key == pygame.K_3:
                    self.trocar_heroi(2)
                elif evento.key == pygame.K_SPACE and self.heroi_ativo != None:
                    if isinstance(self.heroi_ativo, Feiticeira):
                        self.heroi_ativo.usar_ult(self.inimigos)
                    else:
                        ult = self.heroi_ativo.usar_ult(pygame.mouse.get_pos())
                        if ult != None:
                            self.ults.append(ult)
            #clique na carta ou na estatua tambem troca
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i in range(len(self.herois)):
                    if self.hud_herois.posicao_carta(i).collidepoint(evento.pos) or self.herois[i].posicao.distance_to(evento.pos) <= 32:
                        self.trocar_heroi(i)

    def atualizar(self, dt):
        self.tempo_animacao += dt
        self.fumaca.atualizar(dt)

        for heroi in self.herois:
            if isinstance(heroi, Feiticeira):
                heroi.atualizar_tempo_ult(dt)

        #faz nascer o próximo inimigo da fila, quando der o tempo
        novo_inimigo = self.waves.surgimento_inimigos(dt)
        if novo_inimigo:
            self.inimigos.append(novo_inimigo)

        #anda com cada inimigo e vê quem chegou na torre
        for inimigo in self.inimigos:
            inimigo.mudar_posicao_inimigo(dt)
            if inimigo.fim:
                self.vida_jogador = max(0, inimigo.dano_causado_pelo_inimigo(self.vida_jogador))

        #herois: so o acordado anda, todo mundo atira no inimigo mais adiantado
        if self.heroi_ativo != None:
            self.heroi_ativo.mover(pygame.key.get_pressed(), dt)
        for heroi in self.herois:
            heroi.encontrar_alvo(self.inimigos)
            projetil = heroi.atacar(dt)
            if projetil != None:
                self.projeteis.append(projetil)
        for projetil in self.projeteis:
            projetil.mover(dt)
        self.projeteis = [p for p in self.projeteis if not p.acabou]
        for ult in self.ults:
            ult.atualizar(dt, self.inimigos)
        self.ults = [u for u in self.ults if not u.acabou]

        if self.cooldown_troca > 0:
            self.cooldown_troca = max(0.0, self.cooldown_troca - dt)

        #quem morreu dá moedas para o jogador
        for inimigo in self.inimigos:
            if not inimigo.esta_vivo():
                self.moedas += inimigo.recompensa

        #tira do mapa quem chegou no fim ou morreu
        self.inimigos = [i for i in self.inimigos if not i.fim and i.esta_vivo()]

        if self.vida_jogador <= 0:
            self.proxima_cena = "game_over"
            return

        #acabou a fase: vai para a próxima ou, se era a última, vitória
        if self.waves.fase_concluida(self.inimigos):
            if self.waves.terminou_partida:
                self.proxima_cena = "vitoria"
            else:
                self.waves.rodada()

    def desenhar(self, tela):
        energia_hud = 1.0 - (self.cooldown_troca / COOLDOWN_TROCA)
        self.hud.desenhar(tela, self.vida_jogador, self.moedas, self.waves.numero_da_fase, len(Fases))
        self.hud_herois.desenhar(tela, self.herois, self.heroi_ativo, energia_hud, self.cooldown_troca)
        tela.blit(self.mapa, (0, 0))
        self.fumaca.desenhar(tela)

        #quadro atual da animação, vai de 0 até o último e volta pro começo
        indice_quadro = int(self.tempo_animacao / TEMPO_POR_QUADRO)

        for inimigo in self.inimigos:
            tipo = type(inimigo).__name__
            if inimigo.tempo_congelado > 0 and tipo in self.sprites_congelados: #inimigo congelado
                quadro = self.sprites_congelados[tipo]
            elif tipo in self.animacoes: #inimigo normal
                quadros = self.animacoes[tipo]
                quadro = quadros[indice_quadro % len(quadros)]
            else:
                cor, raio = CIRCULOS_INIMIGOS[tipo]
                pygame.draw.circle(tela, cor, inimigo.posicao, raio)
                pygame.draw.circle(tela, BLACK, inimigo.posicao, raio, 2)
                self.desenhar_barra_vida(tela, inimigo)
                continue

            # Centraliza o sprite na posicao do inimigo
            tela.blit(quadro, quadro.get_rect(center=inimigo.posicao))

            # Barra de vida
            self.desenhar_barra_vida(tela, inimigo)

        # area do congelamento
        if isinstance(self.heroi_ativo, Feiticeira) and self.heroi_ativo.tempo_area_ult > 0:
            heroi = self.heroi_ativo
            superficie = pygame.Surface((heroi.alcance * 2, heroi.alcance * 2),pygame.SRCALPHA)
            pygame.draw.circle(superficie, (100, 180, 255, 45), (heroi.alcance, heroi.alcance), heroi.alcance)
            tela.blit(superficie,(heroi.posicao.x - heroi.alcance, heroi.posicao.y - heroi.alcance))
            self.criar_particulas_gelo(self.heroi_ativo)
            self.desenhar_particulas_gelo(tela)

        if self.heroi_ativo != None:
            self.desenhar_telecinese(tela)
            self.heroi_ativo.desenhar_acordado(tela,pygame.mouse.get_pos())
        for heroi in self.herois:
            heroi.desenhar(tela)
        for projetil in self.projeteis:
            projetil.desenhar(tela)
        for ult in self.ults:
            ult.desenhar(tela)

        #o HUD vem por último para ficar por cima de tudo
        self.hud.desenhar(tela, self.vida_jogador, self.moedas, self.waves.numero_da_fase, len(Fases))
        energia_hud = 1.0 - (self.cooldown_troca / COOLDOWN_TROCA)
        self.hud.desenhar(tela, self.vida_jogador, self.moedas, self.waves.numero_da_fase, len(Fases))
        self.hud_herois.desenhar(tela, self.herois, self.heroi_ativo, energia_hud, self.cooldown_troca)

    def desenhar_telecinese(self, tela):
        #linha pontilhada da torre ate o heroi acordado
        inicio = pygame.Vector2(TORRE)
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

    def criar_particulas_gelo(self, heroi):
        for i in range(2):
            angulo = random.uniform(0, 6.28)
            distancia = random.uniform(0, heroi.alcance)

            x = heroi.posicao.x + distancia * math.cos(angulo)
            y = heroi.posicao.y + distancia * math.sin(angulo)

            self.particulas_gelo.append([
                x, y,
                random.uniform(-0.5, 0.5),
                random.uniform(-1.5, -0.3),
                random.randint(20, 50),
                random.randint(1, 2)
            ])

    def desenhar_particulas_gelo(self, tela):
        for particula in self.particulas_gelo[:]:
            particula[0] += particula[2]
            particula[1] += particula[3]
            particula[4] -= 1

            pygame.draw.circle(tela, (255, 255, 255), (int(particula[0]), int(particula[1])), particula[5])

            if particula[4] <= 0:
                self.particulas_gelo.remove(particula)