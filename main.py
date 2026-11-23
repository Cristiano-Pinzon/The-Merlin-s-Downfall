import pygame
from pygame.locals import *
from constants import *
from sys import exit

pygame.init()

tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("The Merlin's Downfall")
icone = pygame.image.load("assets/images/game_icon.jpg")
pygame.display.set_icon(icone)

logo = pygame.image.load('assets/images/game_logo.jpg').convert()
background = pygame.transform.scale(pygame.image.load('assets/images/initial_background.jpg').convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))

estado = 'menu'

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    if estado == 'menu':
        tela.blit(background, (0,0))
    pygame.display.update()

