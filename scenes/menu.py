import pygame
from constants import *

logo = pygame.image.load('assets/images/menu/game_logo_new2.png').convert_alpha()
logo_largura = 600
logo_altura = logo_largura * logo.get_height() // logo.get_width()
logo = pygame.transform.scale(logo, (logo_largura, logo_altura))
logo_rect = logo.get_rect(center=(SCREEN_WIDTH // 2, 190))

fonte_botao = pygame.font.Font(None, 48)
fonte_texto = pygame.font.Font(None, 36)

pygame.mixer.music.load("assets/sounds/menu_music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

class Botao:
    def __init__(self, img_normal, centro_x, y):
        self.img_normal = pygame.image.load(img_normal)
        self.img_hover = self.img_normal.copy()
        self.img_hover.fill((40, 40, 40), special_flags=pygame.BLEND_RGB_ADD)
        self.rect = self.img_normal.get_rect()
        self.rect.centerx = centro_x
        self.rect.y = y
    
    def desenhar_botao(self, tela):
        mouse = pygame.mouse.get_pos()
        passando_por_cima = self.rect.collidepoint(mouse)
        img = self.img_hover if passando_por_cima else self.img_normal
        tela.blit(img, self.rect)

    def clicado(self, evento):
        return (evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1and self.rect.collidepoint(evento.pos))

centro_tela = SCREEN_WIDTH // 2
botoes = {
    'Jogar' : Botao("assets/images/menu/botao_jogar.png", centro_tela, 380),
    "Como_jogar": Botao("assets/images/menu/botao_como_jogar.png", centro_tela, 460),
    "Creditos": Botao("assets/images/menu/botao_creditos.png", centro_tela, 540),
    "Sair": Botao("assets/images/menu/botao_sair.png", centro_tela, 620)
}
botao_back = Botao('assets/images/menu/botao_voltar.png', centro_tela, 620)

def texto_centralizado(texto, y, fonte=fonte_texto, cor=WHITE):
    img = fonte.render(texto, True, cor)
    tela.blit(img, img.get_rect(center=(SCREEN_WIDTH // 2, y)))