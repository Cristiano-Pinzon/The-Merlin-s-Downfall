import pygame
from pygame.locals import *
from constants import *
from scenes.menu import *
from sys import exit

pygame.init()

icone = pygame.image.load("assets/images/game_icon.jpg")
background = pygame.transform.scale(pygame.image.load('assets/images/menu/initial_background.jpg').convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("The Merlin's Downfall")
pygame.display.set_icon(icone)

estado = 'menu'

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    if estado == 'menu':
        tela.blit(background, (0,0))
        tela.blit(logo, logo_rect)
        for botao in botoes:
            botoes[botao].desenhar_botao(tela)


    pygame.display.update()

