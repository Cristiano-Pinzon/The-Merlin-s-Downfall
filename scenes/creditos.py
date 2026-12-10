import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, IMAGES_PATH, FONTS_PATH, BLACK
from systems.personagens_creditos import montar_personagem
from .cena_base import CenaBase
from .menu import Botao

FONTE = f"{FONTS_PATH}/VT323-Regular.ttf"
COR_DOURADO = (245, 190, 70)
COR_TEXTO = (240, 240, 245)
COR_DESTAQUE = (150, 200, 255)  #cor do login

#mesmas cores do painel de vida/moedas (systems/hud.py)
COR_FUNDO = (18, 12, 24, 200)
COR_BORDA_FORA = (30, 20, 16)
COR_BORDA_DENTRO = (110, 78, 50)

ESCALA = 6  #cada pixel do boneco vira 6x6 na tela
LARGURA_CARTA = 610
ALTURA_CARTA = 176
ESPACO_X = 40  #espaço entre as duas colunas
ESPACO_Y = 14  #espaço entre as linhas
Y_INICIAL = 136
MARGEM_CARTA = 16
LARGURA_BONECO = (16 + 2) * ESCALA  #o boneco tem 16 pixels de largura mais 1 de contorno de cada lado
ALTURA_BONECO = (24 + 2) * ESCALA
TEMPO_RESPIRO = 0.5  #segundos entre um "pulinho" e outro do boneco

#cada pessoa tem o nome, o login e as características usadas pra desenhar o boneco (systems/personagens.py)
#penteado: "cacheado", "lado", "topete" ou "curto" / oculos: "azul", "preto", "sol" ou None
#barba: "cheia", "cavanhaque", "leve" ou None / detalhe da roupa: "polo", "capuz", "aberta" ou None
MEMBROS = [
    {"nome": "Cristiano de Lucena Pinzon", "login": "clp2",
     "pele": (236, 196, 168), "cabelo": (62, 50, 42), "penteado": "cacheado",
     "oculos": "azul", "cor_oculos": (40, 66, 130), "barba": None, "cor_barba": None, "sorriso": True,
     "camisa": (56, 150, 214), "gola": (24, 24, 30), "detalhe": None, "mangas": "curta", "listras": None,
     "calca": (52, 60, 92), "fone": False},
    {"nome": "Gabriel Francisco dos Santos Nascimento", "login": "gfsn",
     "pele": (232, 192, 164), "cabelo": (26, 22, 26), "penteado": "lado",
     "oculos": "preto", "cor_oculos": (24, 24, 28), "barba": "cavanhaque", "cor_barba": (70, 54, 48), "sorriso": False,
     "camisa": (36, 36, 42), "gola": (18, 18, 22), "detalhe": None, "mangas": "curta", "listras": (52, 52, 60),
     "calca": (40, 44, 60), "fone": False},
    {"nome": "Jerfeson Barbosa de Lima Ferreira Dutra", "login": "jblfd",
     "pele": (220, 172, 136), "cabelo": (26, 22, 24), "penteado": "curto",
     "oculos": "sol", "cor_oculos": (30, 32, 44), "barba": "cheia", "cor_barba": (36, 28, 28), "sorriso": True,
     "camisa": (244, 244, 248), "gola": None, "detalhe": "polo", "mangas": "curta", "listras": None,
     "calca": (112, 70, 48), "fone": False},
    {"nome": "Vinicius Athayde de Andrade Goes Cavalcanti", "login": "vaagc",
     "pele": (234, 194, 166), "cabelo": (40, 30, 28), "penteado": "topete",
     "oculos": None, "cor_oculos": None, "barba": None, "cor_barba": None, "sorriso": True,
     "camisa": (158, 148, 136), "gola": None, "detalhe": "aberta", "mangas": "curta", "listras": None,
     "calca": (70, 66, 62), "fone": False},
    {"nome": "Rennan Gabriel Eloi da Silva", "login": "rges",
     "pele": (176, 124, 92), "cabelo": (26, 22, 24), "penteado": "curto",
     "oculos": None, "cor_oculos": None, "barba": "leve", "cor_barba": (100, 68, 54), "sorriso": False,
     "camisa": (30, 30, 34), "gola": (18, 18, 22), "detalhe": None, "mangas": "curta", "listras": None,
     "calca": (44, 48, 64), "fone": False},
    {"nome": "João Gabriel Gomes de Barros", "login": "jggb",
     "pele": (206, 154, 120), "cabelo": (28, 22, 22), "penteado": "cacheado",
     "oculos": None, "cor_oculos": None, "barba": None, "cor_barba": None, "sorriso": True,
     "camisa": (34, 34, 40), "gola": None, "detalhe": "capuz", "mangas": "longa", "listras": None,
     "calca": (44, 48, 64), "fone": True},
]


class Creditos(CenaBase):
    def __init__(self):
        super().__init__()
        #carrega tudo uma vez só (nunca dentro do loop)
        fundo = pygame.image.load(f"{IMAGES_PATH}/menu/initial_background.jpg").convert()
        self.fundo = pygame.transform.scale(fundo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.escurecer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.escurecer.fill((0, 0, 0, 170))  #véu escuro pro texto ficar legível em cima do fundo
        self.fonte_titulo = pygame.font.Font(FONTE, 96)
        self.fonte_subtitulo = pygame.font.Font(FONTE, 40)
        self.fonte_nome = pygame.font.Font(FONTE, 40)
        self.fonte_login = pygame.font.Font(FONTE, 34)
        self.botao_voltar = Botao(f"{IMAGES_PATH}/menu/botao_voltar.png", SCREEN_WIDTH // 2, 706)
        self.tempo = 0.0

        self.painel = self.criar_painel(LARGURA_CARTA, ALTURA_CARTA)
        self.sombra = pygame.Surface((LARGURA_BONECO - 4, 22), pygame.SRCALPHA)
        pygame.draw.ellipse(self.sombra, (0, 0, 0, 90), self.sombra.get_rect())

        #os bonecos e as linhas dos nomes são montados uma vez só
        largura_texto = LARGURA_CARTA - 3 * MARGEM_CARTA - LARGURA_BONECO
        self.bonecos = []
        self.linhas_nomes = []
        for membro in MEMBROS:
            self.bonecos.append(montar_personagem(membro, ESCALA))
            self.linhas_nomes.append(self.quebrar_linhas(membro["nome"], self.fonte_nome, largura_texto))

        largura_total = 2 * LARGURA_CARTA + ESPACO_X
        self.x_inicial = (SCREEN_WIDTH - largura_total) // 2  #centraliza as duas colunas na tela

    def criar_painel(self, largura, altura):
        #mesmo painel do HUD, desenhado uma vez só e reaproveitado em todo frame
        painel = pygame.Surface((largura, altura), pygame.SRCALPHA)
        painel.fill(COR_FUNDO)
        pygame.draw.rect(painel, COR_BORDA_FORA, painel.get_rect(), 3)
        pygame.draw.rect(painel, COR_BORDA_DENTRO, painel.get_rect().inflate(-6, -6), 2)
        return painel

    def quebrar_linhas(self, texto, fonte, largura_maxima):
        #nomes grandes não cabem numa linha só, então vai juntando palavras até acabar o espaço
        linhas = []
        atual = ""
        for palavra in texto.split(" "):
            if atual == "":
                tentativa = palavra
            else:
                tentativa = atual + " " + palavra
            if fonte.size(tentativa)[0] <= largura_maxima:
                atual = tentativa
            else:
                linhas.append(atual)
                atual = palavra
        linhas.append(atual)
        return linhas

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN and (evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE):
                self.proxima_cena = "menu"
            if self.botao_voltar.clicado(evento):
                self.proxima_cena = "menu"

    def atualizar(self, dt):
        self.tempo += dt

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

    def desenhar_membro(self, tela, indice, x, y):
        tela.blit(self.painel, (x, y))

        #o boneco "respira": sobe um pixel e desce, cada um começando num tempo diferente
        respiro = (int(self.tempo / TEMPO_RESPIRO) + indice) % 2
        x_boneco = x + MARGEM_CARTA
        y_boneco = y + (ALTURA_CARTA - ALTURA_BONECO) // 2
        tela.blit(self.sombra, (x_boneco + 2, y_boneco + ALTURA_BONECO - 16))
        tela.blit(self.bonecos[indice], (x_boneco, y_boneco - respiro * ESCALA))

        #nome (pode ter mais de uma linha) e login embaixo, tudo centralizado na altura do painel
        linhas = self.linhas_nomes[indice]
        altura_texto = len(linhas) * 38 + 36
        y_texto = y + (ALTURA_CARTA - altura_texto) // 2
        x_texto = x_boneco + LARGURA_BONECO + MARGEM_CARTA
        for linha in linhas:
            self.escrever(tela, linha, self.fonte_nome, COR_TEXTO, (x_texto, y_texto))
            y_texto += 38
        self.escrever(tela, MEMBROS[indice]["login"], self.fonte_login, COR_DESTAQUE, (x_texto, y_texto + 2))

    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))
        tela.blit(self.escurecer, (0, 0))
        self.escrever(tela, "Créditos", self.fonte_titulo, COR_DOURADO, (SCREEN_WIDTH // 2, 54), centralizado=True)
        self.escrever(tela, "Equipe de desenvolvimento", self.fonte_subtitulo, COR_TEXTO, (SCREEN_WIDTH // 2, 112), centralizado=True)

        for i in range(len(MEMBROS)):
            coluna = i % 2
            linha = i // 2
            x = self.x_inicial + coluna * (LARGURA_CARTA + ESPACO_X)
            y = Y_INICIAL + linha * (ALTURA_CARTA + ESPACO_Y)
            self.desenhar_membro(tela, i, x, y)

        self.botao_voltar.desenhar_botao(tela)