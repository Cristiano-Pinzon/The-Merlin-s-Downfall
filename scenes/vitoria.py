import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH
from .cena_base import CenaBase


class Vitoria(CenaBase):
    def __init__(self):
        super().__init__()
        imagem = pygame.image.load(f"{IMAGES_PATH}/scenes/vitoria.png").convert()
        self.imagem = pygame.transform.scale(imagem, (SCREEN_WIDTH, SCREEN_HEIGHT))
        #o botão já vem desenhado na imagem, aqui é só a área clicável dele
        self.area_botao = pygame.Rect(0, 0, 576, 68)
        self.area_botao.center = (SCREEN_WIDTH // 2, 762)

    def tratar_eventos(self, eventos):
        for evento in eventos:
            #enter ou clique no botão vai para a seleção de mapa
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.proxima_cena = "selecao_mapa"
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1 and self.area_botao.collidepoint(evento.pos):
                self.proxima_cena = "selecao_mapa"

    def desenhar(self, tela):
        tela.blit(self.imagem, (0, 0))
