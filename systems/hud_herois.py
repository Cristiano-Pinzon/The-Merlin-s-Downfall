#cartas dos herois (estilo gta v) no canto de baixo e painel da telecinese e da ult
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FONTS_PATH, IMAGES_PATH, ROXO_CLARO

#mesmas cores do painel de vida/moedas (systems/hud.py)
COR_FUNDO = (18, 12, 24, 200)
COR_BORDA_FORA = (30, 20, 16)
COR_BORDA_DENTRO = (110, 78, 50)
COR_TEXTO = (225, 225, 230)
COR_DOURADO = (245, 190, 70)
COR_CINZA = (130, 130, 140)
COR_BARRA_FUNDO = (50, 40, 45)
COR_ULT = (235, 150, 60)

TAMANHO_CARTA = 80
ALTURA_UPGRADE = 36
ESPACO_UPGRADE = 4
MARGEM = 16


class HudHerois:
    def __init__(self):
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 28)
        self.fonte_pequena = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 22)
        self.fonte_mini = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 17)
        icone_moeda = pygame.image.load(f"{IMAGES_PATH}/hud/moeda.png").convert_alpha()
        self.icone_moeda = pygame.transform.scale(icone_moeda, (13, 13))
        self.icone_moeda_cinza = pygame.transform.grayscale(self.icone_moeda)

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
        y = SCREEN_HEIGHT - TAMANHO_CARTA - ALTURA_UPGRADE - ESPACO_UPGRADE - MARGEM
        return pygame.Rect(x, y, TAMANHO_CARTA, TAMANHO_CARTA)

    def posicao_upgrade(self, indice):
        #caixa de upgrade logo abaixo da carta de cada heroi
        carta = self.posicao_carta(indice)
        return pygame.Rect(carta.x, carta.bottom + ESPACO_UPGRADE, TAMANHO_CARTA, ALTURA_UPGRADE)

    def desenhar(self, tela, herois, heroi_ativo, energia, cooldown_troca=0.0, moedas=0):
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
            nivel_txt = self.fonte_mini.render(f"Nv.{heroi.nivel_upgrade}", False, COR_DOURADO)
            tela.blit(nivel_txt, nivel_txt.get_rect(bottomright=(carta.right - 6, carta.bottom - 3)))
            nome = self.fonte_pequena.render(heroi.nome.upper(), False, COR_TEXTO)
            tela.blit(nome, nome.get_rect(midbottom=(carta.centerx, carta.y - 2)))

            caixa_up = self.posicao_upgrade(i)
            fundo_up = pygame.Surface((caixa_up.width, caixa_up.height), pygame.SRCALPHA)
            fundo_up.fill(COR_FUNDO)
            tela.blit(fundo_up, (caixa_up.x, caixa_up.y))
            custo = heroi.custo_upgrade()
            if custo is None:
                pygame.draw.rect(tela, COR_DOURADO, caixa_up, 2)
                rotulo = self.fonte_mini.render("MAX", False, COR_DOURADO)
                tela.blit(rotulo, rotulo.get_rect(center=caixa_up.center))
            else:
                if moedas >= custo:
                    cor = COR_DOURADO
                    icone = self.icone_moeda
                else:
                    cor = COR_CINZA
                    icone = self.icone_moeda_cinza
                pygame.draw.rect(tela, cor, caixa_up, 2)
                titulo = self.fonte_mini.render("UPGRADE", False, cor)
                tela.blit(titulo, titulo.get_rect(midtop=(caixa_up.centerx, caixa_up.y + 2)))
                valor = self.fonte_mini.render(str(custo), False, cor)
                largura_total = valor.get_width() + 3 + icone.get_width()
                inicio_x = caixa_up.centerx - largura_total // 2
                y_linha2 = caixa_up.bottom - valor.get_height() - 2
                tela.blit(valor, (inicio_x, y_linha2))
                tela.blit(icone, (inicio_x + valor.get_width() + 3, y_linha2 + (valor.get_height() - icone.get_height()) // 2))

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
            self.escrever(tela, "Aperte 1, 2, 3 ou 4", self.fonte_pequena, COR_DOURADO, x + 14, y + 62)
        else:
            self.escrever(tela, heroi_ativo.nome + ", " + heroi_ativo.titulo, self.fonte_pequena, COR_TEXTO, x + 14, y + 34)
            self.escrever(tela, "[ESPACO] " + heroi_ativo.nome_ult, self.fonte_pequena, COR_DOURADO, x + 14, y + 56)
            if heroi_ativo.cronometro_ult <= 0:
                self.escrever(tela, "PRONTO!", self.fonte_pequena, COR_DOURADO, x + largura - 80, y + 56)
            else:
                self.escrever(tela, str(int(heroi_ativo.cronometro_ult) + 1) + "s", self.fonte_pequena, COR_TEXTO, x + largura - 50, y + 56)
            carga = 1 - heroi_ativo.cronometro_ult / heroi_ativo.tempo_ult
            self.barra(tela, x + 14, y + 84, largura - 28, 6, carga, COR_ULT)