#números de dano que sobem sobre o inimigo e vão sumindo
import pygame
from constants import FONTS_PATH

DURACAO = 0.8       #segundos que o número fica na tela
VELOCIDADE = 40     #pixels por segundo que ele sobe
COR = (255, 220, 80)


class NumeroDano:
    def __init__(self, x, y, valor, fonte):
        self.x = x
        self.y = y
        self.tempo = DURACAO
        self.imagem = fonte.render(str(valor), False, COR)

    def atualizar(self, dt):
        self.y -= VELOCIDADE * dt
        self.tempo -= dt

    def acabou(self):
        return self.tempo <= 0

    def desenhar(self, tela):
        self.imagem.set_alpha(int(255 * self.tempo / DURACAO))  #vai ficando transparente
        tela.blit(self.imagem, self.imagem.get_rect(center=(self.x, self.y)))


class DanosFlutuantes:
    def __init__(self):
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 28)
        self.numeros = []

    def adicionar(self, x, y, valor):
        self.numeros.append(NumeroDano(x, y, valor, self.fonte))

    def atualizar(self, dt):
        for numero in self.numeros:
            numero.atualizar(dt)
        self.numeros = [n for n in self.numeros if not n.acabou()]

    def desenhar(self, tela):
        for numero in self.numeros:
            numero.desenhar(tela)