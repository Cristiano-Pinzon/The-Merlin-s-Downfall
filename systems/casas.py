#casas tomadas pela corrupção: a janela apaga e quebra e a chaminé para de soltar fumaça
import pygame

COR_VIDRO_ESCURO = (28, 22, 32)
COR_CACO = (168, 162, 180)  #pedaço de vidro que sobrou no canto
COR_RACHADURA = (88, 82, 98)


class Casas:
    def __init__(self, casas):
        self.casas = casas  #lista do mapas.py com o x, as janelas e a chaminé de cada casa

    def quebrar_janela(self, tela, x, y, largura, altura):
        pygame.draw.rect(tela, COR_VIDRO_ESCURO, (x, y, largura, altura))
        if largura < 4 or altura < 4:  #janelinha pequena só apaga
            return
        caco = max(2, largura // 3)
        pygame.draw.polygon(tela, COR_CACO, [(x, y), (x + caco, y), (x, y + caco)])
        pygame.draw.polygon(tela, COR_CACO, [(x + largura, y + altura), (x + largura - caco + 1, y + altura), (x + largura, y + altura - caco + 1)])
        pygame.draw.line(tela, COR_RACHADURA, (x + caco, y), (x + largura - 1, y + altura - caco))

    def corromper(self, mapa, x_corrupcao):
        #devolve o mapa com as janelas quebradas e as chaminés que ainda soltam fumaça
        novo = mapa.copy()
        chamines_vivas = []
        for casa in self.casas:
            tomada = x_corrupcao > 0 and casa["x"] < x_corrupcao
            if tomada == True:
                for x, y, largura, altura in casa["janelas"]:
                    self.quebrar_janela(novo, x, y, largura, altura)
            elif casa["chamine"] != None:
                chamines_vivas.append(casa["chamine"])
        return novo, chamines_vivas
