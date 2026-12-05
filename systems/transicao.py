import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FONTS_PATH

DURACAO = 2.5
TEMPO_ESCURECER = 0.6


class TransicaoFase:
    def __init__(self, mapa_antigo, numero_fase, nome_fase):
        self.mapa_antigo = mapa_antigo
        self.texto = f"Fase {numero_fase} - {nome_fase}"
        self.tempo = 0.0
        if mapa_antigo == None:
            self.tempo = TEMPO_ESCURECER
        self.acabou = False
        self.fonte = pygame.font.Font(f"{FONTS_PATH}/VT323-Regular.ttf", 80)
        self.escuro = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)

    def atualizar(self, dt):
        self.tempo += dt
        if self.tempo >= DURACAO:
            self.acabou = True

    def mostrar_mapa_antigo(self):
        return self.mapa_antigo != None and self.tempo < TEMPO_ESCURECER

    def desenhar(self, tela):
        if self.tempo < TEMPO_ESCURECER:
            transparencia = 255 * self.tempo / TEMPO_ESCURECER
        elif self.tempo > DURACAO - TEMPO_ESCURECER:
            transparencia = 255 * (DURACAO - self.tempo) / TEMPO_ESCURECER
        else:
            transparencia = 255
        transparencia = max(0, min(255, int(transparencia)))
        self.escuro.fill((0, 0, 0, transparencia))
        tela.blit(self.escuro, (0, 0))

        texto = self.fonte.render(self.texto, False, (255, 255, 255))
        texto.set_alpha(transparencia)
        tela.blit(texto, texto.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))
