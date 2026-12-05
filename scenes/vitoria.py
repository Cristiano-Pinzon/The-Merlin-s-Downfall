import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH
from .cena_base import CenaBase


class Vitoria(CenaBase):
    def __init__(self):
        super().__init__()
        imagem = pygame.image.load(f"{IMAGES_PATH}/scenes/vitoria.png").convert()
        self.imagem = pygame.transform.scale(imagem, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def tratar_eventos(self, eventos):
        for evento in eventos:
            #enter volta para o menu
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.proxima_cena = "selecao_mapa"

    def desenhar(self, tela):
        tela.blit(self.imagem, (0, 0))
