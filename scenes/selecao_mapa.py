import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, FONTS_PATH, WHITE, BLACK
from mapas import CENARIOS
from systems.progresso import desbloqueado
from .cena_base import CenaBase
from .menu import Botao

FONTE = f"{FONTS_PATH}/VT323-Regular.ttf"  #pra trocar a fonte da tela é só mudar o nome do arquivo aqui
LARGURA_MINIATURA = 360
ALTURA_MINIATURA = LARGURA_MINIATURA * SCREEN_HEIGHT // SCREEN_WIDTH  #mantém a proporção da tela (dá 222)
ESPACO = 60  #espaço entre as miniaturas
Y_MINIATURAS = 280
COR_DOURADO = (245, 190, 70)
COR_CINZA = (130, 130, 140)


class SelecaoMapa(CenaBase):
    def __init__(self):
        super().__init__()
        self.mapa_escolhido = None  #o main.py lê isso na hora de criar o Jogo

        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fonte_titulo = pygame.font.Font(FONTE, 96)
        self.fonte_nome = pygame.font.Font(FONTE, 56)
        self.fonte_status = pygame.font.Font(FONTE, 36)
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", SCREEN_WIDTH // 2, 680)

        self.nomes = list(CENARIOS)  #["vila", "montanha", "deserto"], na ordem do mapas.py
        largura_total = len(self.nomes) * LARGURA_MINIATURA + (len(self.nomes) - 1) * ESPACO
        x_inicial = (SCREEN_WIDTH - largura_total) // 2  #centraliza o grupo na tela

        self.miniaturas = []
        self.miniaturas_hover = []
        self.miniaturas_bloqueadas = []
        self.rects = []
        for i in range(len(self.nomes)):
            imagem = pygame.image.load(f"{IMAGES_PATH}/{CENARIOS[self.nomes[i]]['imagem']}").convert()
            normal = pygame.transform.scale(imagem, (LARGURA_MINIATURA, ALTURA_MINIATURA))
            hover = normal.copy()
            hover.fill((40, 40, 40), special_flags=pygame.BLEND_RGB_ADD)  #mesmo clareado do botão do menu
            bloqueada = pygame.transform.grayscale(normal)
            bloqueada.fill((90, 90, 90), special_flags=pygame.BLEND_MULT)  #cinza e escura
            self.miniaturas.append(normal)
            self.miniaturas_hover.append(hover)
            self.miniaturas_bloqueadas.append(bloqueada)
            x = x_inicial + i * (LARGURA_MINIATURA + ESPACO)
            self.rects.append(pygame.Rect(x, Y_MINIATURAS, LARGURA_MINIATURA, ALTURA_MINIATURA))

    def escolher(self, indice):
        if desbloqueado(self.nomes[indice]) == False:  #mapa bloqueado: clique e tecla não fazem nada
            return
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

    def escrever(self, tela, texto, fonte, cor, centro):
        #texto com sombra preta atrás, igual ao nome da fase no jogo.py
        sombra = fonte.render(texto, False, BLACK)
        escrito = fonte.render(texto, False, cor)
        tela.blit(sombra, sombra.get_rect(center=(centro[0] + 3, centro[1] + 3)))
        tela.blit(escrito, escrito.get_rect(center=centro))

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))
        self.escrever(tela, "Escolha o mapa", self.fonte_titulo, WHITE, (SCREEN_WIDTH // 2, 150))

        mouse = pygame.mouse.get_pos()
        for i in range(len(self.nomes)):
            rect = self.rects[i]
            nome = f"{i + 1} - {self.nomes[i].capitalize()}"

            if desbloqueado(self.nomes[i]) == False:
                tela.blit(self.miniaturas_bloqueadas[i], rect)
                pygame.draw.rect(tela, COR_CINZA, rect, 2)
                self.escrever(tela, "BLOQUEADO", self.fonte_nome, COR_CINZA, rect.center)
                self.escrever(tela, nome, self.fonte_nome, COR_CINZA, (rect.centerx, rect.bottom + 35))
                anterior = self.nomes[i - 1].capitalize()  #o mapa 1 nunca é bloqueado, então i - 1 é seguro
                self.escrever(tela, f"Zere {anterior} para liberar", self.fonte_status, COR_CINZA, (rect.centerx, rect.bottom + 75))
            else:
                if rect.collidepoint(mouse):
                    tela.blit(self.miniaturas_hover[i], rect)
                    pygame.draw.rect(tela, COR_DOURADO, rect, 4)  #borda dourada no mapa sob o mouse
                else:
                    tela.blit(self.miniaturas[i], rect)
                    pygame.draw.rect(tela, WHITE, rect, 2)
                self.escrever(tela, nome, self.fonte_nome, WHITE, (rect.centerx, rect.bottom + 35))

        self.botao_voltar.desenhar_botao(tela)