import pygame


class Projetil():
    def __init__(self, posicao, alvo, dano, velocidade, tipo):
        self.posicao = pygame.Vector2(posicao)
        self.alvo = alvo
        self.dano = dano
        self.velocidade = velocidade
        self.tipo = tipo
        self.direcao = pygame.Vector2(0, 1)
        self.acabou = False

    def mover(self, tempo_por_frame):
        if self.alvo.esta_vivo() == False or self.alvo.fim == True:
            self.acabou = True # alvo morreu ou chegou na torre, tiro some
            return

        caminho = self.alvo.posicao - self.posicao # igual o mudar_posicao_inimigo
        quanto_falta = caminho.length()
        passo = self.velocidade * tempo_por_frame

        if quanto_falta <= passo:
            self.alvo.dano_recebido_pelo_inimigo(self.dano)
            self.acabou = True
        else:
            self.direcao = caminho.normalize()
            self.posicao += self.direcao * passo

    def desenhar(self, tela):
        if self.tipo == "pedra":
            pygame.draw.circle(tela, (90, 90, 90), self.posicao, 5)
            pygame.draw.circle(tela, (160, 160, 160), self.posicao, 3)
        else:
            ponta = self.posicao + self.direcao * 8
            cauda = self.posicao - self.direcao * 8
            pygame.draw.line(tela, (120, 80, 40), cauda, ponta, 2)
            pygame.draw.circle(tela, (220, 220, 220), ponta, 2)
