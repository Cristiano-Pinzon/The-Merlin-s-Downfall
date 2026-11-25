import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, WAYPOINTS, VIDA_JOGADOR, MOEDAS_INICIAIS, BLACK
from classes.Waves_de_inimigos import Waves_de_Inimigos, Fases
from systems.hud import Hud
from systems.fumaca import Fumaca
from .cena_base import CenaBase

#sprites de andar de cada inimigo: (arquivo com os quadros lado a lado, quantos quadros tem)
SPRITES_INIMIGOS = {
    "Goblin": ("goblin/walking.png", 4),
    "Monstro_Sombrio": ("monstro_sombrio/walking.png", 4),
}
ESCALA_SPRITES = 1.0  #1.0 = tamanho original; números inteiros (1, 2...) deixam o pixel art mais nítido
TEMPO_POR_QUADRO = 0.15  #segundos que cada quadro da animação fica na tela

#provisório: quem ainda não tem sprite é desenhado como um círculo (cor, raio)
CIRCULOS_INIMIGOS = {
    "Chefe_Da_Fase": ((220, 50, 50), 18),
    "Merlin": ((50, 120, 255), 24),
}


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

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                #teste: atalhos para checar a troca de cenas.
                #(o game over de verdade, quando a vida zera, fica no atualizar)
                if evento.key == pygame.K_v:
                    self.proxima_cena = "vitoria"
                elif evento.key == pygame.K_g:
                    self.proxima_cena = "game_over"

    def atualizar(self, dt):
        self.tempo_animacao += dt
        self.fumaca.atualizar(dt)

        #faz nascer o próximo inimigo da fila, quando der o tempo
        novo_inimigo = self.waves.surgimento_inimigos(dt)
        if novo_inimigo:
            self.inimigos.append(novo_inimigo)

        #anda com cada inimigo e vê quem chegou na torre
        for inimigo in self.inimigos:
            inimigo.mudar_posicao_inimigo(dt)
            if inimigo.fim:
                self.vida_jogador = max(0, inimigo.dano_causado_pelo_inimigo(self.vida_jogador))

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
        tela.blit(self.mapa, (0, 0))
        self.fumaca.desenhar(tela)

        #quadro atual da animação, vai de 0 até o último e volta pro começo
        indice_quadro = int(self.tempo_animacao / TEMPO_POR_QUADRO)

        for inimigo in self.inimigos:
            tipo = type(inimigo).__name__
            if tipo in self.animacoes:
                quadros = self.animacoes[tipo]
                quadro = quadros[indice_quadro % len(quadros)]
                #centraliza o sprite na posição do inimigo
                tela.blit(quadro, quadro.get_rect(center=inimigo.posicao))
            else:
                cor, raio = CIRCULOS_INIMIGOS[tipo]
                pygame.draw.circle(tela, cor, inimigo.posicao, raio)
                pygame.draw.circle(tela, BLACK, inimigo.posicao, raio, 2)
            self.desenhar_barra_vida(tela, inimigo)

        #o HUD vem por último para ficar por cima de tudo
        self.hud.desenhar(tela, self.vida_jogador, self.moedas, self.waves.numero_da_fase, len(Fases))

    def desenhar_barra_vida(self, tela, inimigo):
        #barrinha de vida em cima do inimigo, vai diminuindo conforme ele toma dano
        x = inimigo.posicao[0] - 15
        y = inimigo.posicao[1] - 30
        porcentagem = inimigo.vida_atual / inimigo.vida_maxima
        pygame.draw.rect(tela, BLACK, (x - 1, y - 1, 32, 6))
        pygame.draw.rect(tela, (120, 20, 20), (x, y, 30, 4))
        pygame.draw.rect(tela, (60, 200, 60), (x, y, int(30 * porcentagem), 4))
