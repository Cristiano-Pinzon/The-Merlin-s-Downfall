#animais dos mapas: camelos no deserto e ovelhas na montanha
#camelo some quando a corrupção chega, ovelha vai apodrecendo uma etapa por fase até sobrar só o osso
import pygame

TAMANHO_PIXEL = 2  #os mapas da montanha e do deserto têm "pixels" de 2x2

COR_LA = (238, 236, 228)
COR_LA_SOMBRA = (206, 204, 196)
COR_ROSTO = (50, 42, 40)
COR_PODRE = (150, 156, 118)
COR_PODRE_ESCURO = (108, 112, 84)
COR_MANCHA = (60, 54, 44)
COR_OSSO = (226, 218, 196)
COR_OSSO_SOMBRA = (164, 154, 132)
COR_CAMELO_ESCURO = (120, 82, 44)
COR_CAMELO = (168, 120, 66)
COR_CAMELO_CLARO = (196, 150, 92)
COR_MANTA = (176, 40, 40)
COR_SOMBRA = (0, 0, 0, 70)


class Animais:
    def __init__(self, animais):
        self.animais = animais  #lista do mapas.py: (tipo, x, y, virado) em pixels pequenos do mapa
        self.etapas_ovelha = [self.ovelha_viva, self.ovelha_podre, self.ovelha_carcaca, self.ovelha_ossos]

    #tudo aqui é desenhado em pixels pequenos e multiplicado pelo TAMANHO_PIXEL na tela
    def quadrado(self, tela, cor, x, y, largura, altura):
        p = TAMANHO_PIXEL
        pygame.draw.rect(tela, cor, (round(x * p), round(y * p), round(largura * p), round(altura * p)))

    def bola(self, tela, cor, esquerda, topo, direita, baixo):
        p = TAMANHO_PIXEL
        pygame.draw.ellipse(tela, cor, (round(esquerda * p), round(topo * p), round((direita - esquerda + 1) * p), round((baixo - topo + 1) * p)))

    def sombra(self, tela, x, y, raio):
        mancha = pygame.Surface((raio * 2 * TAMANHO_PIXEL, 3 * TAMANHO_PIXEL), pygame.SRCALPHA)
        pygame.draw.ellipse(mancha, COR_SOMBRA, mancha.get_rect())
        tela.blit(mancha, ((x - raio) * TAMANHO_PIXEL, (y - 1) * TAMANHO_PIXEL))

    def camelo(self, tela, x, y, virado):
        self.sombra(tela, x, y + 1, 11)
        for perna in (-7, -3, 4, 8):
            self.quadrado(tela, COR_CAMELO_ESCURO, x + perna * virado, y - 8, 1, 8)
        self.bola(tela, COR_CAMELO, x - 10, y - 15, x + 10, y - 7)  #corpo
        self.bola(tela, COR_CAMELO, x - 6 * virado - 4, y - 21, x - 6 * virado + 4, y - 12)  #corcova
        self.bola(tela, COR_CAMELO_CLARO, x - 5 * virado - 2, y - 20, x - 5 * virado + 1, y - 17)
        for i in range(5):  #pescoço
            self.quadrado(tela, COR_CAMELO, x + (8 + i) * virado - 1, y - 12 - i * 2, 2, 2)
        self.quadrado(tela, COR_CAMELO, min(x + 11 * virado, x + 16 * virado), y - 23, 6, 4)  #cabeça
        self.quadrado(tela, COR_ROSTO, x + 14 * virado, y - 22, 1, 1)
        self.quadrado(tela, COR_CAMELO_ESCURO, min(x - 10 * virado, x - 12 * virado), y - 12, 1, 4)  #rabo
        self.quadrado(tela, COR_MANTA, x - 4, y - 16, 9, 3)

    def ovelha_viva(self, tela, x, y, virado):
        self.sombra(tela, x, y, 5)
        for perna in (-3, -1, 2, 4):
            self.quadrado(tela, COR_ROSTO, x + perna * virado, y - 2, 1, 3)
        self.bola(tela, COR_LA, x - 5, y - 8, x + 5, y - 2)
        self.bola(tela, COR_LA, x - 4, y - 9, x + 1, y - 5)
        self.quadrado(tela, COR_LA_SOMBRA, x - 3 * virado, y - 3, 1, 1)
        self.quadrado(tela, COR_LA_SOMBRA, x, y - 3, 1, 1)
        self.quadrado(tela, COR_ROSTO, min(x + 4 * virado, x + 7 * virado), y - 8, 4, 4)
        self.quadrado(tela, COR_ROSTO, x + 4 * virado, y - 9, 1, 1)

    def ovelha_podre(self, tela, x, y, virado):
        #caída de lado, lã suja e esverdeada, patas duras pra cima
        self.bola(tela, COR_MANCHA, x - 7, y - 3, x + 7, y + 1)
        self.bola(tela, COR_PODRE, x - 5, y - 6, x + 5, y - 1)
        self.quadrado(tela, COR_PODRE_ESCURO, x - 2, y - 4, 2, 1)
        self.quadrado(tela, COR_PODRE_ESCURO, x + 2, y - 3, 1, 1)
        self.quadrado(tela, COR_ROSTO, min(x + 5 * virado, x + 8 * virado), y - 4, 4, 3)
        self.quadrado(tela, COR_ROSTO, x - 2, y - 8, 1, 2)
        self.quadrado(tela, COR_ROSTO, x + 1, y - 8, 1, 2)
        self.quadrado(tela, (40, 40, 40), x - 1, y - 10, 1, 1)  #mosquinhas
        self.quadrado(tela, (40, 40, 40), x + 3, y - 11, 1, 1)

    def ovelha_carcaca(self, tela, x, y, virado):
        #sobrou pouca lã e as costelas já aparecem
        self.bola(tela, COR_MANCHA, x - 7, y - 3, x + 7, y + 1)
        self.bola(tela, COR_PODRE_ESCURO, x - 5, y - 5, x + 4, y - 1)
        for i in range(4):
            self.quadrado(tela, COR_OSSO, x - 3 + i * 2, y - 5, 1, 4)
        self.quadrado(tela, COR_PODRE, x - 5, y - 3, 2, 2)
        self.quadrado(tela, COR_OSSO, min(x + 5 * virado, x + 8 * virado), y - 4, 4, 3)
        self.quadrado(tela, COR_ROSTO, x + 6 * virado, y - 3, 1, 1)

    def ovelha_ossos(self, tela, x, y, virado):
        #só os ossos espalhados: coluna, costelas, crânio e um osso de perna solto
        self.quadrado(tela, COR_OSSO_SOMBRA, x - 5, y - 2, 10, 1)
        self.quadrado(tela, COR_OSSO, x - 5, y - 3, 10, 1)
        for i in range(4):
            self.quadrado(tela, COR_OSSO, x - 3 + i * 2, y - 6, 1, 3)
            self.quadrado(tela, COR_OSSO_SOMBRA, x - 3 + i * 2, y - 3, 1, 1)
        self.quadrado(tela, COR_OSSO, min(x + 6 * virado, x + 9 * virado), y - 5, 4, 3)
        self.quadrado(tela, COR_ROSTO, x + 7 * virado, y - 4, 1, 1)
        self.quadrado(tela, COR_OSSO, x - 9, y, 3, 1)
        self.quadrado(tela, COR_OSSO, x + 3, y + 1, 1, 2)

    def desenhar(self, mapa, corrupcoes):
        #corrupcoes: até onde a corrupção chegou em cada fase até agora (a última é a fase atual)
        novo = mapa.copy()
        for tipo, x, y, virado in sorted(self.animais, key=lambda animal: animal[2]):  #de cima pra baixo
            #quantas fases a corrupção já passou por cima desse bicho
            fases_corrompido = 0
            for alcance in corrupcoes:
                if alcance > 0 and x * TAMANHO_PIXEL < alcance:
                    fases_corrompido += 1
            if tipo == "camelo":
                if fases_corrompido == 0:
                    self.camelo(novo, x, y, virado)
            elif tipo == "ovelha":
                etapa = min(fases_corrompido, len(self.etapas_ovelha) - 1)
                self.etapas_ovelha[etapa](novo, x, y, virado)
        return novo

    def caixas(self, corrupcoes):
        #retângulos dos bichos que bloqueiam o herói: só o camelo, e só enquanto a corrupção não passou por ele
        caixas = []
        for tipo, x, y, virado in self.animais:
            fases_corrompido = 0
            for alcance in corrupcoes:
                if alcance > 0 and x * TAMANHO_PIXEL < alcance:
                    fases_corrompido += 1
            if tipo == "camelo" and fases_corrompido == 0:
                #a cabeça e o rabo trocam de lado conforme pra onde ele olha
                if virado == 1:
                    esquerda, largura = x - 12, 29
                else:
                    esquerda, largura = x - 16, 27
                caixas.append(pygame.Rect(esquerda * TAMANHO_PIXEL, (y - 23) * TAMANHO_PIXEL, largura * TAMANHO_PIXEL, 24 * TAMANHO_PIXEL))
        return caixas
