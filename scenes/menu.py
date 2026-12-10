import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, SOUNDS_PATH, WHITE
from .cena_base import CenaBase


class Botao:
    def __init__(self, img_normal, centro_x, y):
        self.img_normal = pygame.image.load(img_normal).convert_alpha()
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
        return (evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1 and self.rect.collidepoint(evento.pos))


class Menu(CenaBase):
    def __init__(self):
        super().__init__()
        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))

        logo = pygame.image.load(f"{IMAGES_PATH}/menu/game_logo_new2.png").convert_alpha()
        logo_largura = 600
        logo_altura = logo_largura * logo.get_height() // logo.get_width()
        self.logo = pygame.transform.scale(logo, (logo_largura, logo_altura))
        self.logo_rect = self.logo.get_rect(center=(SCREEN_WIDTH // 2, 190))

        self.fonte_botao = pygame.font.Font(None, 48)
        self.fonte_texto = pygame.font.Font(None, 36)

        centro_tela = SCREEN_WIDTH // 2
        self.botoes = {
            "Jogar": Botao(f"{IMAGES_PATH}/menu/botao_jogar.png", centro_tela, 380),
            "Como_jogar": Botao(f"{IMAGES_PATH}/menu/botao_como_jogar.png", centro_tela, 460),
            "Creditos": Botao(f"{IMAGES_PATH}/menu/botao_creditos.png", centro_tela, 540),
            "Sair": Botao(f"{IMAGES_PATH}/menu/botao_sair.png", centro_tela, 620),
        }
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", centro_tela, 620)

        #só começa a música se ela ainda não estiver tocando (ex: voltando do game over)
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()  #em alguns pcs o pygame.init() não liga o som sozinho
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(f"{SOUNDS_PATH}/menu_music.mp3")
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)
        except pygame.error:
            pass  #sem som o jogo continua

    def tratar_eventos(self, eventos):
        for evento in eventos:
            #enter também começa o jogo
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.proxima_cena = "selecao_mapa"
            if self.botoes["Jogar"].clicado(evento):
                self.proxima_cena = "selecao_mapa"
            if self.botoes["Como_jogar"].clicado(evento):
                self.proxima_cena = "como_jogar"
            if self.botoes["Sair"].clicado(evento):
                #o main.py já fecha o jogo quando recebe QUIT
                pygame.event.post(pygame.event.Event(pygame.QUIT))
            if self.botoes["Creditos"].clicado(evento):
                self.proxima_cena = "creditos"

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))
        tela.blit(self.logo, self.logo_rect)
        for botao in self.botoes.values():
            botao.desenhar_botao(tela)

    def texto_centralizado(self, tela, texto, y, fonte=None, cor=WHITE):
        fonte = fonte or self.fonte_texto
        img = fonte.render(texto, True, cor)
        tela.blit(img, img.get_rect(center=(SCREEN_WIDTH // 2, y)))
