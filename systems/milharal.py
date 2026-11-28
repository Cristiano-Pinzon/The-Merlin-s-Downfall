#plantação de milho: cresce conforme a estação, no inverno já foi colhida e seca se a corrupção chegar
import random
import pygame

PIXEL = 3  #mesmo tamanho dos "pixels" da arte do mapa
ESPACO_PLANTA = 12  #distância entre um pé de milho e outro
ESPACO_FILEIRA = 18  #distância entre as fileiras

COR_TERRA = (118, 82, 46)
COR_TERRA_CLARA = (142, 102, 60)
COR_SULCO = (86, 58, 32)
COR_BORDA = (70, 50, 30)

#cada letra é um "pixel" do mapa (3x3) e o ponto é vazio, o pé fica em pé na última linha
DESENHOS = {
    "primavera": [
        "..l..",
        ".lg..",
        "..gl.",
        "..d..",
    ],
    "verao": [
        "...y...",
        "..y.y..",
        "...g...",
        "...gl..",
        ".llg...",
        "l..gdd.",
        "...g..d",
        "..lg...",
        ".l.gdd.",
        "...g..d",
        "...g...",
        "...d...",
    ],
    "outono": [
        "...h...",
        "..h.h..",
        "...c...",
        ".ccc...",
        "c..cee.",
        "...cee.",
        "..ccek.",
        ".c.cdd.",
        "...c..d",
        "..cc...",
        "...c...",
        "...d...",
    ],
    "inverno": [  #já colhido: só o toco e um pouco de palha
        "c.c..",
        ".cc.p",
        "pbb..",
    ],
    "morto": [  #cresceu mas secou
        "....s..",
        "...s...",
        "...m...",
        "..smn..",
        ".s.m.n.",
        "s..mt..",
        "...mtn.",
        "..sm..n",
        ".s.mn..",
        "s..m.n.",
        "...m...",
        "...n...",
    ],
}
#cor de cada letra dos desenhos
CORES = {
    "l": (122, 186, 72), "g": (70, 142, 46), "d": (42, 96, 30), "y": (236, 222, 132),
    "c": (206, 170, 76), "h": (178, 138, 54), "e": (248, 206, 60), "k": (120, 140, 52),
    "p": (214, 178, 96), "b": (110, 80, 44),
    "m": (150, 128, 94), "n": (98, 82, 62), "s": (186, 166, 124), "t": (128, 104, 70),
}
FARDO = [  #fardo de feno que sobra depois da colheita
    ".pppp.",
    "pPppPp",
    "ppPppp",
    ".dddd.",
]
CORES_FARDO = {"p": (214, 178, 90), "P": (176, 140, 64), "d": (110, 80, 44)}


class Milharal:
    def __init__(self, campos):
        self.campos = campos  #lista do mapas.py com os pontos da borda de cada plantação

    def desenhar_desenho(self, tela, desenho, cores, x, y, espelhar):
        largura = len(desenho[0])
        altura = len(desenho)
        for linha in range(altura):
            for coluna in range(largura):
                letra = desenho[linha][coluna]
                if letra == ".":
                    continue
                if espelhar == True:
                    coluna = largura - 1 - coluna
                px = x + (coluna - largura // 2) * PIXEL
                py = y - (altura - linha) * PIXEL
                pygame.draw.rect(tela, cores[letra], (px, py, PIXEL, PIXEL))

    def dentro(self, ponto, poligono):
        #vê se o ponto ta dentro do campo (conta quantas bordas uma linha reta cruza)
        x, y = ponto
        cruzou = False
        for i in range(len(poligono)):
            x1, y1 = poligono[i]
            x2, y2 = poligono[i - 1]
            if (y1 > y) != (y2 > y):
                x_corte = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                if x < x_corte:
                    cruzou = not cruzou
        return cruzou

    def desenhar(self, mapa, estacao, x_corrupcao):
        novo = mapa.copy()
        random.seed(11)
        for campo in self.campos:
            #terra com borda escura
            pygame.draw.polygon(novo, COR_TERRA, campo)
            pygame.draw.polygon(novo, COR_BORDA, campo, PIXEL)
            menor_x = min(p[0] for p in campo)
            maior_x = max(p[0] for p in campo)
            menor_y = min(p[1] for p in campo)
            maior_y = max(p[1] for p in campo)

            #sulcos e torrões de terra
            for y in range(menor_y + 6, maior_y, PIXEL):
                for x in range(menor_x + 3, maior_x - 3, PIXEL):
                    if self.dentro((x, y), campo) == False:
                        continue
                    if (y - menor_y) % ESPACO_FILEIRA < PIXEL:
                        pygame.draw.rect(novo, COR_SULCO, (x, y, PIXEL, PIXEL))
                    elif random.random() < 0.06:
                        pygame.draw.rect(novo, COR_TERRA_CLARA, (x, y, PIXEL, PIXEL))

            #pés de milho em fileiras desencontradas, a de baixo fica na frente
            fileira = 0
            for base in range(menor_y + ESPACO_FILEIRA, maior_y + 1, ESPACO_FILEIRA):
                deslocamento = (fileira % 2) * (ESPACO_PLANTA // 2)
                for x in range(menor_x + 6 + deslocamento, maior_x - 3, ESPACO_PLANTA):
                    planta_x = x + random.choice([-3, 0, 0, 3])
                    planta_y = base + random.choice([0, 0, -3])
                    if self.dentro((planta_x, planta_y - 2), campo) == False:
                        continue
                    espelhar = random.random() < 0.5
                    if x_corrupcao > 0 and planta_x < x_corrupcao + 30:  #a corrupção chegou aqui
                        self.desenhar_desenho(novo, DESENHOS["morto"], CORES, planta_x, planta_y, espelhar)
                    else:
                        self.desenhar_desenho(novo, DESENHOS[estacao], CORES, planta_x, planta_y, espelhar)
                fileira += 1

            #no inverno a colheita já acabou e sobram uns fardos de feno
            if estacao == "inverno" and maior_x > x_corrupcao + 30:
                meio_y = (menor_y + maior_y) // 2
                for fardo_x in (maior_x - 30, maior_x - 66):
                    if self.dentro((fardo_x, meio_y), campo) == True and fardo_x > x_corrupcao + 30:
                        self.desenhar_desenho(novo, FARDO, CORES_FARDO, fardo_x, meio_y + 6, False)
        return novo
