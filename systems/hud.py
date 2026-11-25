#painel do canto superior esquerdo com vida, moedas e wave (sempre na tela durante a partida)
import pygame
from constants import IMAGES_PATH, FONTS_PATH

#cores do painel (fundo escuro meio transparente com borda dupla de madeira)
COR_FUNDO = (18, 12, 24, 200)  #o último número é a transparência: 0 = invisível, 255 = sólido
COR_BORDA_FORA = (30, 20, 16)
COR_BORDA_DENTRO = (110, 78, 50)

#cor do número de cada item
COR_VIDA = (235, 70, 70)
COR_MOEDAS = (245, 190, 70)
COR_WAVE = (225, 225, 230)

POSICAO_PAINEL = (12, 10)
LARGURA_ITEM = 130  #espaço fixo de cada item, assim o painel não muda de tamanho quando o número cresce
MARGEM = 16
ESPACO_ICONE_TEXTO = 8
TAMANHO_FONTE = 40


class Hud:
    def __init__(self):
        #carrega tudo uma vez só (precisa vir depois do set_mode, por causa do .convert_alpha())
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", TAMANHO_FONTE)
        self.icone_vida = pygame.image.load(f"{IMAGES_PATH}/hud/coracao.png").convert_alpha()
        self.icone_moedas = pygame.image.load(f"{IMAGES_PATH}/hud/moeda.png").convert_alpha()
        self.icone_wave = pygame.image.load(f"{IMAGES_PATH}/hud/caveira.png").convert_alpha()

        altura = self.fonte.get_height() + 2 * (MARGEM // 2)
        largura = 3 * LARGURA_ITEM + MARGEM
        self.painel = self.criar_painel(largura, altura)

    def criar_painel(self, largura, altura):
        #o fundo é desenhado uma vez só e reaproveitado em todo frame
        painel = pygame.Surface((largura, altura), pygame.SRCALPHA)
        painel.fill(COR_FUNDO)
        pygame.draw.rect(painel, COR_BORDA_FORA, painel.get_rect(), 3)
        pygame.draw.rect(painel, COR_BORDA_DENTRO, painel.get_rect().inflate(-6, -6), 2)
        return painel

    def desenhar_item(self, tela, icone, texto, cor, x, centro_y):
        tela.blit(icone, icone.get_rect(midleft=(x, centro_y)))
        imagem_texto = self.fonte.render(texto, False, cor)  #False = sem suavizar, fica com cara de pixel
        tela.blit(imagem_texto, imagem_texto.get_rect(midleft=(x + icone.get_width() + ESPACO_ICONE_TEXTO, centro_y)))

    def desenhar(self, tela, vida, moedas, wave_atual, total_waves):
        x, y = POSICAO_PAINEL
        tela.blit(self.painel, (x, y))

        centro_y = y + self.painel.get_height() // 2
        x_item = x + MARGEM
        self.desenhar_item(tela, self.icone_vida, str(vida), COR_VIDA, x_item, centro_y)
        self.desenhar_item(tela, self.icone_moedas, str(moedas), COR_MOEDAS, x_item + LARGURA_ITEM, centro_y)
        self.desenhar_item(tela, self.icone_wave, f"{wave_atual}/{total_waves}", COR_WAVE, x_item + 2 * LARGURA_ITEM, centro_y)
