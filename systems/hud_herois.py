#cartas dos herois (estilo gta v) no canto de baixo e painel da telecinese e da ult
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FONTS_PATH, ROXO_CLARO

#mesmas cores do painel de vida/moedas (systems/hud.py)
COR_FUNDO = (18, 12, 24, 200)
COR_BORDA_FORA = (30, 20, 16)
COR_BORDA_DENTRO = (110, 78, 50)
COR_TEXTO = (225, 225, 230)
COR_DOURADO = (245, 190, 70)
COR_BARRA_FUNDO = (50, 40, 45)
COR_ULT = (235, 150, 60)

TAMANHO_CARTA = 80
MARGEM = 16


class HudHerois:
    def __init__(self):
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 28)
        self.fonte_pequena = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 22)

    def painel(self, tela, x, y, largura, altura):
        fundo = pygame.Surface((largura, altura), pygame.SRCALPHA)
        fundo.fill(COR_FUNDO)
        pygame.draw.rect(fundo, COR_BORDA_FORA, fundo.get_rect(), 3)
        pygame.draw.rect(fundo, COR_BORDA_DENTRO, fundo.get_rect().inflate(-6, -6), 2)
        tela.blit(fundo, (x, y))

    def escrever(self, tela, texto, fonte, cor, x, y):
        tela.blit(fonte.render(texto, False, cor), (x, y))

    def barra(self, tela, x, y, largura, altura, porcentagem, cor):
        porcentagem = max(0, min(1, porcentagem))
        pygame.draw.rect(tela, COR_BARRA_FUNDO, (x, y, largura, altura))
        pygame.draw.rect(tela, cor, (x, y, int(largura * porcentagem), altura))

    def posicao_carta(self, indice):
        #o jogo.py usa isso pra saber se o clique caiu numa carta
        x = MARGEM + indice * (TAMANHO_CARTA + 12)
        y = SCREEN_HEIGHT - TAMANHO_CARTA - MARGEM
        return pygame.Rect(x, y, TAMANHO_CARTA, TAMANHO_CARTA)

    def desenhar(self, tela, herois, heroi_ativo, energia, cooldown_troca=0.0):
        for i in range(len(herois)):
            heroi = herois[i]
            carta = self.posicao_carta(i)
            self.painel(tela, carta.x, carta.y, carta.width, carta.height)
            if heroi == heroi_ativo:
                pygame.draw.rect(tela, COR_DOURADO, carta, 3) #borda dourada no heroi acordado
            if heroi.petrificado == True:
                retrato = heroi.imagem_pedra
            else:
                retrato = heroi.imagem_normal
            tela.blit(pygame.transform.scale(retrato, (64, 64)), (carta.x + 8, carta.y + 8))
            self.escrever(tela, str(i + 1), self.fonte, COR_DOURADO, carta.x + 6, carta.y)
            nome = self.fonte_pequena.render(heroi.nome.upper(), False, COR_TEXTO)
            tela.blit(nome, nome.get_rect(midbottom=(carta.centerx, carta.y - 2)))

        largura = 340
        altura = 100
        x = SCREEN_WIDTH - largura - MARGEM
        y = SCREEN_HEIGHT - altura - MARGEM
        self.painel(tela, x, y, largura, altura)
        self.escrever(tela, "TELECINESE", self.fonte_pequena, COR_TEXTO, x + 14, y + 8)
        self.barra(tela, x + 120, y + 16, largura - 185, 10, energia, ROXO_CLARO)
        if cooldown_troca <= 0:
            self.escrever(tela, "PRONTA", self.fonte_pequena, COR_DOURADO, x + largura - 62, y + 8)
        else:
            self.escrever(tela, f"{int(cooldown_troca) + 1}s", self.fonte_pequena, COR_TEXTO, x + largura - 42, y + 8)

        if heroi_ativo == None:
            self.escrever(tela, "Nenhum heroi desperto", self.fonte_pequena, COR_TEXTO, x + 14, y + 36)
            self.escrever(tela, "Aperte 1, 2 ou 3", self.fonte_pequena, COR_DOURADO, x + 14, y + 62)
        else:
            self.escrever(tela, heroi_ativo.nome + ", " + heroi_ativo.titulo, self.fonte_pequena, COR_TEXTO, x + 14, y + 34)
            self.escrever(tela, "[ESPACO] " + heroi_ativo.nome_ult, self.fonte_pequena, COR_DOURADO, x + 14, y + 56)
            if heroi_ativo.cronometro_ult <= 0:
                self.escrever(tela, "PRONTO!", self.fonte_pequena, COR_DOURADO, x + largura - 80, y + 56)
            else:
                self.escrever(tela, str(int(heroi_ativo.cronometro_ult) + 1) + "s", self.fonte_pequena, COR_TEXTO, x + largura - 50, y + 56)
            carga = 1 - heroi_ativo.cronometro_ult / heroi_ativo.tempo_ult
            self.barra(tela, x + 14, y + 84, largura - 28, 6, carga, COR_ULT)
