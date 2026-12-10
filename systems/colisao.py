#colisão dos heróis com os limites do mapa e com os obstáculos (árvores, casas, torre, pedras)
import pygame

LARGURA_PES = 24  #a caixa de colisão é só nos pés, assim o herói passa "atrás" da copa da árvore
ALTURA_PES = 12
DESLOCAMENTO_PES = 22  #quanto abaixo do centro do sprite ficam os pés (o anel de seleção fica em y + 18)

COR_DEBUG_LIMITE = (60, 255, 60)
COR_DEBUG_OBSTACULO = (255, 60, 60)
COR_DEBUG_PES = (60, 160, 255)


class Colisao:
    def __init__(self, limites, obstaculos):
        self.limites = pygame.Rect(limites)  #lista do mapas.py
        self.obstaculos = []
        for obstaculo in obstaculos:
            self.obstaculos.append(pygame.Rect(obstaculo))
        self.caixas_animais = []  #bichos que ainda bloqueiam, muda a cada fase (o camelo some com a corrupção)

    def atualizar_animais(self, caixas):
        self.caixas_animais = caixas

    def caixa_pes(self, posicao):
        caixa = pygame.Rect(0, 0, LARGURA_PES, ALTURA_PES)
        caixa.center = (round(posicao.x), round(posicao.y + DESLOCAMENTO_PES))
        return caixa

    def livre(self, posicao):
        caixa = self.caixa_pes(posicao)
        if self.limites.contains(caixa) == False:  #saiu do mapa
            return False
        for obstaculo in self.obstaculos + self.caixas_animais:
            if caixa.colliderect(obstaculo) == True:
                return False
        return True

    def mover(self, posicao_antiga, posicao_nova):
        #tenta o movimento inteiro, se bater tenta só o x e depois só o y (o herói desliza na parede)
        if self.livre(posicao_nova) == True:
            return posicao_nova
        so_x = pygame.Vector2(posicao_nova.x, posicao_antiga.y)
        if self.livre(so_x) == True:
            return so_x
        so_y = pygame.Vector2(posicao_antiga.x, posicao_nova.y)
        if self.livre(so_y) == True:
            return so_y
        return posicao_antiga

    def desenhar_debug(self, tela, herois):
        pygame.draw.rect(tela, COR_DEBUG_LIMITE, self.limites, 2)
        for obstaculo in self.obstaculos + self.caixas_animais:
            pygame.draw.rect(tela, COR_DEBUG_OBSTACULO, obstaculo, 2)
        for heroi in herois:
            pygame.draw.rect(tela, COR_DEBUG_PES, self.caixa_pes(heroi.posicao), 2)