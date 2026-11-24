import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH
from .cena_base import CenaBase


class Menu(CenaBase):
    def __init__(self):
        super().__init__()
        #carrega a imagem uma vez só (nunca dentro do loop) e ajusta pro tamanho da tela
        imagem = pygame.image.load(f"{IMAGES_PATH}/scenes/menu.png").convert()
        self.imagem = pygame.transform.scale(imagem, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def tratar_eventos(self, eventos):
        for evento in eventos:
            #enter começa o jogo
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.proxima_cena = "jogo"

    def desenhar(self, tela):
        tela.blit(self.imagem, (0, 0))
