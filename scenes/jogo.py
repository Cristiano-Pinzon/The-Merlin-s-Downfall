import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH
from .cena_base import CenaBase


class Jogo(CenaBase):
    def __init__(self):
        super().__init__()
        mapa = pygame.image.load(f"{IMAGES_PATH}/map.jpeg").convert()
        self.mapa = pygame.transform.scale(mapa, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                #teste: atalhos para checar a troca de cenas.
                if evento.key == pygame.K_v:
                    self.proxima_cena = "vitoria"
                elif evento.key == pygame.K_g:
                    self.proxima_cena = "game_over"

    def atualizar(self, dt):
        #aqui entra a lógica da partida -> o que vai mudar a tela
        pass

    def desenhar(self, tela):
        tela.blit(self.mapa, (0, 0))
