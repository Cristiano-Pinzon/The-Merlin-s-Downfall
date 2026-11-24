import pygame
from pygame.locals import *
from constants import *
from sys import exit

pygame.init()

tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("The Merlin's Downfall")

icone = pygame.image.load("assets/images/game_icon.jpg")
logo = pygame.image.load('assets/images/game_logo.jpg').convert()
background = pygame.transform.scale(pygame.image.load('assets/images/initial_background.jpg').convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_icon(icone)

fonte_botao = pygame.font.Font(None, 48)
fonte_texto = pygame.font.Font(None, 36)

class Botao:
    def __init__(self, texto, centro_x, y, largura=300, altura=64):
        self.texto = texto
        self.rect = pygame.Rect(0,0, largura, altura)
        self.rect.centerx = centro_x
        self.rect.y = y
    
    def desenhar_botao(self, tela):
        mouse = pygame.mouse.get_pos()
        passando_por_cima = self.rect.collidepoint(mouse)
        cor = ROXO_CLARO if passando_por_cima else ROXO_ESCURO
        pygame.draw.rect(tela, (230, 210, 255), self.rect, 3, border_radius=12)
        pygame.draw.rect(tela, cor, self.rect, border_radius=12)
        img = fonte_botao.render(self.texto, True, WHITE)
        tela.blit(img, img.get_rect(center=self.rect.center))

    def clicado(self, evento):
        return (evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1and self.rect.collidepoint(evento.pos))

centro_tela = SCREEN_WIDTH // 2
botoes = {
    'Jogar' : Botao("Jogar", centro_tela, 280),
    "Como_jogar": Botao("Como Jogar", centro_tela, 360),
    "Creditos": Botao("Créditos", centro_tela, 440),
    "Sair": Botao("Sair", centro_tela, 520)
}
botao_back = Botao('Voltar', centro_tela, 620)

def texto_centralizado(texto, y, fonte=fonte_texto, cor=WHITE):
    img = fonte.render(texto, True, cor)
    tela.blit(img, img.get_rect(center=(SCREEN_WIDTH // 2, y)))



estado = 'menu'

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    if estado == 'menu':
        tela.blit(background, (0,0))
        for botao in botoes:
            botoes[botao].desenhar_botao(tela)


    pygame.display.update()

