import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, FONTS_PATH, BLACK
from .cena_base import CenaBase
from .menu import Botao

FONTE = f"{FONTS_PATH}/VT323-Regular.ttf"
COR_DOURADO = (245, 190, 70)
COR_TEXTO = (240, 240, 245)
COR_DESTAQUE = (150, 200, 255)  #cor das teclas e nomes das ults

#cada coluna é uma lista de (tipo, texto). "titulo" fica dourado, "linha" é texto normal
#e "item" é tecla/nome em azul seguido da explicação (separados por " | ")
COLUNA_ESQUERDA = [
    ("titulo", "Objetivo"),
    ("linha", "Merlin foi possuído e manda hordas"),
    ("linha", "de criaturas contra a Torre."),
    ("linha", "Não deixe os inimigos chegarem na porta:"),
    ("linha", "cada um que entra tira vida da Torre."),
    ("linha", "Sobreviva às 10 fases para vencer."),
    ("espaco", ""),
    ("titulo", "Controles"),
    ("item", "1, 2, 3, 4 | acorda um herói (ou clique nele)"),
    ("item", "W A S D | move o herói acordado"),
    ("item", "Espaço | usa a habilidade especial (ult)"),
    ("item", "Upgrade | gasta moedas pra fortalecer"),
    ("item", "ESC | pausa   (M volta pro menu)"),
]

COLUNA_DIREITA = [
    ("titulo", "Heróis"),
    ("linha", "Os heróis começam como estátuas e atiram"),
    ("linha", "pedras fracas. Só um fica acordado por vez:"),
    ("linha", "ele anda e ataca com força total."),
    ("linha", "Trocar de herói tem espera de 5 segundos."),
    ("espaco", ""),
    ("item", "Arqueiro | Chuva de Flechas onde o mouse mira"),
    ("item", "Feiticeira | Onda Congelante ao redor dela"),
    ("item", "Ninja | Tornado de Shurikens em volta dele"),
    ("item", "Clérigo | Aura de Frenesi e cura a Torre"),
    ("espaco", ""),
    ("linha", "Inimigos derrotados dão moedas."),
    ("linha", "Zere um mapa para liberar o próximo."),
]


class ComoJogar(CenaBase):
    def __init__(self):
        super().__init__()
        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.escurecer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.escurecer.fill((0, 0, 0, 170))  #véu escuro pro texto ficar legível em cima do fundo
        self.fonte_titulo = pygame.font.Font(FONTE, 96)
        self.fonte_secao = pygame.font.Font(FONTE, 48)
        self.fonte_texto = pygame.font.Font(FONTE, 32)
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", SCREEN_WIDTH // 2, 710)

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN and (evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE):
                self.proxima_cena = "menu"
            if self.botao_voltar.clicado(evento):
                self.proxima_cena = "menu"

    def escrever(self, tela, texto, fonte, cor, posicao, centralizado=False):
        #texto com sombra preta atrás, igual ao das outras telas
        sombra = fonte.render(texto, False, BLACK)
        escrito = fonte.render(texto, False, cor)
        if centralizado:
            tela.blit(sombra, sombra.get_rect(center=(posicao[0] + 3, posicao[1] + 3)))
            tela.blit(escrito, escrito.get_rect(center=posicao))
        else:
            tela.blit(sombra, (posicao[0] + 2, posicao[1] + 2))
            tela.blit(escrito, posicao)
        return escrito.get_width()

    def desenhar_coluna(self, tela, linhas, x, y):
        for tipo, texto in linhas:
            if tipo == "titulo":
                self.escrever(tela, texto, self.fonte_secao, COR_DOURADO, (x, y))
                y += 50
            elif tipo == "espaco":
                y += 18
            elif tipo == "item":
                chave, explicacao = texto.split(" | ")
                largura = self.escrever(tela, chave, self.fonte_texto, COR_DESTAQUE, (x, y))
                self.escrever(tela, "  " + explicacao, self.fonte_texto, COR_TEXTO, (x + largura, y))
                y += 34
            else:
                self.escrever(tela, texto, self.fonte_texto, COR_TEXTO, (x, y))
                y += 34

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))
        tela.blit(self.escurecer, (0, 0))
        self.escrever(tela, "Como jogar", self.fonte_titulo, COR_DOURADO, (SCREEN_WIDTH // 2, 80), centralizado=True)
        self.desenhar_coluna(tela, COLUNA_ESQUERDA, 90, 150)
        self.desenhar_coluna(tela, COLUNA_DIREITA, 700, 150)
        self.botao_voltar.desenhar_botao(tela)
