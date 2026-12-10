#personagens 8-bit da tela de créditos: o boneco é desenhado em pixels pequenos (16x24) e depois ampliado sem suavizar,
#mesmo truque do criar_bolinha() do fumaca.py. Cada pessoa é um dicionário com as características dela (ver creditos.py)
import pygame

LARGURA = 16
ALTURA = 24

COR_CONTORNO = (26, 18, 24)
COR_OLHO = (30, 22, 26)
COR_DENTE = (246, 242, 236)
COR_BOCA = (150, 70, 68)
COR_SAPATO = (40, 30, 32)
COR_FONE = (250, 250, 252)


def escurecer(cor, fator):
    return (int(cor[0] * fator), int(cor[1] * fator), int(cor[2] * fator))


def pixel(boneco, cor, x, y, largura=1, altura=1):
    pygame.draw.rect(boneco, cor, (x, y, largura, altura))


def desenhar_cabelo(boneco, penteado, cor):
    if penteado == "cacheado":  #curto e cheio de ondas
        pixel(boneco, cor, 3, 1, 10, 3)
        pixel(boneco, cor, 4, 0, 2, 1)
        pixel(boneco, cor, 7, 0, 2, 1)
        pixel(boneco, cor, 10, 0, 2, 1)
        pixel(boneco, cor, 3, 4, 1, 2)
        pixel(boneco, cor, 12, 4, 1, 2)
        pixel(boneco, cor, 5, 4, 1, 1)
        pixel(boneco, cor, 8, 4, 2, 1)
        pixel(boneco, cor, 11, 4, 1, 1)
    elif penteado == "lado":  #franja caída pro lado
        pixel(boneco, cor, 4, 0, 8, 1)
        pixel(boneco, cor, 3, 1, 10, 3)
        pixel(boneco, cor, 3, 4, 8, 1)
        pixel(boneco, cor, 3, 5, 2, 2)
        pixel(boneco, cor, 12, 4, 1, 3)
    elif penteado == "topete":  #volume em cima, repartido
        pixel(boneco, cor, 4, 0, 9, 1)
        pixel(boneco, cor, 3, 1, 10, 3)
        pixel(boneco, cor, 3, 4, 3, 1)
        pixel(boneco, cor, 12, 4, 1, 3)
        pixel(boneco, cor, 3, 5, 1, 2)
    else:  #"curto"
        pixel(boneco, cor, 4, 0, 8, 1)
        pixel(boneco, cor, 3, 1, 10, 2)
        pixel(boneco, cor, 3, 3, 1, 3)
        pixel(boneco, cor, 12, 3, 1, 3)


def desenhar_oculos(boneco, tipo, cor):
    if tipo == "sol":  #lentes escuras cheias
        pixel(boneco, cor, 3, 6, 4, 3)
        pixel(boneco, cor, 9, 6, 4, 3)
        pixel(boneco, cor, 7, 7, 2, 1)
        pixel(boneco, escurecer((255, 255, 255), 0.55), 4, 7)  #brilho nas lentes
        pixel(boneco, escurecer((255, 255, 255), 0.55), 10, 7)
    else:  #aro fino com cantos arredondados
        for x in (3, 9):
            pixel(boneco, cor, x, 6, 4, 1)
            pixel(boneco, cor, x, 7)
            pixel(boneco, cor, x + 3, 7)
            pixel(boneco, cor, x + 1, 8, 2, 1)
        pixel(boneco, cor, 7, 7, 2, 1)
        pixel(boneco, cor, 2, 7)
        pixel(boneco, cor, 13, 7)


def criar_personagem(dados):
    boneco = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    pele = dados["pele"]
    pele_sombra = escurecer(pele, 0.84)
    camisa = dados["camisa"]
    camisa_sombra = escurecer(camisa, 0.82)

    #pernas e sapatos (atrás do corpo)
    pixel(boneco, dados["calca"], 4, 19, 3, 3)
    pixel(boneco, dados["calca"], 9, 19, 3, 3)
    pixel(boneco, COR_SAPATO, 3, 22, 4, 2)
    pixel(boneco, COR_SAPATO, 9, 22, 4, 2)

    #corpo e braços
    pixel(boneco, camisa, 3, 13, 10, 6)
    pixel(boneco, camisa_sombra, 3, 13, 1, 6)
    pixel(boneco, camisa_sombra, 12, 13, 1, 6)
    if dados["mangas"] == "longa":
        pixel(boneco, camisa, 1, 13, 2, 5)
        pixel(boneco, camisa, 13, 13, 2, 5)
        pixel(boneco, camisa_sombra, 1, 13, 1, 5)
        pixel(boneco, camisa_sombra, 14, 13, 1, 5)
        pixel(boneco, pele, 1, 18, 2, 1)
        pixel(boneco, pele, 13, 18, 2, 1)
    else:
        pixel(boneco, camisa, 1, 13, 2, 3)
        pixel(boneco, camisa, 13, 13, 2, 3)
        pixel(boneco, pele, 1, 16, 2, 3)
        pixel(boneco, pele, 13, 16, 2, 3)
        pixel(boneco, pele_sombra, 1, 16, 1, 3)
        pixel(boneco, pele_sombra, 14, 16, 1, 3)
    if dados["listras"] != None:
        for y in (14, 16, 18):
            pixel(boneco, dados["listras"], 3, y, 10, 1)

    #pescoço e gola
    pixel(boneco, pele_sombra, 6, 12, 4, 1)
    detalhe = dados["detalhe"]
    if detalhe == "polo":
        pixel(boneco, pele, 6, 13, 4, 1)
        pixel(boneco, pele, 7, 14, 2, 1)
        pixel(boneco, (226, 226, 232), 5, 13, 2, 1)
        pixel(boneco, (226, 226, 232), 9, 13, 2, 1)
        pixel(boneco, (226, 226, 232), 7, 15, 2, 3)  #botões da camisa polo
        pixel(boneco, (168, 168, 178), 7, 16, 2, 1)
    elif detalhe == "capuz":
        pixel(boneco, escurecer(camisa, 1.35), 4, 13, 8, 2)
        pixel(boneco, pele, 6, 13, 4, 1)
        pixel(boneco, COR_FONE, 6, 15, 1, 3)  #cordinhas do moletom
        pixel(boneco, COR_FONE, 9, 15, 1, 3)
    elif detalhe == "aberta":  #camisa aberta no peito
        pixel(boneco, pele, 6, 13, 4, 1)
        pixel(boneco, pele, 7, 14, 2, 2)
        pixel(boneco, escurecer(camisa, 1.25), 5, 13, 1, 3)
        pixel(boneco, escurecer(camisa, 1.25), 10, 13, 1, 3)
        pixel(boneco, escurecer(camisa, 0.7), 7, 17, 1, 1)
    else:  #gola redonda
        pixel(boneco, pele, 6, 13, 4, 1)
        if dados["gola"] != None:
            pixel(boneco, dados["gola"], 5, 13, 1, 1)
            pixel(boneco, dados["gola"], 10, 13, 1, 1)
            pixel(boneco, dados["gola"], 6, 14, 4, 1)

    #cabeça
    pixel(boneco, pele, 2, 6, 1, 3)  #orelhas
    pixel(boneco, pele, 13, 6, 1, 3)
    pixel(boneco, pele, 3, 3, 10, 9)
    pixel(boneco, pele_sombra, 3, 11, 10, 1)
    desenhar_cabelo(boneco, dados["penteado"], dados["cabelo"])

    #olhos e sobrancelhas
    if dados["oculos"] != "sol":
        pixel(boneco, COR_OLHO, 5, 7, 1, 1)
        pixel(boneco, COR_OLHO, 10, 7, 1, 1)
        if dados["oculos"] == None:
            pixel(boneco, dados["cabelo"], 4, 6, 3, 1)
            pixel(boneco, dados["cabelo"], 9, 6, 3, 1)
    pixel(boneco, pele_sombra, 7, 9, 2, 1)  #nariz

    #barba antes da boca, assim a boca aparece por cima
    barba = dados["barba"]
    if barba == "cheia":
        pixel(boneco, dados["cor_barba"], 3, 8, 10, 4)
        pixel(boneco, dados["cor_barba"], 4, 12, 8, 1)
    elif barba == "cavanhaque":
        pixel(boneco, dados["cor_barba"], 5, 9, 6, 1)
        pixel(boneco, dados["cor_barba"], 6, 11, 4, 1)
    elif barba == "leve":
        pixel(boneco, dados["cor_barba"], 3, 9, 10, 3)

    #boca
    if dados["sorriso"] == True:
        pixel(boneco, COR_BOCA, 5, 10, 1, 1)
        pixel(boneco, COR_BOCA, 10, 10, 1, 1)
        pixel(boneco, COR_DENTE, 6, 10, 4, 1)
        pixel(boneco, COR_BOCA, 7, 11, 2, 1)
    else:
        pixel(boneco, escurecer(pele, 0.6), 6, 10, 4, 1)

    if dados["oculos"] != None:
        desenhar_oculos(boneco, dados["oculos"], dados["cor_oculos"])
    if dados["fone"] == True:
        pixel(boneco, COR_FONE, 2, 7, 1, 2)
        pixel(boneco, COR_FONE, 13, 7, 1, 2)

    return boneco


def criar_contorno(boneco, cor=COR_CONTORNO):
    #borda escura de 1 pixel em volta da silhueta, deixa o boneco com cara de sprite de jogo
    mascara = pygame.mask.from_surface(boneco)
    silhueta = mascara.to_surface(setcolor=cor, unsetcolor=(0, 0, 0, 0))
    final = pygame.Surface((LARGURA + 2, ALTURA + 2), pygame.SRCALPHA)
    for dx, dy in ((0, 1), (2, 1), (1, 0), (1, 2), (0, 0), (2, 0), (0, 2), (2, 2)):
        final.blit(silhueta, (dx, dy))
    final.blit(boneco, (1, 1))
    return final


def montar_personagem(dados, escala):
    pequeno = criar_contorno(criar_personagem(dados))
    return pygame.transform.scale(pequeno, (pequeno.get_width() * escala, pequeno.get_height() * escala))