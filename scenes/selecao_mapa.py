import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, WHITE
from mapas import CENARIOS
from .cena_base import CenaBase
from .menu import Botao

LARGURA_MINIATURA = 360
ALTURA_MINIATURA = LARGURA_MINIATURA * SCREEN_HEIGHT // SCREEN_WIDTH  #mantém a proporção da tela (dá 222)
ESPACO = 60  #espaço entre as miniaturas
Y_MINIATURAS = 280
COR_DOURADO = (245, 190, 70)


class SelecaoMapa(CenaBase):
    def __init__(self):
        super().__init__()
        self.mapa_escolhido = None  #o main.py lê isso na hora de criar o Jogo

        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fonte_titulo = pygame.font.Font(None, 72)
        self.fonte_nome = pygame.font.Font(None, 48)
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", SCREEN_WIDTH // 2, 620)

        self.nomes = list(CENARIOS)  #["vila", "montanha", "deserto"], na ordem do mapas.py
        largura_total = len(self.nomes) * LARGURA_MINIATURA + (len(self.nomes) - 1) * ESPACO
        x_inicial = (SCREEN_WIDTH - largura_total) // 2  #centraliza o grupo na tela

        self.miniaturas = []
        self.miniaturas_hover = []
        self.rects = []
        for i in range(len(self.nomes)):
            imagem = pygame.image.load(f"{IMAGES_PATH}/{CENARIOS[self.nomes[i]]['imagem']}").convert()
            normal = pygame.transform.scale(imagem, (LARGURA_MINIATURA, ALTURA_MINIATURA))
            hover = normal.copy()
            hover.fill((40, 40, 40), special_flags=pygame.BLEND_RGB_ADD)  #mesmo clareado do botão do menu
            self.miniaturas.append(normal)
            self.miniaturas_hover.append(hover)
            x = x_inicial + i * (LARGURA_MINIATURA + ESPACO)
            self.rects.append(pygame.Rect(x, Y_MINIATURAS, LARGURA_MINIATURA, ALTURA_MINIATURA))

    def escolher(self, indice):
        self.mapa_escolhido = self.nomes[indice]
        self.proxima_cena = "jogo"

    def tratar_eventos(self, eventos):
        teclas_numeros = [pygame.K_1, pygame.K_2, pygame.K_3]  #uma tecla por mapa
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.proxima_cena = "menu"
                for i in range(len(self.nomes)):
                    if evento.key == teclas_numeros[i]:
                        self.escolher(i)
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i in range(len(self.rects)):
                    if self.rects[i].collidepoint(evento.pos):
                        self.escolher(i)
            if self.botao_voltar.clicado(evento):
                self.proxima_cena = "menu"

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))

        titulo = self.fonte_titulo.render("Escolha o mapa", True, WHITE)
        tela.blit(titulo, titulo.get_rect(center=(SCREEN_WIDTH // 2, 160)))

        mouse = pygame.mouse.get_pos()
        for i in range(len(self.nomes)):
            rect = self.rects[i]
            if rect.collidepoint(mouse):
                tela.blit(self.miniaturas_hover[i], rect)
                pygame.draw.rect(tela, COR_DOURADO, rect, 4)  #borda dourada no mapa sob o mouse
            else:
                tela.blit(self.miniaturas[i], rect)
                pygame.draw.rect(tela, WHITE, rect, 2)

            nome = self.fonte_nome.render(f"{i + 1} - {self.nomes[i].capitalize()}", True, WHITE)
            tela.blit(nome, nome.get_rect(center=(rect.centerx, rect.bottom + 30)))

        self.botao_voltar.desenhar_botao(tela)