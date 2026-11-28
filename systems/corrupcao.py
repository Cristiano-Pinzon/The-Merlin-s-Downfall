#corrupção do Merlin: pinta de roxo tudo que está à esquerda da "frente" da corrupção
#a cada fase a frente anda mais pra direita (o x de cada fase fica no mapas.py)
import math
import random
import pygame

TAMANHO_PIXEL = 3  #mesmo tamanho dos "pixels" da arte do mapa
LARGURA_BORDA = 90  #faixa perto da frente que fica só meio corrompida
COR_FORTE = (120, 70, 190)  #multiplica o mapa cinza, quanto menor mais escuro
COR_FRACA = (190, 140, 230)
COR_BRILHO = (200, 120, 255)  #pixel brilhante que marca a borda
COR_ESTRELA = (230, 200, 255)


class Corrupcao:
    def calcular_frente(self, x_frente, y):
        #a borda não é reta: soma umas ondas pra ficar torta igual a borda do vazio
        onda = math.sin(y * 0.021) * 22 + math.sin(y * 0.057 + 1.3) * 10
        onda += random.randint(-6, 6)
        x = x_frente + onda
        return round(x / TAMANHO_PIXEL) * TAMANHO_PIXEL

    def aplicar(self, mapa, x_frente):
        if x_frente <= 0:  #fase sem corrupção
            return mapa

        random.seed(x_frente)  #a mesma fase sempre fica igual
        novo = mapa.copy()

        #duas versões do mapa sem cor e pintadas de roxo, uma forte e uma fraca
        cinza = pygame.transform.grayscale(mapa)
        forte = cinza.copy()
        forte.fill(COR_FORTE, special_flags=pygame.BLEND_MULT)
        fraca = cinza.copy()
        fraca.fill(COR_FRACA, special_flags=pygame.BLEND_MULT)

        #vai linha por linha copiando o pedaço corrompido
        for y in range(0, mapa.get_height(), TAMANHO_PIXEL):
            frente = self.calcular_frente(x_frente, y)
            inicio_fraca = max(0, frente - LARGURA_BORDA)
            novo.blit(forte, (0, y), (0, y, inicio_fraca, TAMANHO_PIXEL))
            novo.blit(fraca, (inicio_fraca, y), (inicio_fraca, y, frente - inicio_fraca, TAMANHO_PIXEL))
            pygame.draw.rect(novo, COR_BRILHO, (frente, y, TAMANHO_PIXEL, TAMANHO_PIXEL))

            #estrelinhas roxas iguais às do vazio
            if inicio_fraca > TAMANHO_PIXEL and random.random() < 0.35:
                x = random.randrange(0, inicio_fraca, TAMANHO_PIXEL)
                pygame.draw.rect(novo, COR_ESTRELA, (x, y, TAMANHO_PIXEL, TAMANHO_PIXEL))

        return novo
