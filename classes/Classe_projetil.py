import pygame


class Projetil():
    def __init__(self, posicao, alvo, dano, velocidade, tipo):
        self.posicao = pygame.Vector2(posicao)
        self.alvo = alvo
        self.dano = dano
        self.velocidade = velocidade
        self.tipo = tipo
        self.direcao = pygame.Vector2(0, 1)
        self.angulo = 0.0
        self.acabou = False

        if self.tipo == "corte":
            caminho = self.alvo.posicao - self.posicao
            if caminho.length() > 0:
                self.direcao = caminho.normalize()
            self.alvo.dano_recebido_pelo_inimigo(self.dano)
            self.tempo_vida = 0.12
            self.tempo_max = 0.12

    def mover(self, tempo_por_frame):
        if self.tipo == "corte":
            self.tempo_vida -= tempo_por_frame
            if self.tempo_vida <= 0:
                self.acabou = True
            return

        if self.alvo.esta_vivo() == False or self.alvo.fim == True:
            self.acabou = True # alvo morreu ou chegou na torre, tiro some
            return

        self.angulo = (self.angulo + 900 * tempo_por_frame) % 360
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
        if self.tipo == "shuriken":
            x = int(self.posicao.x)
            y = int(self.posicao.y)
            brilho = pygame.Vector2(1, 0).rotate(self.angulo * 2) * 6
            pygame.draw.line(tela, (215, 225, 235), (x - brilho.x, y - brilho.y), (x + brilho.x, y + brilho.y), 2)
            pygame.draw.line(tela, (215, 225, 235), (x + brilho.y, y - brilho.x), (x - brilho.y, y + brilho.x), 2)
            pygame.draw.circle(tela, (80, 90, 105), (x, y), 2)
        elif self.tipo == "orbe_azul":
            x = int(self.posicao.x)
            y = int(self.posicao.y)
            pygame.draw.circle(tela, (50, 135, 255), (x, y), 5)
            pygame.draw.circle(tela, (150, 225, 255), (x, y), 3)
            pygame.draw.circle(tela, (240, 250, 255), (x - 1, y - 1), 1)
        elif self.tipo == "luz_sagrada":
            x = int(self.posicao.x)
            y = int(self.posicao.y)
            pontos = [(x, y - 6), (x + 4, y), (x, y + 6), (x - 4, y)]
            pygame.draw.polygon(tela, (255, 200, 40), pontos)
            pygame.draw.polygon(tela, (255, 250, 200), [(x, y - 3), (x + 2, y), (x, y + 3), (x - 2, y)])
        elif self.tipo == "corte":
            progresso = 1.0 - max(0.0, self.tempo_vida / self.tempo_max)
            centro = self.alvo.posicao
            p1 = centro + pygame.Vector2(-12, -12)
            p2 = p1.lerp(centro + pygame.Vector2(12, 12), min(1.0, progresso * 1.5))
            pygame.draw.line(tela, (240, 250, 255), p1, p2, 2)
        else:
            ponta = self.posicao + self.direcao * 8
            cauda = self.posicao - self.direcao * 8
            pygame.draw.line(tela, (120, 80, 40), cauda, ponta, 2)
            pygame.draw.circle(tela, (220, 220, 220), ponta, 2)