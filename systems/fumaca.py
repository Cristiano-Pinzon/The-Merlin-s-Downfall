#fumaça animada das chaminés: cada chaminé solta "bolinhas" que sobem, balançam, crescem e somem
import math
import random
import pygame

#topo de cada chaminé no mapa (onde a fumaça nasce)
CHAMINES = [
    (638, 68),
    (810, 76),
    (1014, 76),
    (1254, 55),
    (1224, 667),
]

TAMANHO_PIXEL = 3  #a arte do mapa tem "pixels" de uns 3x3, a fumaça usa o mesmo tamanho
COR_CLARA = (192, 180, 166)
COR_SOMBRA = (148, 137, 124)

INTERVALO_BAFORADA = (0.25, 0.45)  #segundos entre uma bolinha e outra (sorteado entre os dois)
DURACAO = 3.0  #quanto tempo cada bolinha vive antes de sumir
VELOCIDADE_SUBIDA = 18  #pixels por segundo
BALANCO = 6  #quanto a fumaça balança para os lados no alto (pixels)
TRANSPARENCIA_INICIAL = 215


def criar_bolinha(raio):
    #desenha a bolinha pequena e depois aumenta sem suavizar, para ter cara de pixel art
    lado = raio * 2 + 2
    pequena = pygame.Surface((lado, lado), pygame.SRCALPHA)
    pygame.draw.circle(pequena, COR_SOMBRA, (raio + 1, raio + 1), raio)
    pygame.draw.circle(pequena, COR_CLARA, (raio, raio), raio)
    return pygame.transform.scale(pequena, (lado * TAMANHO_PIXEL, lado * TAMANHO_PIXEL))


class Baforada:
    def __init__(self, x, y):
        self.x_inicial = x
        self.y = y
        self.idade = 0.0
        self.fase_balanco = random.uniform(0, 2 * math.pi)  #cada bolinha balança um pouco diferente


class Fumaca:
    def __init__(self, chamines=CHAMINES):
        self.chamines = chamines
        self.bolinhas_por_tamanho = [criar_bolinha(raio) for raio in (2, 3, 3, 4)]
        self.baforadas = []
        self.cronometros = [random.uniform(*INTERVALO_BAFORADA) for _ in chamines]

        #adianta a animação para a fumaça já começar inteira, e não nascendo do zero
        for _ in range(int(DURACAO * 30)):
            self.atualizar(1 / 30)

    def atualizar(self, dt):
        #cada chaminé solta uma bolinha nova quando o cronômetro dela zera
        for i, (x, y) in enumerate(self.chamines):
            self.cronometros[i] -= dt
            if self.cronometros[i] <= 0:
                self.cronometros[i] = random.uniform(*INTERVALO_BAFORADA)
                self.baforadas.append(Baforada(x, y))

        for baforada in self.baforadas:
            baforada.idade += dt
            baforada.y -= VELOCIDADE_SUBIDA * dt

        #tira as que já sumiram
        self.baforadas = [b for b in self.baforadas if b.idade < DURACAO]

    def desenhar(self, tela):
        for baforada in self.baforadas:
            progresso = baforada.idade / DURACAO  #0 = acabou de sair, 1 = vai sumir

            #cresce conforme sobe
            indice = min(int(progresso * len(self.bolinhas_por_tamanho)), len(self.bolinhas_por_tamanho) - 1)
            bolinha = self.bolinhas_por_tamanho[indice]

            #balança mais quanto mais alto estiver
            deslocamento = math.sin(baforada.idade * 2.5 + baforada.fase_balanco) * BALANCO * progresso
            x = baforada.x_inicial + deslocamento
            #encaixa na grade de pixels do mapa, para não ficar "tremendo" entre pixels
            x = round(x / TAMANHO_PIXEL) * TAMANHO_PIXEL
            y = round(baforada.y / TAMANHO_PIXEL) * TAMANHO_PIXEL

            #some devagar no começo e mais rápido no final
            bolinha.set_alpha(int(TRANSPARENCIA_INICIAL * (1 - progresso ** 2)))
            tela.blit(bolinha, bolinha.get_rect(center=(x, y)))
