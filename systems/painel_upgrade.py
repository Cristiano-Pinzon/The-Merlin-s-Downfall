#aba lateral que aparece quando um heroi sobe de nivel, mostrando o antes e depois dos atributos
import pygame
from constants import SCREEN_WIDTH, FONTS_PATH

COR_FUNDO = (18, 12, 24, 220)
COR_BORDA_FORA = (30, 20, 16)
COR_BORDA_DENTRO = (110, 78, 50)
COR_TEXTO = (225, 225, 230)
COR_DOURADO = (245, 190, 70)
COR_CINZA = (150, 150, 160)
COR_VERDE = (110, 220, 110)

LARGURA = 390
ALTURA = 210
Y = 12
MARGEM = 16
TEMPO_ENTRAR = 0.25
TEMPO_PARADO = 2.5


class PainelUpgrade:
    def __init__(self):
        self.fonte_titulo = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 40)
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 28)
        self.fonte_pequena = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 24)
        self.heroi = None
        self.tempo = 0.0

    def mostrar(self, heroi, antes):
        #antes = (nivel, dano, tempo_recarga, velocidade) de antes do upgrade
        self.heroi = heroi
        self.antes = antes
        self.tempo = 0.0

    def atualizar(self, dt):
        if self.heroi == None:
            return
        self.tempo += dt
        if self.tempo >= TEMPO_ENTRAR * 2 + TEMPO_PARADO:
            self.heroi = None

    def posicao_x(self):
        #desliza pra dentro, fica parado e desliza pra fora
        aberto = SCREEN_WIDTH - LARGURA - MARGEM
        fechado = SCREEN_WIDTH + 10
        if self.tempo < TEMPO_ENTRAR:
            andou = self.tempo / TEMPO_ENTRAR
        elif self.tempo < TEMPO_ENTRAR + TEMPO_PARADO:
            andou = 1
        else:
            andou = 1 - (self.tempo - TEMPO_ENTRAR - TEMPO_PARADO) / TEMPO_ENTRAR
        andou = max(0, min(1, andou))
        andou = 1 - (1 - andou) * (1 - andou)
        return int(fechado + (aberto - fechado) * andou)

    def linha(self, tela, x, y, nome, antes, depois, unidade, diferenca):
        tela.blit(self.fonte.render(nome, False, COR_TEXTO), (x, y))
        tela.blit(self.fonte.render(f"{antes}{unidade}", False, COR_CINZA), (x + 135, y))
        tela.blit(self.fonte.render("»", False, COR_DOURADO), (x + 200, y))
        tela.blit(self.fonte.render(f"{depois}{unidade}", False, COR_VERDE), (x + 222, y))
        texto = self.fonte_pequena.render(diferenca, False, COR_VERDE)
        tela.blit(texto, texto.get_rect(topright=(x + LARGURA - 30, y + 3)))

    def desenhar(self, tela):
        if self.heroi == None:
            return
        x = self.posicao_x()
        fundo = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        fundo.fill(COR_FUNDO)
        pygame.draw.rect(fundo, COR_BORDA_FORA, fundo.get_rect(), 3)
        pygame.draw.rect(fundo, COR_BORDA_DENTRO, fundo.get_rect().inflate(-6, -6), 2)
        tela.blit(fundo, (x, Y))

        heroi = self.heroi
        nivel, dano, recarga, velocidade = self.antes
        tela.blit(self.fonte_titulo.render("UPGRADE!", False, COR_DOURADO), (x + 16, Y + 8))
        tela.blit(pygame.transform.scale(heroi.imagem_normal, (56, 56)), (x + LARGURA - 72, Y + 8))
        tela.blit(self.fonte.render(heroi.nome.upper(), False, COR_TEXTO), (x + 16, Y + 46))
        tela.blit(self.fonte_pequena.render(f"Nv.{nivel}  »  Nv.{heroi.nivel_upgrade}", False, COR_DOURADO), (x + 16, Y + 72))
        pygame.draw.line(tela, COR_BORDA_DENTRO, (x + 14, Y + 100), (x + LARGURA - 14, Y + 100), 2)

        #recarga menor = ataca mais rapido, por isso a porcentagem e calculada ao contrario
        mais_dano = round((heroi.dano / dano - 1) * 100)
        mais_rapido = round((recarga / heroi.tempo_recarga - 1) * 100)
        mais_veloz = round((heroi.velocidade / velocidade - 1) * 100)
        self.linha(tela, x + 16, Y + 108, "Dano", dano, heroi.dano, "", f"+{mais_dano}%")
        self.linha(tela, x + 16, Y + 140, "Recarga", round(recarga, 2), round(heroi.tempo_recarga, 2), "s", f"+{mais_rapido}%")
        self.linha(tela, x + 16, Y + 172, "Velocidade", velocidade, heroi.velocidade, "", f"+{mais_veloz}%")
