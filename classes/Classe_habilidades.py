import pygame
import random


class Chuva_De_Flechas():
    def __init__(self, centro, raio, dano):
        self.centro = pygame.Vector2(centro)
        self.raio = raio
        self.dano = dano
        self.ondas_restantes = 8
        self.intervalo = 0.15
        self.cronometro = 0.0
        self.flechas = []
        self.acabou = False

    def atualizar(self, tempo_por_frame, inimigos):
        self.cronometro -= tempo_por_frame
        if self.cronometro <= 0 and self.ondas_restantes > 0:
            self.cronometro = self.intervalo
            self.ondas_restantes -= 1

            for inimigo in inimigos:
                if self.centro.distance_to(inimigo.posicao) <= self.raio:
                    inimigo.dano_recebido_pelo_inimigo(self.dano) # todo mundo dentro do circulo leva dano

            for i in range(6):
                angulo = random.uniform(0, 360)
                distancia = self.raio * random.random() ** 0.5
                ponto = self.centro + pygame.Vector2(1, 0).rotate(angulo) * distancia
                self.flechas.append([ponto.x, ponto.y - 120, ponto.y])

        nova_lista = []
        for flecha in self.flechas:
            flecha[1] += 700 * tempo_por_frame
            if flecha[1] < flecha[2]:
                nova_lista.append(flecha)
        self.flechas = nova_lista

        if self.ondas_restantes == 0 and len(self.flechas) == 0:
            self.acabou = True

    def desenhar(self, tela):
        area = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
        pygame.draw.circle(area, (255, 200, 80, 50), (self.raio, self.raio), self.raio)
        tela.blit(area, (self.centro.x - self.raio, self.centro.y - self.raio))
        for flecha in self.flechas:
            x = int(flecha[0])
            y = int(flecha[1])
            pygame.draw.line(tela, (120, 80, 40), (x, y - 14), (x, y), 2)
            pygame.draw.circle(tela, (220, 220, 220), (x, y), 2)
