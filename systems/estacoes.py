#estações do ano: repinta só a grama e as árvores (e a areia no deserto), casas e estrada ficam iguais
import random
import pygame

TAMANHO_PIXEL = 3

#o que conta como "verde" e como "areia" no mapa: cor do meio e quanto pode variar pra cada lado
COR_VERDE = (50, 105, 25, 255)
LIMITE_VERDE = (55, 80, 40, 255)
COR_AREIA = (212, 162, 86, 255)
LIMITE_AREIA = (40, 35, 30, 255)

#outono e inverno no verde: (cor que multiplica, cor que soma)
CORES_VERDE = {
    "outono": ((255, 205, 90), (25, 10, 0)),
    "inverno": ((210, 225, 255), (70, 75, 85)),
}
#na areia: (cor que multiplica, cor que soma, se tira a cor antes)
CORES_AREIA = {
    "outono": ((255, 200, 165), (0, 0, 0), False),
    "inverno": ((225, 232, 250), (35, 35, 45), True),
    "primavera": ((240, 250, 230), (0, 6, 0), False),
}
CORES_FLORES = [(255, 170, 210), (255, 255, 255), (255, 220, 90), (200, 150, 255)]
QUANTIDADE_FLORES = 700


class Estacoes:
    def __init__(self, tem_areia):
        self.tem_areia = tem_areia  #só o deserto tem areia pra pintar

    def colar_recortado(self, mapa, pintado, mascara):
        #cola o pintado em cima do mapa só onde a máscara deixa
        molde = mascara.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0))
        recorte = pintado.convert_alpha()
        recorte.blit(molde, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        mapa.blit(recorte, (0, 0))

    def pintar(self, mapa, mascara, cor, clarear, tirar_cor=True):
        if tirar_cor == True:
            pintado = pygame.transform.grayscale(mapa)
        else:
            pintado = mapa.copy()
        pintado.fill(cor, special_flags=pygame.BLEND_MULT)
        pintado.fill(clarear, special_flags=pygame.BLEND_RGB_ADD)
        self.colar_recortado(mapa, pintado, mascara)

    def colocar_flores(self, mapa, mascara, quantidade):
        for i in range(quantidade):
            x = random.randrange(0, mapa.get_width(), TAMANHO_PIXEL)
            y = random.randrange(0, mapa.get_height(), TAMANHO_PIXEL)
            if mascara.get_at((x, y)) == 1:  #só nasce flor na grama (ou na areia)
                pygame.draw.rect(mapa, random.choice(CORES_FLORES), (x, y, TAMANHO_PIXEL, TAMANHO_PIXEL))

    def aplicar(self, mapa, estacao):
        if estacao == "verao":  #o mapa original já é verão
            return mapa

        novo = mapa.copy()
        random.seed(7)  #flores sempre no mesmo lugar
        verde = pygame.mask.from_threshold(mapa, COR_VERDE, LIMITE_VERDE)
        if estacao == "primavera":
            pintado = mapa.copy()
            pintado.fill((18, 22, 8), special_flags=pygame.BLEND_RGB_ADD)  #verde mais vivo
            self.colar_recortado(novo, pintado, verde)
            self.colocar_flores(novo, verde, QUANTIDADE_FLORES)
        else:
            cor, clarear = CORES_VERDE[estacao]
            self.pintar(novo, verde, cor, clarear)

        if self.tem_areia == True:
            areia = pygame.mask.from_threshold(mapa, COR_AREIA, LIMITE_AREIA)
            cor, clarear, tirar_cor = CORES_AREIA[estacao]
            self.pintar(novo, areia, cor, clarear, tirar_cor)
            if estacao == "primavera":
                self.colocar_flores(novo, areia, QUANTIDADE_FLORES // 2)

        return novo
