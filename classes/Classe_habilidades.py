import pygame
import random
import math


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


class Onda_Congelante():
    def __init__(self, centro, raio, duracao=3.0):
        self.centro = pygame.Vector2(centro)
        self.raio = raio
        self.duracao = duracao
        self.particulas = []
        self.acabou = False

    def atualizar(self, tempo_por_frame, inimigos):
        self.duracao -= tempo_por_frame

        if self.duracao > 0:
            for _ in range(2):
                angulo = random.uniform(0, 6.28)
                distancia = random.uniform(0, self.raio)
                x = self.centro.x + distancia * math.cos(angulo)
                y = self.centro.y + distancia * math.sin(angulo)
                self.particulas.append([
                    x, y,
                    random.uniform(-0.5, 0.5),
                    random.uniform(-1.5, -0.3),
                    random.randint(20, 50),
                    random.randint(1, 2)
                ])

        for particula in self.particulas[:]:
            particula[0] += particula[2]
            particula[1] += particula[3]
            particula[4] -= 1
            if particula[4] <= 0:
                self.particulas.remove(particula)

        if self.duracao <= 0 and len(self.particulas) == 0:
            self.acabou = True

    def desenhar(self, tela):
        if self.duracao > 0:
            superficie = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
            pygame.draw.circle(superficie, (100, 180, 255, 45), (self.raio, self.raio), self.raio)
            tela.blit(superficie, (self.centro.x - self.raio, self.centro.y - self.raio))

        for particula in self.particulas:
            pygame.draw.circle(tela, (255, 255, 255), (int(particula[0]), int(particula[1])), particula[5])

class Aura_Frenesi():
    def __init__(self, centro, raio, herois, duracao=5.0):
        self.centro = pygame.Vector2(centro)
        self.raio = raio
        self.herois = herois
        self.duracao = duracao
        self.particulas = []
        self.acabou = False

    def atualizar(self, tempo_por_frame, inimigos):
        self.duracao -= tempo_por_frame

        if self.duracao > 0:
            # Dobra a velocidade de recarga de todos os herois aliados dentro da aura
            for heroi in self.herois:
                if self.centro.distance_to(heroi.posicao) <= self.raio:
                    heroi.cronometro = max(0.0, heroi.cronometro - tempo_por_frame)

            # Gera particulas douradas subindo na area
            for _ in range(2):
                angulo = random.uniform(0, 6.28)
                distancia = random.uniform(0, self.raio)
                x = self.centro.x + distancia * math.cos(angulo)
                y = self.centro.y + distancia * math.sin(angulo)
                self.particulas.append([
                    x, y,
                    random.uniform(-0.3, 0.3),
                    random.uniform(-1.8, -0.5),
                    random.randint(25, 55),
                    random.randint(1, 3)
                ])

        for particula in self.particulas[:]:
            particula[0] += particula[2]
            particula[1] += particula[3]
            particula[4] -= 1
            if particula[4] <= 0:
                self.particulas.remove(particula)

        if self.duracao <= 0 and len(self.particulas) == 0:
            self.acabou = True

    def desenhar(self, tela):
        if self.duracao > 0:
            superficie = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
            pygame.draw.circle(superficie, (255, 215, 70, 45), (self.raio, self.raio), self.raio)
            pygame.draw.circle(superficie, (255, 235, 130, 110), (self.raio, self.raio), self.raio, 2)
            tela.blit(superficie, (self.centro.x - self.raio, self.centro.y - self.raio))

            # Mesmo tamanho (40x16), espessura (2) e posicao (x - 20, y + 18) do circulo de selecao
            for heroi in self.herois:
                if self.centro.distance_to(heroi.posicao) <= self.raio:
                    pygame.draw.ellipse(
                        tela,
                        (255, 220, 80),
                        (int(heroi.posicao.x) - 20, int(heroi.posicao.y) + 18, 40, 16),
                        2
                    )

        for particula in self.particulas:
            pygame.draw.circle(tela, (255, 240, 150), (int(particula[0]), int(particula[1])), particula[5])


class Tornado_De_Shurikens():
    def __init__(self, ninja, raio, dano, duracao=2.5):
        self.ninja = ninja
        self.centro = pygame.Vector2(ninja.posicao)
        self.raio = raio
        self.dano = dano
        self.duracao = duracao
        self.angulo_giro = 0.0
        self.intervalo_disparo = 0.12
        self.cronometro_disparo = 0.0
        self.shurikens = []
        self.direcoes_giradas = ["south", "east", "north", "west"]
        self.acabou = False

    def atualizar(self, tempo_por_frame, inimigos):
        self.centro = pygame.Vector2(self.ninja.posicao)
        self.duracao -= tempo_por_frame
        self.angulo_giro = (self.angulo_giro + 900 * tempo_por_frame) % 360

        if self.duracao > 0:
            indice_dir = int(self.angulo_giro // 90) % 4
            self.ninja.direcao = self.direcoes_giradas[indice_dir]

            self.cronometro_disparo -= tempo_por_frame
            if self.cronometro_disparo <= 0:
                self.cronometro_disparo = self.intervalo_disparo
                for i in range(4):
                    ang = (self.angulo_giro + i * 90) % 360
                    vel = pygame.Vector2(1, 0).rotate(ang) * 520
                    self.shurikens.append([pygame.Vector2(self.centro), vel, set()])

        novos_shurikens = []
        for s in self.shurikens:
            s[0] += s[1] * tempo_por_frame
            for inimigo in inimigos:
                if id(inimigo) not in s[2] and s[0].distance_to(inimigo.posicao) <= 18:
                    inimigo.dano_recebido_pelo_inimigo(self.dano)
                    s[2].add(id(inimigo))
            if self.centro.distance_to(s[0]) <= self.raio:
                novos_shurikens.append(s)
        self.shurikens = novos_shurikens

        if self.duracao <= 0 and len(self.shurikens) == 0:
            self.acabou = True

    def desenhar(self, tela):
        if self.duracao > 0:
            area = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
            pygame.draw.circle(area, (170, 210, 240, 35), (self.raio, self.raio), self.raio)
            pygame.draw.circle(area, (200, 230, 255, 95), (self.raio, self.raio), self.raio, 2)
            tela.blit(area, (self.centro.x - self.raio, self.centro.y - self.raio))

        for s in self.shurikens:
            x = int(s[0].x)
            y = int(s[0].y)
            brilho = pygame.Vector2(1, 0).rotate(self.angulo_giro * 2) * 6
            pygame.draw.line(tela, (215, 225, 235), (x - brilho.x, y - brilho.y), (x + brilho.x, y + brilho.y), 2)
            pygame.draw.line(tela, (215, 225, 235), (x + brilho.y, y - brilho.x), (x - brilho.y, y + brilho.x), 2)
            pygame.draw.circle(tela, (80, 90, 105), (x, y), 2)