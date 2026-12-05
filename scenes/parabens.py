import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, FONTS_PATH, BLACK
from .cena_base import CenaBase
from .menu import Botao

FONTE = f"{FONTS_PATH}/VT323-Regular.ttf"
COR_DOURADO = (245, 190, 70)
COR_TEXTO = (240, 240, 245)

#cada item é uma linha da mensagem (quebrei na mão pra caber na tela)
LINHAS = [
    "Você exorcizou a Perna Cabeluda",
    "que estava possuindo o Mago Merlin",
    "e salvou a Vila Universitária das trevas!",
]


class Parabens(CenaBase):
    def __init__(self):
        super().__init__()
        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.escurecer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.escurecer.fill((0, 0, 0, 150))  #véu escuro pro texto ficar legível em cima do fundo
        self.fonte_titulo = pygame.font.Font(FONTE, 130)
        self.fonte_texto = pygame.font.Font(FONTE, 56)
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", SCREEN_WIDTH // 2, 620)

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN and (evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE):
                self.proxima_cena = "menu"
            if self.botao_voltar.clicado(evento):
                self.proxima_cena = "menu"

    def escrever(self, tela, texto, fonte, cor, centro):
        #texto com sombra preta atrás, igual ao nome da fase no jogo.py
        sombra = fonte.render(texto, False, BLACK)
        escrito = fonte.render(texto, False, cor)
        tela.blit(sombra, sombra.get_rect(center=(centro[0] + 3, centro[1] + 3)))
        tela.blit(escrito, escrito.get_rect(center=centro))

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))
        tela.blit(self.escurecer, (0, 0))
        self.escrever(tela, "Parabéns!", self.fonte_titulo, COR_DOURADO, (SCREEN_WIDTH // 2, 200))
        for i in range(len(LINHAS)):
            self.escrever(tela, LINHAS[i], self.fonte_texto, COR_TEXTO, (SCREEN_WIDTH // 2, 340 + i * 60))
        self.botao_voltar.desenhar_botao(tela)